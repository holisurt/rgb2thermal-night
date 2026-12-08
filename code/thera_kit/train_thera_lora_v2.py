#!/usr/bin/env python
"""P6 trainer v2 = train_thera_lora.py (v1, unchanged) + flags + full monitoring. DEFAULTS REPRODUCE v1 exactly
(same model load, same LoRA init (torch default global seed, no manual_seed), same sample stream core.micro_rng /
core.torch_gen, same RNG draw order in the loss, same optimizer / lr lambda / GradScaler / clip 1.0, UNet stays in eval()
mode as in v1 (v1 calls unet.eval() in its step-0 val and never switches back; dropout = 0 in this UNet anyway)).

New flags (all off by default):
  --min-snr-gamma G     eps: w_t = min(SNR_t, G) / SNR_t ; v: w_t = min(SNR_t, G) / (SNR_t + 1)  (loss_w = w_t * mse)
  --input-perturbation G   UNet input x_t' = x_t + G*sqrt(1-abar_t)*xi (xi drawn AFTER eps, t, offset); target unchanged
  --ema-decay D         EMA of LoRA params (default 0.999, does not touch training); saved as step_XXXX_ema.pt
  --noise-offset O      as v1
  --cond-cache-dir DIR  per-image VLM caches <stem>.pt instead of the palette (train/val restricted to stems with a cache)
  --zt-snr              DDPM betas rescaled to zero terminal SNR (diffusers rescale_betas_zero_snr=True)
  --prediction-type     epsilon | v_prediction
  --lora-conv           LoRA also on conv_in, conv_out and resnet conv1/conv2/conv_shortcut
  --use-dora            DoRA (peft use_dora=True)
  --lora-rank/--lora-alpha (aliases --rank/--alpha), --lr, --steps, --seed (data stream, as v1), --stop-at (segments)
  --init-seed S         torch.manual_seed(S) before LoRA init (default: none = v1 behaviour)
Logs (in --out): config.json, train_log.csv (per step), train_bands.csv (raw loss per 10 t-bands, 50-step windows),
  lora_norms.csv (||dW||_F per UNet block every 100 steps), val_loss.csv (fixed-noise val loss, total + 10 bands,
  every --val-every, noise/t from ONE shared seed file --val-noise), val.csv (v1 legacy val eps-MSE, eps runs only),
  tb/ (TensorBoard), run_summary.json, state.pt (resume), step_XXXX.pt/.json (+ _ema).
"""
import argparse, csv, hashlib, json, math, os, platform, sys, time
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F

import thera_train_core as core
import kit_paths as KP

ATTN = ["to_q", "to_k", "to_v", "to_out.0"]
CONV_REGEX = r".*(to_q|to_k|to_v|to_out\.0|resnets\.\d+\.conv1|resnets\.\d+\.conv2|resnets\.\d+\.conv_shortcut)$|^conv_in$|^conv_out$"
# path defaults: original Windows paths unless DATA_ROOT / RUNS_ROOT are set (kit_paths.py)
VAL_NOISE_DEFAULT = str(KP.runs("val_noise_fixed.pt", r"W:\RGB2Thermal\P4\P6\val_noise_fixed.pt"))
TRAIN_DEFAULT = str(KP.data("C1/train_night", r"W:\RGB2Thermal\P4\P5\C1\train_night"))
VAL_DEFAULT = str(KP.data("C1/val30_night", r"W:\RGB2Thermal\P4\P5\C1\val30_night"))
VAL_CACHE_DEFAULT = str(KP.data("vlm_cache/val30_night", r"W:\RGB2Thermal\P4\P5\vlm_cache\night"))
N_BANDS = 10

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()

def sha256_list(xs):
    return hashlib.sha256("\n".join(xs).encode()).hexdigest()

def make_val_noise(path, n_img, lat_hw, per_band=2, seed=20261112):
    """ONE shared file for every P6 run: t [n,K] (per_band per t-band, uniform inside the band) and eps [n,K,4,h,w]."""
    g = torch.Generator().manual_seed(seed); K = N_BANDS * per_band
    t = torch.stack([torch.cat([torch.randint(100 * b, 100 * b + 100, (per_band,), generator=g) for b in range(N_BANDS)])
                     for _ in range(n_img)])
    eps = torch.randn((n_img, K, 4, lat_hw[0], lat_hw[1]), generator=g)
    torch.save({"t": t, "eps": eps, "seed": seed, "per_band": per_band, "note": "P6 shared val noise; TIR latent = mode()"}, path)

def gpu_used_MiB():
    f, t = torch.cuda.mem_get_info(); return (t - f) / 2**20

def shared_from_monitor():
    """Latest py_shared_MiB from the queue's 5-s GPU monitor csv (env P6_GPU_LOG), else ''."""
    p = os.environ.get("P6_GPU_LOG")
    if not p or not Path(p).exists(): return ""
    try:
        with open(p, "rb") as f:
            f.seek(max(0, os.path.getsize(p) - 400)); last = f.read().decode(errors="ignore").strip().splitlines()[-1]
        return last.split(",")[-1]
    except Exception:
        return ""

def block_of(name):
    for pre in ("down_blocks.", "up_blocks."):
        i = name.find(pre)
        if i >= 0: return pre[:-1] + "." + name[i + len(pre)].split(".")[0]
    if "mid_block" in name: return "mid_block"
    if "conv_in" in name: return "conv_in"
    if "conv_out" in name: return "conv_out"
    return "other"

@torch.no_grad()
def lora_dw_norms(unet):
    """||scaling * B@A||_F per LoRA module, summed in quadrature per UNet block (DoRA: magnitude not included)."""
    from peft.tuners.lora import LoraLayer
    acc = {}
    for name, m in unet.named_modules():
        if isinstance(m, LoraLayer) and "default" in getattr(m, "lora_A", {}):
            A = m.lora_A["default"].weight.float(); B = m.lora_B["default"].weight.float(); s = m.scaling["default"]
            dw = s * (B.reshape(B.shape[0], -1) @ A.reshape(A.shape[0], -1))
            k = block_of(name); acc[k] = acc.get(k, 0.0) + float((dw ** 2).sum())
    return {k: math.sqrt(v) for k, v in sorted(acc.items())}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", default=TRAIN_DEFAULT)
    ap.add_argument("--val", default=VAL_DEFAULT)
    ap.add_argument("--palette", default=str(core.THERA_W / "palettes" / "NIGHT.pt"))
    ap.add_argument("--cond-cache-dir", default=None, help="train caches dir (per-image <stem>.pt)")
    ap.add_argument("--val-cache-dir", default=VAL_CACHE_DEFAULT, help="val caches (with --cond-cache-dir)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=4000); ap.add_argument("--stop-at", type=int, default=None)
    ap.add_argument("--save-every", type=int, default=500); ap.add_argument("--val-every", type=int, default=250)
    ap.add_argument("--legacy-val-every", type=int, default=500, help="v1 val eps-MSE (5 fixed t); 0 = off")
    ap.add_argument("--val-noise", default=VAL_NOISE_DEFAULT)
    ap.add_argument("--accum", type=int, default=4); ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--warmup", type=int, default=100)
    ap.add_argument("--lora-rank", "--rank", dest="rank", type=int, default=16)
    ap.add_argument("--lora-alpha", "--alpha", dest="alpha", type=int, default=None)
    ap.add_argument("--use-dora", action="store_true"); ap.add_argument("--lora-conv", action="store_true")
    ap.add_argument("--crop", type=int, default=256)
    ap.add_argument("--no-flip", action="store_true"); ap.add_argument("--noise-offset", type=float, default=0.0)
    ap.add_argument("--min-snr-gamma", type=float, default=None); ap.add_argument("--input-perturbation", type=float, default=0.0)
    ap.add_argument("--ema-decay", type=float, default=0.999)
    ap.add_argument("--zt-snr", action="store_true")
    ap.add_argument("--prediction-type", choices=["epsilon", "v_prediction"], default="epsilon")
    ap.add_argument("--p-drop-txt", type=float, default=0.05); ap.add_argument("--p-drop-img", type=float, default=0.05)
    ap.add_argument("--p-drop-both", type=float, default=0.05)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--init-seed", type=int, default=None)
    ap.add_argument("--no-val", action="store_true"); ap.add_argument("--no-tb", action="store_true")
    ap.add_argument("--limit-train", type=int, default=0)
    ap.add_argument("--run-id", default=None); ap.add_argument("--idea", default="")
    ap.add_argument("--ckpt-subdir", default="", help="checkpoints + state.pt in <out>/<subdir> (P6: ckpt)")
    a = ap.parse_args()
    alpha = a.alpha or a.rank
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    stop = min(a.stop_at or a.steps, a.steps)

    M = core.load_thera("cuda"); dev = M["device"]
    if a.zt_snr or a.prediction_type != "epsilon":
        from diffusers import DDPMScheduler
        kw = {"prediction_type": a.prediction_type}
        if a.zt_snr: kw.update(rescale_betas_zero_snr=True, timestep_spacing="trailing")
        M["ddpm"] = DDPMScheduler.from_config(M["ddpm"].config, **kw)
    ddpm = M["ddpm"]; acp = ddpm.alphas_cumprod.to(dev)
    targets = CONV_REGEX if a.lora_conv else list(ATTN)
    if a.init_seed is not None: torch.manual_seed(a.init_seed)
    init_seed_used = torch.initial_seed()
    if not a.use_dora and not a.lora_conv:
        params = core.add_lora(M["unet"], a.rank, alpha, tuple(ATTN))       # exactly the v1 call
    else:
        from peft import LoraConfig
        M["unet"].add_adapter(LoraConfig(r=a.rank, lora_alpha=alpha, init_lora_weights="gaussian", target_modules=targets,
                                         use_dora=a.use_dora))
        params = [p for p in M["unet"].parameters() if p.requires_grad]
        for p in params: p.data = p.data.float()
    pnames = [n for n, p in M["unet"].named_parameters() if p.requires_grad]
    M["unet"].enable_gradient_checkpointing()
    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
    opt = torch.optim.AdamW(params, lr=a.lr, weight_decay=0.0)
    warm, total = a.warmup, a.steps
    lam = lambda s: (s + 1) / warm if s < warm else 0.5 * (1 + math.cos(math.pi * min(1.0, (s - warm) / max(1, total - warm))))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lam)
    scaler = torch.amp.GradScaler("cuda")
    ema = [p.detach().clone() for p in params] if a.ema_decay > 0 else None
    step = 0; n_clip = 0; loss_ema = None; band_acc = np.zeros((N_BANDS, 2))
    ck = out / a.ckpt_subdir if a.ckpt_subdir else out; ck.mkdir(parents=True, exist_ok=True)
    st_path = ck / "state.pt"

    train = core.C1Pairs(a.train, a.crop, not a.no_flip)
    if a.limit_train: train.stems = train.stems[:a.limit_train]
    val = None if a.no_val else core.C1Pairs(a.val)
    caches = {}
    if a.cond_cache_dir:
        cd = Path(a.cond_cache_dir); keep = [s for s in train.stems if (cd / f"{s}.pt").exists()]
        print(f"[v2] cond cache: {len(keep)}/{len(train.stems)} train stems have a cache"); train.stems = keep
        if val is not None:
            vd = Path(a.val_cache_dir); val.stems = [s for s in val.stems if (vd / f"{s}.pt").exists()]
        if not train.stems: raise SystemExit("no train stem with cache")
    c_pal = core.load_palette(a.palette).float().to(dev)
    with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
        tok_pal = core.tokens_from_palette(M, c_pal)

    def tokens_for(stem, cache_dir):
        if not a.cond_cache_dir: return tok_pal
        key = (str(cache_dir), stem)
        if key not in caches:
            h = core.load_palette(Path(cache_dir) / f"{stem}.pt").float().to(dev)
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.float16):
                caches[key] = core.tokens_from_palette(M, h)
        return caches[key]

    # ---------------- resume / config
    if st_path.exists():
        from peft import set_peft_model_state_dict
        st = torch.load(st_path, map_location="cpu", weights_only=False)
        res = set_peft_model_state_dict(M["unet"], st["lora"])
        assert not getattr(res, "unexpected_keys", []), res
        opt.load_state_dict(st["opt"]); scaler.load_state_dict(st["scaler"]); sched.load_state_dict(st["sched"]); step = st["step"]
        if ema is not None and st.get("ema") is not None:
            for e, v in zip(ema, st["ema"]): e.copy_(v.to(dev))
        n_clip = st.get("n_clip", 0); loss_ema = st.get("loss_ema"); band_acc = np.array(st.get("band_acc", band_acc))
        assert all(p.dtype == torch.float32 for p in params)
        print(f"[v2] resumed at step {step}")
    else:
        kit = Path(__file__).resolve().parent
        import diffusers, peft, transformers, PIL
        cfg = {**vars(a), "alpha": alpha, "targets": targets, "run_id": a.run_id or out.name,
               "n_lora_params": sum(p.numel() for p in params),
               "step_def": "1 step = 1 optimizer update = accum images", "batch": 1,
               "lr_schedule": f"linear warmup {warm} steps, cosine to 0 at {total}", "optimizer": "AdamW wd 0, betas default",
               "grad_clip": 1.0, "amp": "fp16 autocast + GradScaler; frozen base fp16, LoRA fp32",
               "scheduler_config": dict(ddpm.config), "unet_mode": "eval() (as v1)",
               "lora_init_torch_initial_seed": init_seed_used,
               "loss_ema_def": "loss_ema = 0.98*loss_ema + 0.02*loss_raw (display only)",
               "code_sha256": {f: sha256_file(kit / f) for f in ("train_thera_lora_v2.py", "thera_train_core.py")},
               "versions": {"python": sys.version.split()[0], "torch": torch.__version__, "cuda": torch.version.cuda,
                            "cudnn": torch.backends.cudnn.version(), "diffusers": diffusers.__version__, "peft": peft.__version__,
                            "transformers": transformers.__version__, "numpy": np.__version__, "pillow": PIL.__version__,
                            "gpu": torch.cuda.get_device_name(0), "os": platform.platform()},
               "split_sha256": {"train": sha256_list(train.stems), "val": sha256_list(val.stems) if val else None},
               "n_train": len(train), "n_val": len(val) if val else 0}
        (out / "config.json").write_text(json.dumps(cfg, indent=1, default=str), encoding="utf-8")

    # ---------------- shared fixed val noise
    vn = None
    if val is not None:
        vp = Path(a.val_noise)
        if not vp.exists():
            rgb0, _ = val.full(0); h, w = rgb0.shape[2] // 8, rgb0.shape[3] // 8
            assert len(val) == 30 and not a.cond_cache_dir, "shared val-noise file must be created from full val30"
            vp.parent.mkdir(parents=True, exist_ok=True); make_val_noise(vp, len(val), (h, w))
            print(f"[v2] created shared val noise {vp}")
        vn = torch.load(vp, map_location="cpu", weights_only=False)
        full_stems = sorted(core.C1Pairs(a.val).stems)
        vidx = {s: i for i, s in enumerate(full_stems)}
        cfgp = out / "config.json"; c = json.loads(cfgp.read_text(encoding="utf-8"))
        if "val_noise_sha256" not in c:
            c["val_noise_sha256"] = sha256_file(vp); cfgp.write_text(json.dumps(c, indent=1, default=str), encoding="utf-8")

    tb = None
    if not a.no_tb:
        from torch.utils.tensorboard import SummaryWriter
        tb = SummaryWriter(str(out / "tb"), purge_step=step if step else None)

    def loss_fn(z_rgb, z_tir, tokens, gen, drop_txt, drop_img, t=None, noise=None):
        """Same draw order as core.eps_loss (eps, t, offset) + input perturbation xi drawn last. Returns (mse, t)."""
        if noise is None:
            noise = torch.randn(z_tir.shape, generator=gen, device=z_tir.device, dtype=z_tir.dtype)
        if t is None:
            t = torch.randint(0, ddpm.config.num_train_timesteps, (z_tir.shape[0],), generator=gen, device=z_tir.device)
        if a.noise_offset:
            noise = noise + a.noise_offset * torch.randn((z_tir.shape[0], z_tir.shape[1], 1, 1), generator=gen,
                                                         device=z_tir.device, dtype=z_tir.dtype)
        n_in = noise
        if a.input_perturbation:
            n_in = noise + a.input_perturbation * torch.randn(z_tir.shape, generator=gen, device=z_tir.device, dtype=z_tir.dtype)
        z_t = ddpm.add_noise(z_tir, n_in, t)
        if drop_txt: tokens = torch.zeros_like(tokens)
        if drop_img: z_rgb = torch.zeros_like(z_rgb)
        pred = M["unet"](torch.cat([z_t, z_rgb], 1), t, encoder_hidden_states=tokens.to(z_t.dtype)).sample
        target = noise if a.prediction_type == "epsilon" else ddpm.get_velocity(z_tir, noise, t)
        mse = F.mse_loss(pred.float(), target.float())
        if a.prediction_type == "epsilon": eps_hat = pred.float()
        else:
            ab = acp[t].view(-1, 1, 1, 1).float(); eps_hat = ab.sqrt() * pred.float() + (1 - ab).sqrt() * z_t.float()
        return mse, t, F.mse_loss(eps_hat, noise.float())

    def snr_w(t):
        if a.min_snr_gamma is None: return 1.0
        ab = float(acp[int(t)]); snr = ab / max(1 - ab, 1e-12)
        g = min(snr, a.min_snr_gamma)
        return g / snr if a.prediction_type == "epsilon" else g / (snr + 1)

    @torch.no_grad()
    def do_val(s):
        if val is None: return
        M["unet"].eval(); tv = time.perf_counter()
        L = np.zeros((len(val), vn["t"].shape[1])); E = np.zeros_like(L)
        for i, stem in enumerate(val.stems):
            rgb, tir = val.full(i); j = vidx[stem]
            vae = M["vae"]; dt = next(vae.parameters()).dtype
            z_rgb = vae.encode(rgb.to(dev, dt)).latent_dist.mode() * M["sf"]
            z_tir = vae.encode(tir.to(dev, dt)).latent_dist.mode() * M["sf"]
            tok = tokens_for(stem, a.val_cache_dir)
            for k in range(vn["t"].shape[1]):
                tt = vn["t"][j, k].view(1).to(dev); nz = vn["eps"][j, k][None].to(dev, z_tir.dtype)
                with torch.autocast("cuda", dtype=torch.float16):
                    # fixed noise: no offset / perturbation in val (same objective for every run)
                    z_t = ddpm.add_noise(z_tir, nz, tt)
                    pred = M["unet"](torch.cat([z_t, z_rgb], 1), tt, encoder_hidden_states=tok.to(z_t.dtype)).sample
                tgt = nz if a.prediction_type == "epsilon" else ddpm.get_velocity(z_tir, nz, tt)
                L[i, k] = float(F.mse_loss(pred.float(), tgt.float()))
                if a.prediction_type == "epsilon": E[i, k] = L[i, k]
                else:
                    ab = acp[tt].view(-1, 1, 1, 1).float()
                    E[i, k] = float(F.mse_loss(ab.sqrt() * pred.float() + (1 - ab).sqrt() * z_t.float(), nz.float()))
        band = (vn["t"][[vidx[x] for x in val.stems]].numpy() // 100)
        bl = [float(L[band == b].mean()) for b in range(N_BANDS)]; be = [float(E[band == b].mean()) for b in range(N_BANDS)]
        p = out / "val_loss.csv"; new = not p.exists()
        with open(p, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new: w.writerow(["step", "val_loss", "val_eps_mse"] + [f"band{b}" for b in range(N_BANDS)]
                               + [f"eps_band{b}" for b in range(N_BANDS)] + ["sec"])
            w.writerow([s, f"{L.mean():.6f}", f"{E.mean():.6f}"] + [f"{x:.6f}" for x in bl] + [f"{x:.6f}" for x in be]
                       + [f"{time.perf_counter() - tv:.1f}"])
        if tb:
            tb.add_scalar("val/loss", L.mean(), s); tb.add_scalar("val/eps_mse", E.mean(), s)
            for b in range(N_BANDS): tb.add_scalar(f"val_band/t{b*100:03d}", bl[b], s)
        print(f"[v2] step {s} val_loss {L.mean():.5f} (eps {E.mean():.5f}) {time.perf_counter() - tv:.0f}s", flush=True)

    def do_legacy_val(s):
        if val is None or a.prediction_type != "epsilon" or not a.legacy_val_every: return
        M["unet"].eval()
        v = core.val_eps_mse(M, val, lambda: tok_pal) if not a.cond_cache_dir else float("nan")
        with open(out / "val.csv", "a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([s, f"{v:.6f}"])
        print(f"[v2] step {s} legacy val_eps_mse {v:.5f}", flush=True)

    def lora_sd_from(vals=None):
        if vals is None: return core.lora_state(M["unet"])
        bak = [p.data.clone() for p in params]
        for p, v in zip(params, vals): p.data.copy_(v)
        sd = core.lora_state(M["unet"])
        for p, v in zip(params, bak): p.data.copy_(v)
        return sd

    meta = {"rank": a.rank, "alpha": alpha, "targets": targets, "use_dora": a.use_dora,
            "prediction_type": a.prediction_type, "zt_snr": a.zt_snr}

    def save(s):
        torch.save(lora_sd_from(), ck / f"step_{s:04d}.pt")
        (ck / f"step_{s:04d}.json").write_text(json.dumps(meta), encoding="utf-8")
        if ema is not None:
            torch.save(lora_sd_from(ema), ck / f"step_{s:04d}_ema.pt")
            (ck / f"step_{s:04d}_ema.json").write_text(json.dumps({**meta, "ema_decay": a.ema_decay}), encoding="utf-8")
        torch.save({"lora": lora_sd_from(), "opt": opt.state_dict(), "scaler": scaler.state_dict(), "sched": sched.state_dict(),
                    "step": s, "ema": [e.cpu() for e in ema] if ema is not None else None, "n_clip": n_clip,
                    "loss_ema": loss_ema, "band_acc": band_acc.tolist()}, ck / "state.pt.tmp")
        (ck / "state.pt.tmp").replace(st_path)

    if step == 0 and not (out / "val.csv").exists():
        do_legacy_val(0)
    if step == 0 and not (out / "val_loss.csv").exists():
        do_val(0)
    hdr = ["step", "loss_raw", "loss_w", "loss_ema", "loss_eps_equiv", "lr", "grad_norm", "clipped", "clip_frac", "found_inf",
           "scale", "s_per_step", "gpu_used_MiB", "alloc_peak_MiB", "reserved_peak_MiB", "shared_MiB", "t_micro"]
    lf = open(out / "train_log.csv", "a", newline="", encoding="utf-8"); lw = csv.writer(lf)
    if lf.tell() == 0: lw.writerow(hdr)
    bf = open(out / "train_bands.csv", "a", newline="", encoding="utf-8"); bw = csv.writer(bf)
    if bf.tell() == 0: bw.writerow(["step_end"] + [f"band{b}" for b in range(N_BANDS)] + [f"n{b}" for b in range(N_BANDS)])
    nf = open(out / "lora_norms.csv", "a", newline="", encoding="utf-8"); nw = csv.writer(nf); norm_hdr = nf.tell() > 0
    print(f"[v2] train {len(train)} pairs ({a.train}), val {len(val) if val else 0}, steps {step}->{stop}/{a.steps}, "
          f"r{a.rank}/a{alpha} dora={a.use_dora} conv={a.lora_conv} pred={a.prediction_type} ztsnr={a.zt_snr} "
          f"minsnr={a.min_snr_gamma} ip={a.input_perturbation} offset={a.noise_offset} ema={a.ema_decay}", flush=True)
    t_first = time.perf_counter(); n_done = 0; shared = ""
    while step < stop:
        t0 = time.perf_counter()
        opt.zero_grad(set_to_none=True)
        raw_sum = w_sum = e_sum = 0.0; ts = []
        for k in range(a.accum):
            rng = core.micro_rng(a.seed, step, k); gen = core.torch_gen(dev, a.seed, step, k)
            idx_before = rng.bit_generator.state
            rgb, tir = train.sample(rng)
            z_rgb, z_tir = core.encode(M, rgb, tir, gen)
            dt, di = core.choose_drop(rng, a.p_drop_txt, a.p_drop_img, a.p_drop_both)
            if a.cond_cache_dir:   # stem of the sampled image (re-draw the same index from a copy of the rng state)
                r2 = np.random.default_rng(); r2.bit_generator.state = idx_before
                tok = tokens_for(train.stems[int(r2.integers(len(train)))], a.cond_cache_dir)
            else:
                tok = tok_pal
            with torch.autocast("cuda", dtype=torch.float16):
                mse, t, emse = loss_fn(z_rgb, z_tir, tok, gen, dt, di)
                w = snr_w(t)
                loss = mse if a.min_snr_gamma is None else mse * w
            scaler.scale(loss / a.accum).backward()
            fm = float(mse); raw_sum += fm; w_sum += float(loss); e_sum += float(emse); ti = int(t); ts.append(ti)
            band_acc[min(ti // 100, N_BANDS - 1)] += (fm, 1)
        scaler.unscale_(opt)
        gn = float(torch.nn.utils.clip_grad_norm_(params, 1.0))
        scale_before = scaler.get_scale()
        scaler.step(opt); scaler.update()
        found_inf = scaler.get_scale() < scale_before
        lr_now = sched.get_last_lr()[0]; sched.step()
        if ema is not None and not found_inf:
            with torch.no_grad():
                for e, p in zip(ema, params): e.mul_(a.ema_decay).add_(p.detach(), alpha=1 - a.ema_decay)
        step += 1; n_done += 1
        clipped = math.isfinite(gn) and gn > 1.0; n_clip += int(clipped)
        lr_raw = raw_sum / a.accum
        loss_ema = lr_raw if loss_ema is None else 0.98 * loss_ema + 0.02 * lr_raw
        sps = time.perf_counter() - t0
        v = core.vram(); used = gpu_used_MiB()
        if step % 50 == 0 or n_done == 1: shared = shared_from_monitor()
        lw.writerow([step, f"{lr_raw:.6f}", f"{w_sum / a.accum:.6f}", f"{loss_ema:.6f}", f"{e_sum / a.accum:.6f}", f"{lr_now:.3e}",
                     f"{gn:.4f}", int(clipped), f"{n_clip / step:.4f}", int(found_inf), f"{scaler.get_scale():.0f}", f"{sps:.3f}",
                     f"{used:.0f}", f"{v['alloc_peak_MiB']:.0f}", f"{v['reserved_peak_MiB']:.0f}", shared, " ".join(map(str, ts))])
        if tb:
            tb.add_scalar("train/loss_raw", lr_raw, step); tb.add_scalar("train/loss_w", w_sum / a.accum, step)
            tb.add_scalar("train/loss_ema", loss_ema, step); tb.add_scalar("train/lr", lr_now, step)
            tb.add_scalar("train/grad_norm", gn if math.isfinite(gn) else -1, step); tb.add_scalar("train/clip_frac", n_clip / step, step)
            tb.add_scalar("train/scale", scaler.get_scale(), step); tb.add_scalar("sys/s_per_step", sps, step)
            tb.add_scalar("sys/gpu_used_MiB", used, step)
        if step % 50 == 0:
            m = [band_acc[b, 0] / band_acc[b, 1] if band_acc[b, 1] else float("nan") for b in range(N_BANDS)]
            bw.writerow([step] + [f"{x:.6f}" for x in m] + [int(band_acc[b, 1]) for b in range(N_BANDS)]); bf.flush()
            if tb:
                for b in range(N_BANDS):
                    if band_acc[b, 1]: tb.add_scalar(f"train_band/t{b*100:03d}", m[b], step)
            band_acc[:] = 0
        if step % 100 == 0:
            nr = lora_dw_norms(M["unet"])
            if not norm_hdr: nw.writerow(["step"] + list(nr)); norm_hdr = True
            nw.writerow([step] + [f"{x:.6f}" for x in nr.values()]); nf.flush()
            if tb:
                for k2, x in nr.items(): tb.add_scalar(f"dW/{k2}", x, step)
        if step % 10 == 0 or step == stop:
            lf.flush(); print(f"[v2] step {step}/{a.steps} loss {lr_raw:.4f} lr {lr_now:.2e} gn {gn:.3f} {sps:.2f}s/step "
                              f"gpu {used:.0f} reserved {v['reserved_peak_MiB']:.0f} MiB", flush=True)
        if step % a.save_every == 0 or step == stop:
            save(step)
        if a.legacy_val_every and (step % a.legacy_val_every == 0 or step == stop):
            do_legacy_val(step)
        if step % a.val_every == 0 or step == stop:
            do_val(step)
    lf.close(); bf.close(); nf.close()
    if tb: tb.close()
    rows = list(csv.DictReader(open(out / "train_log.csv", encoding="utf-8")))
    first, last = rows[:50], rows[-50:]
    summ = {"step": step, "steps_total": a.steps, "this_run_steps": n_done,
            "s_per_step_mean_this_run": (time.perf_counter() - t_first) / max(n_done, 1),
            "s_per_step_mean_excl_first": float(np.mean([float(r["s_per_step"]) for r in rows[1:]])) if len(rows) > 1 else None,
            **core.vram(), "gpu_used_max_MiB": max(float(r["gpu_used_MiB"]) for r in rows) if rows else None,
            "loss_first50": float(np.mean([float(r["loss_raw"]) for r in first])) if rows else None,
            "loss_last50": float(np.mean([float(r["loss_raw"]) for r in last])) if rows else None,
            "clip_frac": n_clip / max(step, 1)}
    (out / "run_summary.json").write_text(json.dumps(summ, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))

if __name__ == "__main__":
    main()
