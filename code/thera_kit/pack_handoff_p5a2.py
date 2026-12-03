#!/usr/bin/env python
"""Pack P4/handoff_P5_A2.zip (<= 30 MB) for CP-A round 2: results 1a-1d (summary md/json, per-image csv, 1c decision),
z̄ files (json), the 4-image night152 strip RGB | GT | ThermalGen | TherA NIGHT | NIGHT + darkinit | [+ 2c] | F4 (guide darkinit),
reports (P5/*.md incl. P2b_REPORT, P3_REPORT), P3 smoke results, phases logs and the kit code."""
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

P4 = Path(r"W:\RGB2Thermal\P4"); P5 = P4 / "P5"; MS = P4 / "C1/msrs"; OUT = P4 / "handoff_P5_A2.zip"
STEMS = ["00024N", "00838N", "01004N", "01114N"]   # same 4 night152 images as the CP-A fusion strip
PATTERNS = [
    "P5/*.md",
    "P5/results/night152_darkinit/*", "P5/results/val30_darkinit_ab/*", "P5/results/night152_darkinit_2c/*",
    "P5/results/fusion_night152_darkinit_480/*", "P5/results/fusion_night152_darkinit_256/*",
    "P5/darkinit/*.json", "P5/darkinit/strip_*.png", "P5/vlm_cache/night_night152/_extract_config.json",
    "P5/lora_smoke/smoke_all.json", "P5/lora_smoke/*/smoke_gate.json", "P5/lora_smoke/*/loss.csv", "P5/lora_smoke/*/val.csv",
    "P5/lora_smoke/*/run_config.json", "P5/logs/*phases.txt", "P5/fusion/selected_params.json",
    "thera_pid_kit/*.py", "thera_pid_kit/*.ps1",
]

def strip(out, tile=240):
    cols = [("RGB", MS / "rgb_all"), ("GT", MS / "ir_all"), ("ThermalGen", P4 / "runs/thermalgen_L2e20_msrsN_s42"),
            ("TherA NIGHT", P4 / "runs/thera_matched_msrs_s42"), ("NIGHT+darkinit", P5 / "runs/thera_NIGHT_darkinit_night152_s42")]
    c2 = P5 / "runs/thera_vlm4b_night_darkinit_night152_s42"
    if c2.exists() and len(list(c2.glob("*.png"))) >= 152:
        cols.append(("+2c (VLM4b night)", c2))
    cols.append(("F4 guide darkinit", P5 / "fusion/night152_darkinit/F4"))
    hdr = 18
    W = Image.new("L", (tile * len(cols), hdr + tile * len(STEMS)), 255); dr = ImageDraw.Draw(W)
    for j, (n, _) in enumerate(cols): dr.text((j * tile + 4, 3), n, fill=0)
    for i, s in enumerate(STEMS):
        for j, (n, d) in enumerate(cols):
            p = Path(d) / f"{s}.png"
            if not p.exists(): raise SystemExit(f"missing {p}")
            W.paste(Image.open(p).convert("L").resize((tile, tile), Image.BICUBIC), (j * tile, hdr + i * tile))
        dr.text((4, hdr + i * tile + 4), s, fill=255)
    W.save(out); print(f"[strip] {len(STEMS)} x {len(cols)} -> {out}")

def main():
    (P5 / "darkinit").mkdir(exist_ok=True)
    strip(P5 / "darkinit/strip_night152_darkinit.png")
    files = sorted({p for pat in PATTERNS for p in P4.glob(pat) if p.is_file()})
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(P4).as_posix())
    mb = OUT.stat().st_size / 2**20
    for p in files:
        print(f"{p.stat().st_size / 1024:9.1f} KB  {p.relative_to(P4).as_posix()}")
    print(f"[pack] {len(files)} files -> {OUT} ({mb:.2f} MB)")
    if mb > 30:
        raise SystemExit("handoff > 30 MB")

if __name__ == "__main__":
    main()
