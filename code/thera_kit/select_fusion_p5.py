#!/usr/bin/env python
"""PF step 3 (decision 2026-10-28: dev = night30). Generate every grid config of fuse.py on the dev set, score them with
diag_eval_v2 (--size 480 --tol 4), pick one config per method:
  maximize mef1_stretch  s.t.  c_leak <= c_leak(F0) + 0.01  and  pearson >= pearson(F0) - 0.02   (dev-set means)
Writes <out>/selected_params.json and <out>/selection_table.md. Resumable (fuse --skip-existing, eval reused if present).

  python select_fusion_p5.py --tg runs/thermalgen_L2e20_msrsN_s42 --thera runs/thera_matched_msrs_s42 \
     --rgb C1/msrs/rgb_all --gt C1/msrs/ir_all --names-dir C1/msrs/rgb_night30 --work P5/fusion/sel_night30 --out P5/fusion
"""
import argparse, json, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
GRID = ([("F0", {})] +
        [(m, {"r": r, "eps": e}) for m in ("F1", "F2") for r in (2, 4, 8) for e in (1e-4, 1e-3, 1e-2)] +
        [("F3", {"w": w}) for w in (0.5, 1.0)] +
        [("F4", {"w": w, "tau_pct": t}) for w in (0.5, 1.0) for t in (70, 80, 90)])

def tag(m, p):
    return m + "".join(f"_{k}{v:g}" for k, v in p.items())

def run(cmd):
    print(">>", " ".join(map(str, cmd)), flush=True)
    subprocess.run(list(map(str, cmd)), check=True)

def main():
    ap = argparse.ArgumentParser()
    for k in ("tg", "thera", "rgb", "gt", "names_dir", "work", "out"):
        ap.add_argument("--" + k.replace("_", "-"), required=True)
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args()
    work, out = Path(a.work), Path(a.out); work.mkdir(parents=True, exist_ok=True)
    preds = []
    for m, p in GRID:
        d = work / tag(m, p)
        guide = {"F0": None, "F1": a.rgb}.get(m, a.thera)
        cmd = [sys.executable, KIT / "fuse.py", "--tg", a.tg, "--method", m, "--names-dir", a.names_dir,
               "--out", d, "--skip-existing"] + (["--guide", guide] if guide else [])
        cmd += sum(([f"--{k.replace('_', '-')}", v] for k, v in p.items()), [])
        run(cmd); preds += ["--pred", f"{tag(m, p)}={d}"]
    ev = work / "eval480"
    if not (ev / "summary.json").exists():
        run([sys.executable, KIT / "diag_eval_v2.py", "--gt", a.gt, "--rgb", a.rgb, "--names-dir", a.names_dir,
             "--size", 480, "--tol", 4, "--no-kid", "--no-baselines", "--device", a.device, "--out", ev] + preds)
    S = json.loads((ev / "summary.json").read_text(encoding="utf-8"))
    M = S["models"]; f0 = M["F0"]
    leak_max, pear_min = f0["c_leak"][0] + 0.01, f0["pearson"][0] - 0.02
    sel, rows = {}, []
    for m, p in GRID:
        t = tag(m, p); d = M[t]
        ok = d["c_leak"][0] <= leak_max and d["pearson"][0] >= pear_min
        rows.append((m, t, d["mef1_stretch"][0], d["c_leak"][0], d["pearson"][0], d["hot_frac"][0], d["dists"][0], ok))
        if ok and (m not in sel or d["mef1_stretch"][0] > sel[m]["dev"]["mef1_stretch"]):
            sel[m] = {"params": p, "tag": t, "dev": {k: d[k][0] for k in
                      ("mef1_stretch", "c_leak", "pearson", "hot_frac", "spearman", "dists", "lpips", "ssim", "c_lost")}}
    for m in ("F0", "F1", "F2", "F3", "F4"):
        sel.setdefault(m, {"params": None, "tag": None, "note": "no config satisfies the constraints on dev"})
    res = {"dev_set": {"names_dir": a.names_dir, "n": S["set"]["n"], "size": 480, "tol": 4},
           "inputs": {"tg": a.tg, "thera": a.thera, "rgb_guide_F1": a.rgb},
           "criterion": "max mef1_stretch s.t. c_leak <= c_leak(F0)+0.01 and pearson >= pearson(F0)-0.02 (dev means)",
           "F0_ref": {"c_leak": f0["c_leak"][0], "pearson": f0["pearson"][0], "mef1_stretch": f0["mef1_stretch"][0]},
           "bounds": {"c_leak_max": leak_max, "pearson_min": pear_min},
           "fixed": {"levels": 4, "gate_sigma": 2.0, "gf_norm": "p1-p99 per image"},
           "selected": sel, "eval_summary": str(ev / "summary.json")}
    (out / "selected_params.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    L = [f"# Fusion parameter selection on dev = night30 (480 px, tol 4)", "",
         f"Criterion: {res['criterion']}. F0: leak {f0['c_leak'][0]:.4f}, pearson {f0['pearson'][0]:.4f} "
         f"-> leak <= {leak_max:.4f}, pearson >= {pear_min:.4f}.", "",
         "| method | config | mef1_stretch | leak | pearson | hot_frac | DISTS | feasible | selected |", "|---|---|---|---|---|---|---|---|---|"]
    for m, t, mf, lk, pr, hf, ds, ok in rows:
        L.append(f"| {m} | {t} | {mf:.4f} | {lk:.4f} | {pr:.4f} | {hf:.3f} | {ds:.4f} | {'yes' if ok else 'no'} | "
                 f"{'**SEL**' if sel[m].get('tag') == t else ''} |")
    (out / "selection_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))

if __name__ == "__main__":
    main()
