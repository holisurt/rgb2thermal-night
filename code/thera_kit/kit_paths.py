#!/usr/bin/env python
"""Configurable roots for thera_kit (Docker / other machines).

With NO environment variable set, every function returns the ORIGINAL path of the Windows workstation, so behaviour
(and every path string written into config / run_config files) is unchanged there.

  THERA_ROOT     TherA code: github.com/donkeymouse/TherA @ 48b7394 + patch_thera.py   default W:\\RGB2Thermal\\P4\\TherA
  WEIGHTS_ROOT   <WEIGHTS_ROOT>/TherA          = HF donkeymouse/TherA @ f06978ac (model.pt, merged_models/, TherA_VLM/,
                                                 stable-diffusion/, palettes/)        default <THERA_ROOT>/weights
                 <WEIGHTS_ROOT>/llava-v1.5-7b  = HF liuhaotian/llava-v1.5-7b @ 4481d27 default F:\\RGB2Thermal_P5\\weights\\llava-v1.5-7b
                 (THERA_WEIGHTS / LLAVA_BASE override the two sub-paths individually)
  DATA_ROOT      prepared data, layout in docs/DOCKER.md (C1/msrs, C1/train_night, C1/val30_night, MSRS/..., ...)
                 default = the original P4 / P5 / P6 locations
  RUNS_ROOT      outputs and shared run files (val_noise_fixed.pt, cpu/<job>, ...)  default W:\\RGB2Thermal\\P4\\P6
  HF_HOME        Hugging Face cache (CLIP ViT-L/14-336 for the VLM); read by huggingface_hub itself, not here
"""
import os
from pathlib import Path

P4_DEFAULT = Path(r"W:\RGB2Thermal\P4")
LLAVA_DEFAULT = Path(r"F:\RGB2Thermal_P5\weights\llava-v1.5-7b")


def _env(name):
    v = os.environ.get(name, "").strip()
    return Path(v) if v else None


def thera_root():
    return _env("THERA_ROOT") or (P4_DEFAULT / "TherA")


def thera_weights():
    w = _env("THERA_WEIGHTS")
    if w: return w
    r = _env("WEIGHTS_ROOT")
    return (r / "TherA") if r else (thera_root() / "weights")


def llava_base():
    b = _env("LLAVA_BASE")
    if b: return b
    r = _env("WEIGHTS_ROOT")
    return (r / "llava-v1.5-7b") if r else LLAVA_DEFAULT


def require(path, what, env, marker=None):
    """Exit with a clear message if `path` (or `path/marker`) does not exist. Without the env var the defaults point to
    the original workstation (W:\\, F:\\), which other machines do not have -> say which variable to set."""
    p = Path(path) / marker if marker else Path(path)
    if not p.exists():
        raise SystemExit(f"{what} not found: {p}\n  set {env} (see docs/QUICKSTART.md); "
                         f"{env} is {'set to ' + repr(os.environ[env]) if os.environ.get(env) else 'NOT set, so the workstation default was used'}")
    return path


def utf8_stdio():
    """TherA / LLaVA print non-ASCII characters (e.g. U+2713). On Windows, redirected stdout uses the ANSI code page
    (cp1252) and raises UnicodeEncodeError unless PYTHONUTF8=1 -> force UTF-8 (output only, no effect on results)."""
    import sys
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="backslashreplace")
        except (AttributeError, ValueError):
            pass


def data(rel, default):
    """<DATA_ROOT>/<rel> if DATA_ROOT is set, else the original Windows path `default`."""
    r = _env("DATA_ROOT")
    return (r / rel) if r else Path(default)


def runs(rel, default):
    """<RUNS_ROOT>/<rel> if RUNS_ROOT is set, else the original Windows path `default`."""
    r = _env("RUNS_ROOT")
    return (r / rel) if r else Path(default)
