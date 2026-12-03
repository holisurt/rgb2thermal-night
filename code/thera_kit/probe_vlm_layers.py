#!/usr/bin/env python
"""2c diagnostic: which LLaVA hidden state matches TherA's palette space? For one val30 image + the original prompt,
compare (cosine per token block, absmax, norm) hidden_states[k] for several k and the pre-final-norm output with
palettes/NIGHT.pt. Also: VRAM peak at load vs during forward, with LoRA weights created in fp16 (default dtype trick).
Run with vlm_venv.  python probe_vlm_layers.py --image <png> --out <json>
"""
import argparse, json, sys
from pathlib import Path
import torch
from PIL import Image

THERA = Path(r"W:\RGB2Thermal\P4\TherA"); BASE = Path(r"F:\RGB2Thermal_P5\weights\llava-v1.5-7b")
PROMPT = "How would this RGB scene appear in long-wave thermal infrared spectrum"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--image", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--no-lora", action="store_true", help="base LLaVA only (no TherA_VLM LoRA / projector)")
    a = ap.parse_args()
    sys.path.insert(0, str(THERA))
    import llava.model.builder as B
    _BnB = B.BitsAndBytesConfig
    B.BitsAndBytesConfig = lambda **kw: _BnB(**kw, llm_int8_skip_modules=["mm_projector", "lm_head"])
    from llava.model.frozen_llava_extractor import FrozenLLaVAExtractor
    torch.set_default_dtype(torch.float16)          # LoRA layers created in fp16 (r128 x 7 proj x 32 layers ~ 320M params)
    ex = FrozenLLaVAExtractor(str(BASE), None if a.no_lora else str(THERA / "weights/TherA_VLM"), device="cuda",
                              load_4bit=True, merge_lora=False)
    torch.set_default_dtype(torch.float32)
    nl = torch.load(THERA / "weights/TherA_VLM/non_lora_trainables.bin", map_location="cpu")
    sd = {k: v for k, v in ex.model.state_dict().items() if "mm_projector" in k}
    proj_check = {}
    for k, v in nl.items():
        m = [kk for kk in sd if kk.endswith(k.split("mm_projector.")[1]) and "mm_projector" in kk]
        proj_check[k] = (float((sd[m[0]].float().cpu() - v.float()).abs().max()) if m else "not found")
    load_peak = torch.cuda.max_memory_allocated() / 2**20; load_res = torch.cuda.max_memory_reserved() / 2**20
    lora_dt = sorted({str(p.dtype) for n, p in ex.model.named_parameters() if "lora_" in n})
    torch.cuda.reset_peak_memory_stats()
    pre = {}
    base = ex.model.get_base_model() if hasattr(ex.model, "get_base_model") else ex.model
    h = base.model.norm.register_forward_hook(lambda m, i, o: pre.__setitem__("prenorm", i[0].detach().float().cpu()))
    ids, img = ex.prepare_inputs([Image.open(a.image).convert("RGB")], [PROMPT])
    with torch.no_grad():
        out = ex.model(input_ids=ids, images=img.half(), return_dict=True, output_hidden_states=True)
    h.remove()
    fwd_peak = torch.cuda.max_memory_allocated() / 2**20
    night = torch.load(THERA / "weights/palettes/NIGHT.pt", map_location="cpu", weights_only=True).float()
    hs = {f"hs[{k}]": out.hidden_states[k][0].float().cpu() for k in (-1, -2, -3, -5, -9, -17)}
    hs["prenorm_last"] = pre["prenorm"][0]
    cs = lambda x, y, sl: float(torch.nn.functional.cosine_similarity(x[sl], y[sl], dim=-1).mean())
    res = {"no_lora": a.no_lora, "mm_projector_max_abs_diff_vs_TherA_VLM": proj_check,
           "n_hidden_states": len(out.hidden_states), "L": int(out.hidden_states[-1].shape[1]), "lora_dtypes": lora_dt,
           "vram_MiB": {"load_peak_alloc": load_peak, "load_peak_reserved": load_res, "forward_peak_alloc": fwd_peak},
           "night": {"absmax": float(night.abs().max()), "norm_tok": float(night.norm(dim=-1).mean())}, "layers": {}}
    for k, v in hs.items():
        res["layers"][k] = {"cos_img_block": cs(v, night, slice(1, 577)), "cos_tail15": cs(v, night, slice(-15, None)),
                            "cos_tok0": cs(v, night, slice(0, 1)), "absmax": float(v.abs().max()), "norm_tok": float(v.norm(dim=-1).mean())}
    Path(a.out).write_text(json.dumps(res, indent=1), encoding="utf-8"); print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
