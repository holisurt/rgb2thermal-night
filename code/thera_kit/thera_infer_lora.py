#!/usr/bin/env python
"""TherA inference wrapper (fp32, same as infer_custom.py) with optional LoRA and optional "dark init".
Uses infer_custom.load_models / load_and_prepare_image / translate_image unchanged (no file of TherA is modified);
per-image seed = (seed + crc32(name)) % 2**31 exactly as infer_custom --per-image-seed.
  --lora PATH        peft LoRA state dict saved by thera_train_core.lora_state (rank/alpha/targets from its json), or a
                     released .safetensors (rank/alpha/targets from its header metadata)
  Paths of TherA code / weights: kit_paths.py (env THERA_ROOT, THERA_WEIGHTS, WEIGHTS_ROOT; defaults = workstation layout)
  --init-mean ZBAR   "dark init" (official eval mode from CP-A round 2): start DDIM from sqrt(abar_T0)*zbar + sqrt(1-abar_T0)*eps
                     instead of eps, zbar = per-channel latent mean of the TRAIN GT set of the target sensor (latent_mean.py);
                     otherwise translate_image as is. ZBAR is one of: a .pt with "channel_mean" (latent_mean.py); the
                     release's lora_config.json (inference.dark_init.zbar) or any .json with "channel_mean"; or 4
                     comma-separated numbers, given as --init-mean=-0.72,... (with "=": argparse would read a leading "-"
                     as an option). The release values give a float32 tensor bit-equal to train_night_latent_mean.pt.
  --cache-dir DIR    per-image LLaVA caches <stem>.pt (infer_custom.find_cache_for_image) instead of one --reference-cache
  python thera_infer_lora.py --rgb-dir IN --output-dir OUT --reference-cache NIGHT.pt [--lora lora.pt] [--cfg-text 0 --cfg-image 0]
"""
import argparse, json, sys, time, zlib
from argparse import Namespace
from pathlib import Path
import torch
from torchvision.utils import save_image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_paths as KP

THERA = KP.thera_root()   # default W:\RGB2Thermal\P4\TherA (env THERA_ROOT); weights: env THERA_WEIGHTS / WEIGHTS_ROOT

def load_zbar(spec):
    """--init-mean: .pt {"channel_mean"} | .json (lora_config.json inference.dark_init.zbar, or {"channel_mean"}) | "a,b,c,d"."""
    p = Path(spec)
    if p.is_file() and p.suffix.lower() == ".json":
        d = json.loads(p.read_text(encoding="utf-8"))
        z = d["inference"]["dark_init"]["zbar"] if "inference" in d else d["channel_mean"]
    elif p.is_file():
        return torch.load(p)["channel_mean"].float()
    else:
        try:
            z = [float(x) for x in spec.split(",")]
        except ValueError:
            raise SystemExit(f"--init-mean: no such file and not 4 comma-separated numbers: {spec}")
    if len(z) != 4:
        raise SystemExit(f"--init-mean: expected 4 values (one per latent channel), got {len(z)}")
    return torch.tensor(z, dtype=torch.float32)

@torch.no_grad()
def translate_init(ic, vae, unet, adapter, scheduler, rgb_tensor, llava_hidden, zbar, num_steps, cfg_text, cfg_image, device):
    """Copy of infer_custom.translate_image except the initial latent (see --init-mean)."""
    rgb_latents = vae.encode(rgb_tensor).latent_dist.mode() * vae.config.scaling_factor
    with torch.autocast(device_type=device.type, dtype=torch.bfloat16):
        llava_tokens = adapter(llava_hidden.to(device).to(torch.bfloat16))
    llava_tokens = llava_tokens.to(device=device, dtype=next(unet.parameters()).dtype)
    null_tokens = torch.zeros_like(llava_tokens)
    scheduler.set_timesteps(num_steps, device=device)
    t0 = scheduler.timesteps[0]; ab = scheduler.alphas_cumprod[int(t0)].to(device)
    noise = torch.randn((1, 4, rgb_latents.shape[2], rgb_latents.shape[3]), device=device, dtype=rgb_latents.dtype)
    latents = ab.sqrt() * zbar.view(1, 4, 1, 1).to(device) + (1 - ab).sqrt() * noise
    zeros_rgb = torch.zeros_like(rgb_latents)
    for t in scheduler.timesteps:
        tb = torch.full((1,), int(t), device=device, dtype=torch.long)
        x8_full = torch.cat([latents, rgb_latents], 1); x8_no_img = torch.cat([latents, zeros_rgb], 1)
        e_full = unet(x8_full, tb, encoder_hidden_states=llava_tokens).sample
        e_nt = unet(x8_full, tb, encoder_hidden_states=null_tokens).sample
        e_ni = unet(x8_no_img, tb, encoder_hidden_states=llava_tokens).sample
        eps = torch.clamp(e_full + cfg_text * (e_full - e_nt) + cfg_image * (e_full - e_ni), -5.0, 5.0)
        latents = scheduler.step(eps, t, latents, eta=0.0).prev_sample
    return (vae.decode(latents / vae.config.scaling_factor).sample / 2 + 0.5).clamp(0, 1)

@torch.no_grad()
def translate_p6(ic, vae, unet, adapter, scheduler, rgb_tensor, llava_hidden, zbar, num_steps, cfg_text, cfg_image, device,
                 pred_type="epsilon", guidance_rescale=0.0, ab_init=None):
    """P6 path (only with --unet-fp16 or --e7). Same as translate_image / translate_init except:
    UNet may be fp16 (inputs cast to the UNet dtype, outputs back to fp32 for the scheduler); v_prediction: CFG on v,
    then guidance rescale (Lin et al. 2024, Eq. 15-16, as diffusers rescale_noise_cfg: reference std = full-cond branch),
    no clamp; epsilon: CFG + clamp(-5, 5) exactly as TherA. zbar None -> standard init (pure noise)."""
    udt = next(unet.parameters()).dtype
    rgb_latents = vae.encode(rgb_tensor).latent_dist.mode() * vae.config.scaling_factor
    with torch.autocast(device_type=device.type, dtype=torch.bfloat16):
        llava_tokens = adapter(llava_hidden.to(device).to(torch.bfloat16))
    llava_tokens = llava_tokens.to(device=device, dtype=udt)
    null_tokens = torch.zeros_like(llava_tokens)
    scheduler.set_timesteps(num_steps, device=device)
    noise = torch.randn((1, 4, rgb_latents.shape[2], rgb_latents.shape[3]), device=device, dtype=rgb_latents.dtype)
    if zbar is None:
        latents = noise * scheduler.init_noise_sigma
    else:
        t0 = scheduler.timesteps[0]; ab = scheduler.alphas_cumprod[int(t0)].to(device)
        if ab_init is not None:   # P6 S2 --e7-dark-init: abar of the ORIGINAL schedule (E7 schedule has abar_T = 0 exactly)
            ab = torch.tensor(float(ab_init), device=device)
        latents = ab.sqrt() * zbar.view(1, 4, 1, 1).to(device) + (1 - ab).sqrt() * noise
    zeros_rgb = torch.zeros_like(rgb_latents)
    for t in scheduler.timesteps:
        tb = torch.full((1,), int(t), device=device, dtype=torch.long)
        x8_full = torch.cat([latents, rgb_latents], 1).to(udt); x8_no_img = torch.cat([latents, zeros_rgb], 1).to(udt)
        e_full = unet(x8_full, tb, encoder_hidden_states=llava_tokens).sample.float()
        e_nt = unet(x8_full, tb, encoder_hidden_states=null_tokens).sample.float()
        e_ni = unet(x8_no_img, tb, encoder_hidden_states=llava_tokens).sample.float()
        out = e_full + cfg_text * (e_full - e_nt) + cfg_image * (e_full - e_ni)
        if pred_type == "epsilon":
            out = torch.clamp(out, -5.0, 5.0)
        elif guidance_rescale > 0:
            std_pos = e_full.std(dim=list(range(1, e_full.ndim)), keepdim=True)
            std_cfg = out.std(dim=list(range(1, out.ndim)), keepdim=True)
            out = guidance_rescale * (out * (std_pos / std_cfg)) + (1 - guidance_rescale) * out
        latents = scheduler.step(out, t, latents, eta=0.0).prev_sample
    return (vae.decode(latents / vae.config.scaling_factor).sample / 2 + 0.5).clamp(0, 1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgb-dir", required=True); ap.add_argument("--output-dir", required=True)
    ap.add_argument("--reference-cache", default=None); ap.add_argument("--cache-dir", default=None)
    ap.add_argument("--lora", default=None); ap.add_argument("--init-mean", default=None)
    ap.add_argument("--num-steps", type=int, default=100); ap.add_argument("--cfg-text", type=float, default=3.5)
    ap.add_argument("--cfg-image", type=float, default=1.5); ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--skip-existing", action="store_true")
    # ---- P6 flags (default off -> old path unchanged)
    ap.add_argument("--unet-fp16", action="store_true", help="P6 monitor: UNet (+LoRA) in fp16 (translate_p6)")
    ap.add_argument("--e7", action="store_true", help="P6 E7: DDIM rescale_betas_zero_snr, trailing, v_prediction, "
                    "standard init (no --init-mean), guidance rescale --guidance-rescale")
    ap.add_argument("--guidance-rescale", type=float, default=0.7)
    ap.add_argument("--e7-dark-init", default=None, help="P6 S2 aux ablation (only with --e7): latent-mean file; x_T = "
                    "sqrt(ab0)*zbar + sqrt(1-ab0)*eps with ab0 = abar of the ORIGINAL TherA schedule at its first DDIM "
                    "timestep (= the B0 protocol x_T), then the E7 sampler. (With the E7 schedule abar_T = 0 exactly, so "
                    "--init-mean would be identical to the standard init.)")
    ap.add_argument("--names", default=None, help="P6: text file with image names to process (one per line)")
    ap.add_argument("--deadline", default=None, help="P6: yyyy-MM-ddTHH:mm; do not start an image that cannot finish "
                    "before it (exit code 0, file _DEADLINE_STOP written; resume with --skip-existing)")
    a = ap.parse_args()
    if a.e7 and a.init_mean:
        raise SystemExit("--e7 uses the standard init: do not give --init-mean")
    if (a.reference_cache is None) == (a.cache_dir is None):
        raise SystemExit("give exactly one of --reference-cache / --cache-dir")
    KP.utf8_stdio()
    KP.require(THERA, "TherA code (github.com/donkeymouse/TherA @ 48b7394 + patch_thera.py)", "THERA_ROOT", "infer_custom.py")
    w = KP.thera_weights()
    KP.require(w, "TherA weights (HF donkeymouse/TherA @ f06978ac)", "WEIGHTS_ROOT", "model.pt")
    zbar = load_zbar(a.init_mean) if a.init_mean else None   # parsed early: fail before the models are loaded
    sys.path.insert(0, str(THERA)); import infer_custom as ic
    vae, unet, adapter, scheduler, _, dev = ic.load_models(Namespace(
        checkpoint=str(w), merged_model_path=str(w / "merged_models"), pretrained_sd=str(w / "stable-diffusion"),
        reference_cache=a.reference_cache, cache_dir=a.cache_dir, device="cuda", llava_base_path=None, llava_lora_path=None))
    if a.lora:
        from peft import LoraConfig, set_peft_model_state_dict
        if Path(a.lora).suffix == ".safetensors":   # released LoRA: config in the header (scripts/convert_lora_to_safetensors.py)
            from safetensors import safe_open
            from safetensors.torch import load_file
            with safe_open(a.lora, "pt") as f: md = f.metadata() or {}
            cfg = {"rank": int(md["rank"]), "alpha": int(md["alpha"]), "targets": json.loads(md["targets"]),
                   "use_dora": md.get("use_dora") == "true"}
            lora_sd = load_file(a.lora)
        else:   # P6 checkpoint step_XXXX.pt + sidecar step_XXXX.json (unchanged)
            cfg = json.loads(Path(a.lora).with_suffix(".json").read_text(encoding="utf-8"))
            lora_sd = torch.load(a.lora, map_location="cpu")
        if cfg.get("use_dora"):   # P6 (json key absent in older checkpoints -> old call unchanged)
            unet.add_adapter(LoraConfig(r=cfg["rank"], lora_alpha=cfg["alpha"], target_modules=cfg["targets"], use_dora=True))
        else:
            unet.add_adapter(LoraConfig(r=cfg["rank"], lora_alpha=cfg["alpha"], target_modules=cfg["targets"]))
        res = set_peft_model_state_dict(unet, lora_sd)
        assert not getattr(res, "unexpected_keys", []), res
        unet.to(dev).eval()
    p6 = a.unet_fp16 or a.e7
    ab_init = None
    if a.e7_dark_init:
        if not a.e7: raise SystemExit("--e7-dark-init needs --e7")
        scheduler.set_timesteps(a.num_steps, device="cpu"); ab_init = float(scheduler.alphas_cumprod[int(scheduler.timesteps[0])])
        a.init_mean = a.e7_dark_init; zbar = load_zbar(a.init_mean); print(f"[infer] e7 dark init: abar0 (original schedule, t={int(scheduler.timesteps[0])}) = {ab_init:.6f}", flush=True)
    if a.e7:
        from diffusers import DDIMScheduler
        scheduler = DDIMScheduler.from_config(scheduler.config, rescale_betas_zero_snr=True, timestep_spacing="trailing",
                                              prediction_type="v_prediction")
    if a.unet_fp16:
        unet.to(dtype=torch.float16)
    hidden = ic.load_llava_cache(Path(a.reference_cache), dev) if a.reference_cache else None
    out = Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    rc = dict(vars(a))
    if p6:
        rc["scheduler_config"] = {k: (v if isinstance(v, (int, float, str, bool, type(None))) else str(v)) for k, v in scheduler.config.items()}
    (out / "_run_config.json").write_text(json.dumps(rc, indent=1), encoding="utf-8")
    names = set(Path(a.names).read_text(encoding="utf-8").split()) if a.names else None
    _tl = []
    torch.manual_seed(a.seed)
    for p in ic.find_images(Path(a.rgb_dir)):
        if names is not None and p.name not in names:
            continue
        if a.deadline and not (a.skip_existing and (out / p.name).exists()):
            import datetime as _dt
            est = (sum(_tl) / len(_tl)) if _tl else 40.0
            if _dt.datetime.now() + _dt.timedelta(seconds=1.2 * est) > _dt.datetime.fromisoformat(a.deadline):
                (out / "_DEADLINE_STOP").write_text(f"stopped before {p.name} at {_dt.datetime.now().isoformat()}", encoding="utf-8")
                print(f"[infer] deadline {a.deadline}: stop before {p.name}", flush=True); break
        if a.skip_existing and (out / p.name).exists():
            continue
        s = (a.seed + zlib.crc32(Path(p.name).as_posix().encode())) % (2 ** 31)
        torch.manual_seed(s); torch.cuda.manual_seed_all(s)
        t0 = time.perf_counter()
        rgb, _ = ic.load_and_prepare_image(p, target_size=None, device=dev)
        if a.cache_dir:
            hidden = ic.load_llava_cache(ic.find_cache_for_image(p, Path(a.cache_dir)), dev)
        if p6:
            pred = translate_p6(ic, vae, unet, adapter, scheduler, rgb, hidden, zbar, a.num_steps, a.cfg_text, a.cfg_image, dev,
                                pred_type="v_prediction" if a.e7 else "epsilon", guidance_rescale=a.guidance_rescale if a.e7 else 0.0,
                                ab_init=ab_init)
        elif zbar is None:
            pred = ic.translate_image(vae, unet, adapter, scheduler, rgb, hidden, num_steps=a.num_steps,
                                      cfg_text=a.cfg_text, cfg_image=a.cfg_image, device=dev)
        else:
            pred = translate_init(ic, vae, unet, adapter, scheduler, rgb, hidden, zbar, a.num_steps, a.cfg_text, a.cfg_image, dev)
        save_image(pred.cpu(), str(out / p.name))
        _tl.append(time.perf_counter() - t0)
        with open(out / "_timing.csv", "a", encoding="utf-8") as f:
            f.write(f"{p.name},{time.perf_counter() - t0:.3f},{torch.cuda.max_memory_allocated() / 2**20:.0f}\n")
        print(f"[infer] {p.name}", flush=True)

if __name__ == "__main__":
    main()
