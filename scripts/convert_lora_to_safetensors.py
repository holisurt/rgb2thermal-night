#!/usr/bin/env python
"""Convert a P6 LoRA checkpoint (torch .pt state dict saved by thera_train_core.lora_state + sidecar .json) to .safetensors.

The .safetensors file carries the sidecar config in its header metadata (all values are strings):
  format=peft-lora, rank, alpha, targets (json list), use_dora, prediction_type, zt_snr, base_model, base_revision,
  source_sha256 (sha256 of the .pt it was made from), plus any --meta KEY=VALUE.
Checks: the file contains LoRA tensors only (every key has lora_A / lora_B), and every tensor read back from the
.safetensors is bit-identical (torch.equal, same dtype / shape) to the .pt.

  python convert_lora_to_safetensors.py --pt runs/E3b/ckpt/step_4000.pt --out thera-night-lora-F-s0.safetensors
"""
import argparse, hashlib, json
from pathlib import Path

import torch
from safetensors import safe_open
from safetensors.torch import load_file, save_file


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pt", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--base-model", default="donkeymouse/TherA")
    ap.add_argument("--base-revision", default="f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8")
    ap.add_argument("--meta", action="append", default=[], help="extra KEY=VALUE header metadata")
    a = ap.parse_args()
    pt = Path(a.pt); out = Path(a.out)
    sd = torch.load(pt, map_location="cpu", weights_only=True)
    bad = [k for k in sd if not torch.is_tensor(sd[k]) or (".lora_A." not in k and ".lora_B." not in k)]
    if bad: raise SystemExit(f"not a LoRA-only state dict: {bad[:5]}")
    cfg = json.loads(pt.with_suffix(".json").read_text(encoding="utf-8"))
    meta = {"format": "peft-lora", "rank": str(cfg["rank"]), "alpha": str(cfg["alpha"]), "targets": json.dumps(cfg["targets"]),
            "use_dora": str(cfg.get("use_dora", False)).lower(), "prediction_type": cfg.get("prediction_type", "epsilon"),
            "zt_snr": str(cfg.get("zt_snr", False)).lower(), "base_model": a.base_model, "base_revision": a.base_revision,
            "source_sha256": sha256(pt)}
    for kv in a.meta:
        k, v = kv.split("=", 1); meta[k] = v
    out.parent.mkdir(parents=True, exist_ok=True)
    save_file({k: v.contiguous() for k, v in sd.items()}, str(out), metadata=meta)
    back = load_file(str(out))
    assert set(back) == set(sd), "key set differs"
    for k in sd:
        assert back[k].dtype == sd[k].dtype and back[k].shape == sd[k].shape and torch.equal(back[k], sd[k]), k
    with safe_open(str(out), "pt") as f:
        assert f.metadata() == meta
    print(json.dumps({"out": str(out), "sha256": sha256(out), "bytes": out.stat().st_size, "n_tensors": len(sd),
                      "n_params": int(sum(v.numel() for v in sd.values())), "bit_identical": True, "metadata": meta}, indent=1))


if __name__ == "__main__":
    main()
