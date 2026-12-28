#!/usr/bin/env python
"""CP1 E6 (D24): SDEdit with TherA-B v1. New file; logic copied from P4/thera_pid_kit/thera_infer_lora.py (NOT modified):
same models (infer_custom.load_models), same per-image seed (seed + crc32(name)) % 2**31, same CFG step (3.5 / 1.5, clamp -5..5,
DDIM eta 0), VLM cache per image (prompt v1). Difference = the initial latent and the first timestep:
  base (gray thermal image: TG or R2-B, any size) -> 3 channels -> BICUBIC to the RGB tensor size (480) -> [-1, 1]
  z0 = VAE.encode(base).latent_dist.mode() * sf;   i* = argmin_i |timesteps[i] - t*|  (DDIM 100 grid);  t = timesteps[i*]
  z_t = sqrt(abar_t) * z0 + sqrt(1 - abar_t) * eps   (eps ~ N(0, I) drawn right after seeding, NO dark init)
  then the usual DDIM/CFG loop over timesteps[i*:]  (t* = smallest timestep -> a single step from t = 1).
Stops cleanly (exit 3, file _STOP written) before an image when --stop-file exists, W: < --min-free-gb or --deadline is near.
--self-test: unit tests (t* = last step ~ VAE recon of base, PSNR >= 30 dB; determinism) on 2 images, writes JSON."""
import argparse, csv, json, os, shutil, sys, time, zlib
from argparse import Namespace
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import torch
from PIL import Image
from torchvision.utils import save_image

sys.stdout.reconfigure(encoding="utf-8", errors="replace"); sys.stderr.reconfigure(encoding="utf-8", errors="replace")
THERA = Path(r"W:\RGB2Thermal\P4\TherA")


@torch.no_grad()
def encode_base(vae, base_path, size_hw, device):
    im = Image.open(base_path).convert("L").convert("RGB").resize((size_hw[1], size_hw[0]), Image.BICUBIC)
    x = torch.from_numpy(np.asarray(im, dtype=np.float32) / 127.5 - 1.0).permute(2, 0, 1)[None].to(device)
    return vae.encode(x).latent_dist.mode() * vae.config.scaling_factor, x


@torch.no_grad()
def sdedit(vae, unet, adapter, scheduler, rgb_tensor, llava_hidden, z0, t_star, num_steps, cfg_text, cfg_image, device):
    rgb_latents = vae.encode(rgb_tensor).latent_dist.mode() * vae.config.scaling_factor
    with torch.autocast(device_type=device.type, dtype=torch.bfloat16):
        llava_tokens = adapter(llava_hidden.to(device).to(torch.bfloat16))
    llava_tokens = llava_tokens.to(device=device, dtype=next(unet.parameters()).dtype)
    null_tokens = torch.zeros_like(llava_tokens)
    scheduler.set_timesteps(num_steps, device=device)
    ts = scheduler.timesteps
    i0 = int(torch.argmin((ts.float() - float(t_star)).abs()))
    t = ts[i0]; ab = scheduler.alphas_cumprod[int(t)].to(device)
    noise = torch.randn(z0.shape, device=device, dtype=z0.dtype)
    latents = ab.sqrt() * z0 + (1 - ab).sqrt() * noise
    zeros_rgb = torch.zeros_like(rgb_latents)
    for t in ts[i0:]:
        tb = torch.full((1,), int(t), device=device, dtype=torch.long)
        x8_full = torch.cat([latents, rgb_latents], 1); x8_no_img = torch.cat([latents, zeros_rgb], 1)
        e_full = unet(x8_full, tb, encoder_hidden_states=llava_tokens).sample
        e_nt = unet(x8_full, tb, encoder_hidden_states=null_tokens).sample
        e_ni = unet(x8_no_img, tb, encoder_hidden_states=llava_tokens).sample
        eps = torch.clamp(e_full + cfg_text * (e_full - e_nt) + cfg_image * (e_full - e_ni), -5.0, 5.0)
        latents = scheduler.step(eps, t, latents, eta=0.0).prev_sample
    out = (vae.decode(latents / vae.config.scaling_factor).sample / 2 + 0.5).clamp(0, 1)
    return out, int(ts[i0]), len(ts) - i0


def psnr(a, b):
    m = float(((a - b) ** 2).mean())
    return 100.0 if m == 0 else 10 * np.log10(1.0 / m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgb-dir", required=True); ap.add_argument("--base-dir", required=True)
    ap.add_argument("--output-dir", required=True); ap.add_argument("--cache-dir", required=True)
    ap.add_argument("--t-star", type=int, required=True); ap.add_argument("--names", default=None)
    ap.add_argument("--num-steps", type=int, default=100); ap.add_argument("--cfg-text", type=float, default=3.5)
    ap.add_argument("--cfg-image", type=float, default=1.5); ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--stop-file", default=None); ap.add_argument("--min-free-gb", type=float, default=10.0)
    ap.add_argument("--deadline", default=None); ap.add_argument("--progress-csv", default=None)
    ap.add_argument("--job", default="E6"); ap.add_argument("--domain", default="msrs_clean98")
    ap.add_argument("--self-test", default=None, help="JSON path: run unit tests on the first 2 names and exit")
    a = ap.parse_args()
    sys.path.insert(0, str(THERA)); import infer_custom as ic
    w = THERA / "weights"
    vae, unet, adapter, scheduler, _, dev = ic.load_models(Namespace(
        checkpoint=str(w), merged_model_path=str(w / "merged_models"), pretrained_sd=str(w / "stable-diffusion"),
        reference_cache=None, cache_dir=a.cache_dir, device="cuda", llava_base_path=None, llava_lora_path=None))
    names = Path(a.names).read_text(encoding="utf-8").split() if a.names else None
    imgs = [p for p in ic.find_images(Path(a.rgb_dir)) if names is None or p.name in set(names)]
    bdir = Path(a.base_dir)

    def run_one(p, t_star):
        s = (a.seed + zlib.crc32(Path(p.name).as_posix().encode())) % (2 ** 31)
        torch.manual_seed(s); torch.cuda.manual_seed_all(s)
        rgb, _ = ic.load_and_prepare_image(p, target_size=None, device=dev)
        hidden = ic.load_llava_cache(ic.find_cache_for_image(p, Path(a.cache_dir)), dev)
        z0, xb = encode_base(vae, bdir / p.name, rgb.shape[2:], dev)
        out, t_used, n_steps = sdedit(vae, unet, adapter, scheduler, rgb, hidden, z0, t_star, a.num_steps, a.cfg_text, a.cfg_image, dev)
        return out, xb, z0, t_used, n_steps

    if a.self_test:
        res = {"time": datetime.now().isoformat(timespec="seconds"), "tests": []}
        scheduler.set_timesteps(a.num_steps); t_last = int(scheduler.timesteps[-1])
        for p in imgs[:2]:
            out, xb, z0, t_used, n = run_one(p, t_last)
            with torch.no_grad():
                rec = (vae.decode(z0 / vae.config.scaling_factor).sample / 2 + 0.5).clamp(0, 1)
            ps_rec = psnr(out.float().cpu().numpy(), rec.float().cpu().numpy())
            ps_base = psnr(out.float().cpu().numpy(), (xb / 2 + 0.5).float().cpu().numpy())
            out2, *_ = run_one(p, t_last)
            o3, *_ = run_one(p, a.t_star); o4, *_ = run_one(p, a.t_star)
            res["tests"].append({"image": p.name, "t_last": t_used, "steps": n, "psnr_vs_vae_recon_db": float(ps_rec), "psnr_vs_base_db": float(ps_base),
                                 "T1_pass(psnr_vs_vae_recon>=30)": bool(ps_rec >= 30),
                                 "T2_deterministic_t_last": bool(torch.equal(out, out2)),
                                 f"T2_deterministic_t{a.t_star}_maxabs": float((o3 - o4).abs().max())})
        res["all_pass"] = all(t["T1_pass(psnr_vs_vae_recon>=30)"] and t["T2_deterministic_t_last"] and t[f"T2_deterministic_t{a.t_star}_maxabs"] == 0 for t in res["tests"])
        Path(a.self_test).write_text(json.dumps(res, indent=1), encoding="utf-8")
        print(json.dumps(res, indent=1)); return

    out = Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    rc = dict(vars(a)); rc["init"] = "SDEdit: z_t = sqrt(abar_t)*VAE(base) + sqrt(1-abar_t)*eps, t = DDIM grid timestep nearest t*, no dark init"
    rc["wrapper"] = str(Path(__file__).resolve())
    (out / "_run_config_sdedit.json").write_text(json.dumps(rc, indent=1), encoding="utf-8")
    tl = []
    for p in imgs:
        if a.skip_existing and (out / p.name).exists():
            continue
        stop = None
        if a.stop_file and Path(a.stop_file).exists():
            stop = f"stop file {a.stop_file}"
        elif shutil.disk_usage("W:\\").free / 2**30 < a.min_free_gb:
            stop = f"W: free < {a.min_free_gb} GB"
        elif a.deadline and datetime.now() + timedelta(seconds=1.2 * (np.mean(tl) if tl else 40)) > datetime.fromisoformat(a.deadline):
            stop = f"deadline {a.deadline}"
        if stop:
            (out / "_STOP").write_text(f"{stop}: stopped before {p.name} at {datetime.now().isoformat()}", encoding="utf-8")
            print(f"[sdedit] {stop}: stop before {p.name}", flush=True); sys.exit(3)
        t0 = time.perf_counter()
        img, _, _, t_used, n = run_one(p, a.t_star)
        save_image(img.cpu(), str(out / p.name))
        dt = time.perf_counter() - t0; tl.append(dt)
        with open(out / "_timing.csv", "a", encoding="utf-8") as f:
            f.write(f"{p.name},{dt:.3f},{t_used},{n}\n")
        if a.progress_csv:
            with open(a.progress_csv, "a", encoding="utf-8") as f:
                f.write(f"{a.job},{a.domain},{a.seed},{p.name},{dt:.3f},done\n")
        print(f"[sdedit] {p.name} t={t_used} steps={n} {dt:.1f}s", flush=True)


if __name__ == "__main__":
    main()
