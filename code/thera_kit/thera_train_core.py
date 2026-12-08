#!/usr/bin/env python
"""Shared training core for TherA adaptation (P2 2b learn_palette.py, P3 train_thera_lora.py). See P5/AUDIT_THERA_TRAIN.md.

Model     : loaded with TherA's own infer_custom.load_models (imported, file not modified) -> same 8-ch UNet, frozen
            TextAdapter, SD VAE as inference. Frozen weights are cast to fp16 for training (diffusers textual-inversion
            practice); evaluation is always done separately with infer_custom.py (fp32 UNet), so this does not change eval.
Objective : eps-prediction MSE, DDPM 1000 steps (betas of weights/stable-diffusion/scheduler), t ~ U{0..999},
            UNet input cat[z_t(TIR), z(RGB)], z = vae.encode(x) * scaling_factor (RGB: mode() as inference, TIR: sample()).
Condition : palette tensor c [L,4096] -> adapter -> tokens [1,L,768]. CFG nulls are the inference nulls: tokens -> 0
            (after the adapter), RGB latent -> 0. Dropout probabilities are a choice (not in TherA code) [H].
Data      : C1 dir (rgb_all/, ir_all/, 480 px): same random crop for RGB/TIR, optional h-flip; TIR gray -> 3 channels; [-1,1].
Seeding   : every micro-step draws from rng(seed, step, micro) -> resume gives the identical sample stream.
"""
import sys, zlib
from argparse import Namespace
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image

import kit_paths as KP

THERA = KP.thera_root()        # default W:\RGB2Thermal\P4\TherA (env THERA_ROOT)
THERA_W = KP.thera_weights()   # default THERA\weights (env THERA_WEIGHTS / WEIGHTS_ROOT)
EXTS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

def load_thera(device="cuda", thera_root=THERA, train_dtype=torch.float16):
    """Returns dict(ic, vae, unet, adapter, ddpm, sf, device). All weights frozen, eval mode, cast to train_dtype."""
    sys.path.insert(0, str(thera_root))
    import infer_custom as ic
    from diffusers import DDPMScheduler
    w = THERA_W if Path(thera_root) == THERA else Path(thera_root) / "weights"
    args = Namespace(checkpoint=str(w), merged_model_path=str(w / "merged_models"), pretrained_sd=str(w / "stable-diffusion"),
                     reference_cache="(training)", cache_dir=None, device=device, llava_base_path=None, llava_lora_path=None)
    vae, unet, adapter, sched, _, dev = ic.load_models(args)
    for m in (vae, unet, adapter):
        m.requires_grad_(False); m.eval(); m.to(dtype=train_dtype)
    ddpm = DDPMScheduler.from_config(sched.config)   # same betas / num_train_timesteps, prediction_type epsilon
    assert ddpm.config.prediction_type == "epsilon", ddpm.config.prediction_type
    return {"ic": ic, "vae": vae, "unet": unet, "adapter": adapter, "ddpm": ddpm,
            "sf": vae.config.scaling_factor, "device": dev}

def load_palette(path):
    t = torch.load(path, map_location="cpu", weights_only=True)
    return t[0] if t.ndim == 3 else t

def save_palette(c, path):
    """Same format as weights/palettes/NIGHT.pt: 2-D [L,4096] float16 tensor (usable with --reference-cache)."""
    torch.save(c.detach().to(torch.float16).cpu().clone(), path)

class C1Pairs:
    def __init__(self, c1_dir, crop=256, flip=False):
        c1 = Path(c1_dir)
        R = {p.stem: p for p in (c1 / "rgb_all").iterdir() if p.suffix.lower() in EXTS}
        G = {p.stem: p for p in (c1 / "ir_all").iterdir() if p.suffix.lower() in EXTS}
        self.stems = sorted(set(R) & set(G)); self.R, self.G = R, G
        self.crop, self.flip, self._cache = crop, flip, {}
        if not self.stems:
            raise SystemExit(f"no rgb/ir pairs in {c1}")

    def __len__(self):
        return len(self.stems)

    def _load(self, i):
        if i not in self._cache:
            s = self.stems[i]
            self._cache[i] = (np.asarray(Image.open(self.R[s]).convert("RGB")),
                              np.asarray(Image.open(self.G[s]).convert("L").convert("RGB")))
        return self._cache[i]

    @staticmethod
    def _t(a):
        return torch.from_numpy(np.ascontiguousarray(a)).permute(2, 0, 1).float().div(127.5).sub(1)[None]

    def sample(self, rng):
        """Random image, same random crop for RGB/TIR, optional flip. Returns (rgb, tir) [1,3,crop,crop] in [-1,1]."""
        rgb, tir = self._load(int(rng.integers(len(self))))
        h, w = rgb.shape[:2]; c = self.crop
        y, x = int(rng.integers(h - c + 1)), int(rng.integers(w - c + 1))
        rgb, tir = rgb[y:y + c, x:x + c], tir[y:y + c, x:x + c]
        if self.flip and rng.random() < 0.5:
            rgb, tir = rgb[:, ::-1], tir[:, ::-1]
        return self._t(rgb), self._t(tir)

    def full(self, i):
        rgb, tir = self._load(i)
        return self._t(rgb), self._t(tir)

def micro_rng(seed, step, micro):
    return np.random.default_rng([seed, step, micro])

def torch_gen(device, seed, step, micro):
    return torch.Generator(device=device).manual_seed(zlib.crc32(f"{seed}/{step}/{micro}".encode()))

@torch.no_grad()
def encode(M, rgb, tir, gen):
    vae, dev = M["vae"], M["device"]
    dt = next(vae.parameters()).dtype
    z_rgb = vae.encode(rgb.to(dev, dt)).latent_dist.mode() * M["sf"]
    z_tir = vae.encode(tir.to(dev, dt)).latent_dist.sample(generator=gen) * M["sf"]
    return z_rgb, z_tir

def tokens_from_palette(M, c):
    """c [L,4096] (fp32 param) -> adapter tokens [1,L,768]. Call inside autocast."""
    return M["adapter"](c[None])

def choose_drop(rng, p_txt, p_img, p_both):
    r = rng.random()
    if r < p_txt: return True, False
    if r < p_txt + p_img: return False, True
    if r < p_txt + p_img + p_both: return True, True
    return False, False

def eps_loss(M, z_rgb, z_tir, tokens, gen, drop_txt=False, drop_img=False, t=None, noise_offset=0.0):
    """IP2P-style eps-MSE. Nulls = inference nulls (zeros after adapter / zero RGB latent). Call inside autocast.
    noise_offset > 0 (CP-A round 2, terminal-SNR leak): noise = eps + offset * N(0,1)[B,C,1,1] (target = that noise).
    With 0 no extra random numbers are drawn -> identical sample stream to the gated core."""
    unet, ddpm = M["unet"], M["ddpm"]
    noise = torch.randn(z_tir.shape, generator=gen, device=z_tir.device, dtype=z_tir.dtype)
    if t is None:
        t = torch.randint(0, ddpm.config.num_train_timesteps, (z_tir.shape[0],), generator=gen, device=z_tir.device)
    if noise_offset:   # drawn after eps and t -> same eps / t as an offset-0 run with the same seed
        noise = noise + noise_offset * torch.randn((z_tir.shape[0], z_tir.shape[1], 1, 1), generator=gen,
                                                   device=z_tir.device, dtype=z_tir.dtype)
    z_t = ddpm.add_noise(z_tir, noise, t)
    if drop_txt: tokens = torch.zeros_like(tokens)
    if drop_img: z_rgb = torch.zeros_like(z_rgb)
    pred = unet(torch.cat([z_t, z_rgb], 1), t, encoder_hidden_states=tokens.to(z_t.dtype)).sample
    return F.mse_loss(pred.float(), noise.float())

@torch.no_grad()
def val_eps_mse(M, ds, tokens_fn, ts=(100, 300, 500, 700, 900), seed=12345):
    """Fixed-noise eps-MSE on full-size val images (paired across checkpoints: same noise, same t)."""
    out = []
    for i in range(len(ds)):
        rgb, tir = ds.full(i)
        g = torch_gen(M["device"], seed, i, 0)
        z_rgb, z_tir = encode(M, rgb, tir, g)
        with torch.autocast("cuda", dtype=torch.float16):
            tok = tokens_fn()
            for t in ts:
                tt = torch.full((1,), t, device=M["device"], dtype=torch.long)
                out.append(float(eps_loss(M, z_rgb, z_tir, tok, g, t=tt)))
    return float(np.mean(out))

def add_lora(unet, rank=16, alpha=16, targets=("to_q", "to_k", "to_v", "to_out.0")):
    """P3: LoRA on all attention projections (self + cross) via peft; LoRA params kept in fp32."""
    from peft import LoraConfig
    unet.add_adapter(LoraConfig(r=rank, lora_alpha=alpha, init_lora_weights="gaussian", target_modules=list(targets)))
    params = [p for p in unet.parameters() if p.requires_grad]
    for p in params:
        p.data = p.data.float()
    return params

def lora_state(unet):
    from peft import get_peft_model_state_dict
    return {k: v.detach().cpu() for k, v in get_peft_model_state_dict(unet).items()}

def vram():
    return {"alloc_peak_MiB": torch.cuda.max_memory_allocated() / 2**20,
            "reserved_peak_MiB": torch.cuda.max_memory_reserved() / 2**20}
