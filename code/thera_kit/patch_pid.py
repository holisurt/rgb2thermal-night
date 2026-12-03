#!/usr/bin/env python
"""Patch PID for modern torch/lightning + resumable, seeded inference with timing.
Run from the PID repo root:  python patch_pid.py
"""
from pathlib import Path
OLD_IMP = "from pytorch_lightning.utilities.distributed import rank_zero_only"
NEW_IMP = ("try:\n    from pytorch_lightning.utilities.distributed import rank_zero_only\n"
           "except Exception:  # PATCH_RGB2THERMAL: PL>=1.6 moved it\n"
           "    from pytorch_lightning.utilities.rank_zero import rank_zero_only")
for f in ["ldm/models/diffusion/ddpm_tev.py", "ldm/models/diffusion/ddpm.py", "main.py"]:
    p = Path(f); s = p.read_text(encoding="utf-8")
    if OLD_IMP in s and "PATCH_RGB2THERMAL" not in s:
        p.write_text(s.replace(OLD_IMP, NEW_IMP), encoding="utf-8"); print("patched", f)

p = Path("scripts/rgb2ir_vqf8.py"); s = p.read_text(encoding="utf-8")
if "PATCH_RGB2THERMAL" in s:
    print("script already patched"); raise SystemExit
Path("scripts/rgb2ir_vqf8.py.orig").write_text(s, encoding="utf-8")
rep = [
 ("import argparse, os, sys, glob\n", "import argparse, os, sys, glob, zlib, time  # PATCH_RGB2THERMAL\n"),
 ('    opt = parser.parse_args()\n',
  '    parser.add_argument("--seed", type=int, default=42)\n'
  '    parser.add_argument("--skip-existing", action="store_true")\n'
  '    opt = parser.parse_args()\n'),
 ('                outpath = os.path.join(opt.outdir, os.path.split(visible)[1])\n',
  '                _name = os.path.splitext(os.path.split(visible)[1])[0] + ".png"\n'
  '                outpath = os.path.join(opt.outdir, _name)\n'
  '                if opt.skip_existing and os.path.exists(outpath):\n'
  '                    continue\n'
  '                _s = (opt.seed + zlib.crc32(_name.encode())) % (2**31)\n'
  '                torch.manual_seed(_s); torch.cuda.manual_seed_all(_s)\n'
  '                torch.cuda.reset_peak_memory_stats(); _t0 = time.perf_counter()\n'),
 ('                Image.fromarray(predicted_image.astype(np.uint8)).save(outpath)',
  '                Image.fromarray(predicted_image.astype(np.uint8)).save(outpath)\n'
  '                torch.cuda.synchronize()\n'
  '                with open(os.path.join(opt.outdir, "_timing.csv"), "a") as _f:\n'
  '                    _f.write(f"{_name},{time.perf_counter()-_t0:.3f},{torch.cuda.max_memory_allocated()/2**20:.0f}\\n")\n'),
]
for old, new in rep:
    assert s.count(old) == 1, f"anchor not found/unique: {old[:60]!r}"
    s = s.replace(old, new)
p.write_text(s, encoding="utf-8"); print("patched scripts/rgb2ir_vqf8.py")
