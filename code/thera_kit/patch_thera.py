#!/usr/bin/env python
"""Patch TherA infer_custom.py: --skip-existing (resume), --per-image-seed (order-independent), _timing.csv.
Run from the TherA repo root:  python patch_thera.py
Idempotent: does nothing if already patched. Keeps a .orig backup.
"""
from pathlib import Path
p = Path("infer_custom.py"); s = p.read_text(encoding="utf-8")
if "PATCH_RGB2THERMAL" in s:
    print("already patched"); raise SystemExit
Path("infer_custom.py.orig").write_text(s, encoding="utf-8")
rep = [
 ("import argparse\n", "import argparse\nimport zlib, time  # PATCH_RGB2THERMAL\n"),
 ('    parser.add_argument("--seed", type=int, default=42, help="Random seed")\n',
  '    parser.add_argument("--seed", type=int, default=42, help="Random seed")\n'
  '    parser.add_argument("--skip-existing", action="store_true", help="resume: skip outputs that exist")\n'
  '    parser.add_argument("--per-image-seed", action="store_true", help="seed = base seed + crc32(name)")\n'),
 ('    for img_path in tqdm(image_files, desc="Processing images"):\n        try:\n',
  '    for img_path in tqdm(image_files, desc="Processing images"):\n        try:\n'
  '            _rel = img_path.relative_to(rgb_dir) if args.recursive else Path(img_path.name)\n'
  '            if args.skip_existing and (output_dir / _rel).exists():\n'
  '                skipped += 1\n'
  '                continue\n'
  '            if args.per_image_seed:\n'
  '                _s = (args.seed + zlib.crc32(_rel.as_posix().encode())) % (2**31)\n'
  '                torch.manual_seed(_s)\n'
  '                if torch.cuda.is_available():\n'
  '                    torch.cuda.manual_seed_all(_s)\n'
  '            if torch.cuda.is_available():\n'
  '                torch.cuda.reset_peak_memory_stats()\n'
  '            _t0 = time.perf_counter()\n'),
 ('            successful += 1\n',
  '            if torch.cuda.is_available():\n'
  '                torch.cuda.synchronize()\n'
  '            _mem = torch.cuda.max_memory_allocated() / 2**20 if torch.cuda.is_available() else 0\n'
  '            with open(output_dir / "_timing.csv", "a", encoding="utf-8") as _f:\n'
  '                _f.write(f"{_rel.as_posix()},{time.perf_counter() - _t0:.3f},{_mem:.0f}\\n")\n'
  '            successful += 1\n'),
]
for old, new in rep:
    assert s.count(old) == 1, f"anchor not found/unique: {old[:60]!r}"
    s = s.replace(old, new)
p.write_text(s, encoding="utf-8"); print("patched infer_custom.py")
