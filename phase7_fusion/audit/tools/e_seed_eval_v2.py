#!/usr/bin/env python
"""CP0-finish phase E (D21, TEST_LOG #29; D20 config unchanged). New file; e_seed_eval.py is NOT modified.
Changes vs e_seed_eval.py: seed 42 is NOT recomputed (frozen D20 values from P4/P5/fusion_region/analysis.json,
'night152-clean' section; A3b showed recomputation is bit-identical); temp dir = this session's scratchpad; PSNR added;
per-seed D20 criteria (on clean98, the only set with TherA-B seeds 43+); E-TG10 (TG seeds 45..51 on clean98, TG only;
TG 43/44 on clean98 come from the b_s43 / b_s44 runs, TG 42 frozen).
  b K      : R2-B_K = 0.5*TG_K + 0.5*tone_match(B_K) (fusion_region.tone_match / to_u8) in a TEMP dir (deleted afterwards);
             diag_eval_v2 (256, tol 2, CPU, --no-kid --no-baselines) on clean98 for TG_K, B_K, R2-B_K; object recall with
             eval_adapter (identical to p6_objects_v2 on MSRS, adapter_tests T4-ref) -> audit/seed_eval/b_sK
  tg10     : diag_eval_v2 + eval_adapter recall for TG seeds 45..51 on clean98 -> audit/seed_eval/tg10_clean98
  summary  : checkpoints/seed_variance.csv (config, seed, metric, value) + checkpoints/seed_summary.md
No parameter is chosen; every completed seed is reported; no new conclusion."""
import csv, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

KIT = Path(r"W:\RGB2Thermal\P4\thera_pid_kit"); sys.path.insert(0, str(KIT)); sys.path.insert(0, str(Path(__file__).resolve().parent))
A = Path(r"W:\RGB2Thermal\audit"); OUT = A / "seed_eval"; CK = Path(r"W:\RGB2Thermal\checkpoints")
MS = Path(r"W:\RGB2Thermal\P4\C1\msrs"); MSR = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test")
TMP = Path(r"C:\Users\USER\AppData\Local\Temp\claude\s\461326375055\scratchpad\e_tmp")
ANALYSIS = Path(r"W:\RGB2Thermal\P4\P5\fusion_region\analysis.json")
CLEAN = sorted(json.loads(Path(r"W:\RGB2Thermal\P4\P6\night152_clean\night152_clean.json").read_text(encoding="utf-8"))["keep"])
MAN = json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))
MET = ["pearson", "recall_person", "recall_vehicle", "false_hot_per_img", "dists", "psnr", "hot_frac"]
IMG_MET = ["pearson", "false_hot_per_img", "dists", "psnr", "hot_frac"]
TG10 = list(range(45, 52))


def tg_dir(k):
    return Path(r"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42") if k == 42 else Path(rf"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_night152_s{k}")


def b_dir(k):
    return Path(rf"W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s{k}")


def diag(preds, out):
    nd = OUT / "clean98_names"; nd.mkdir(parents=True, exist_ok=True)   # empty name placeholders (same as e_seed_eval.py)
    for s in CLEAN:
        if not (nd / f"{s}.png").exists():
            (nd / f"{s}.png").write_bytes(b"")
    cmd = [sys.executable, str(KIT / "diag_eval_v2.py"), "--gt", str(MS / "ir_all"), "--rgb", str(MS / "rgb_all"),
           "--manifest", str(MS / "manifest_night152.json"), "--no-kid", "--no-baselines", "--device", "cpu", "--size", "256", "--tol", "2",
           "--out", str(out), "--names-dir", str(nd)]
    for n, d in preds.items():
        cmd += ["--pred", f"{n}={d}"]
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    r = subprocess.run(cmd, cwd=str(KIT), env=env, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stdout[-1500:] + r.stderr[-1500:])


def objects_eval(preds_dirs, out):
    import eval_adapter as EA
    rows = []
    for s in CLEAN:
        it = next(i for i in MAN["items"] if Path(i["name"]).stem == s)
        g = EA.load_eval(MS / "ir_all" / f"{s}.png")
        objs = EA.mask_objects(Image.open(MSR / "Segmentation_labels" / f"{s}.png"), EA.CLASSES["MSRS"], box=tuple(it["crop_box"]))
        rows += EA.object_rows(g, {m: EA.load_eval(d / f"{s}.png") for m, d in preds_dirs.items()}, objs, s)
    rec = {m: {c: EA.recall(rows, c, m) for c in ("person", "vehicle")} for m in preds_dirs}
    (out / "recall.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    with open(out / "per_object.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)


def run_b(k):
    import fusion_region as fr
    from struct_eval import load_gray
    TMP.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=f"r2b_s{k}_", dir=str(TMP)))
    try:
        for s in CLEAN:
            tg = load_gray(tg_dir(k) / f"{s}.png", 256).astype(np.float64)
            sb = load_gray(b_dir(k) / f"{s}.png", 256).astype(np.float64)
            Image.fromarray(fr.to_u8(0.5 * tg + 0.5 * fr.tone_match(sb, tg))).save(tmp / f"{s}.png")
        out = OUT / f"b_s{k}"
        diag({f"TG_s{k}": tg_dir(k), f"B_s{k}": b_dir(k), f"R2B_s{k}": tmp}, out)
        objects_eval({"TG": tg_dir(k), "B": b_dir(k), "R2-B": tmp}, out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)   # own temporary files only; R2-B images are not kept


def run_tg10():
    out = OUT / "tg10_clean98"
    diag({f"TG_s{k}": tg_dir(k) for k in TG10}, out)
    objects_eval({f"TG_s{k}": tg_dir(k) for k in TG10}, out)


def img_means(per_csv, model):
    rows = [r for r in csv.DictReader(open(per_csv, encoding="utf-8")) if r["model"] == model and r["name"] in set(CLEAN)]
    o = {}
    for m in IMG_MET:
        v = [float(r[m]) for r in rows if r[m] not in ("", "nan")]
        v = [x for x in v if x == x]
        o[m] = float(np.mean(v)) if v else float("nan")
    return o, rows


def criteria(d, k):
    """D20 criteria R2-B vs TG for seed k on clean98 (same rules/bootstraps as D20)."""
    from struct_eval import boot_ci
    _, rt = img_means(d / "per_image.csv", f"TG_s{k}"); _, rr = img_means(d / "per_image.csv", f"R2B_s{k}")
    tgv = {r["name"]: r for r in rt}; rrv = {r["name"]: r for r in rr}
    dp = [float(rrv[s]["pearson"]) - float(tgv[s]["pearson"]) for s in CLEAN]
    pm, plo, phi = boot_ci(dp)
    dd = np.mean([float(rrv[s]["dists"]) - float(tgv[s]["dists"]) for s in CLEAN])
    dfh = np.mean([float(rrv[s]["false_hot_per_img"]) - float(tgv[s]["false_hot_per_img"]) for s in CLEAN])
    # person recall, paired on the same objects, cluster bootstrap over images (p6_objects_paired.py rule: 2000x, seed 0)
    objs = {}
    for r in csv.DictReader(open(d / "per_object.csv", encoding="utf-8")):
        if r["cls"] != "person":
            continue
        key = (r["stem"], r.get("obj", r.get("inst", "")))
        objs.setdefault(r["stem"], {}).setdefault(key, {})[r["model"]] = r["pred_hot"] == "True"
        objs[r["stem"]][key]["_gt"] = r["gt_hot"] == "True"
    stems = sorted(objs)
    flat = lambda ss: [o for s in ss for o in objs[s].values() if o["_gt"] and "TG" in o and "R2-B" in o]   # same objects only
    rec = lambda L, m: sum(o[m] for o in L) / len(L) if L else np.nan
    f0 = flat(stems); dr = rec(f0, "R2-B") - rec(f0, "TG")
    rng = np.random.default_rng(0); bs = []
    for _ in range(2000):
        L = flat([stems[j] for j in rng.choice(len(stems), len(stems))])
        x = rec(L, "R2-B") - rec(L, "TG")
        if np.isfinite(x):
            bs.append(x)
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return {"c1": [bool(dr >= 0.05 and lo > 0), f"{dr:+.3f} [{lo:+.3f}, {hi:+.3f}]"],
            "c2": [bool(plo >= -0.01), f"{pm:+.3f} [{plo:+.3f}, {phi:+.3f}]"],
            "c3": [bool(dd <= 0.01), f"{dd:+.3f}"], "c4": [bool(dfh <= 1.5), f"{dfh:+.2f}"]}


def summary():
    an = json.loads(ANALYSIS.read_text(encoding="utf-8"))["night152-clean"]
    var = []   # (config, seed, metric, value, source)
    src42 = "frozen D20 analysis.json[night152-clean] (not recomputed; A3b bit-identical)"
    for cfg, key in (("TG", "ThermalGen"), ("B", "TherA_VLM4b_night_darkinit"), ("R2-B", "R2-B")):
        for m in IMG_MET:
            var.append((cfg, 42, m, an["abs"][key][m][0], src42))
        var.append((cfg, 42, "recall_person", an["objects"][key]["person"][0], src42))
        var.append((cfg, 42, "recall_vehicle", an["objects"][key]["car"][0], src42))
    crit = {42: {c: v for c, v in an["criteria"]["R2-B"].items()}}
    done_b = []
    for k in range(43, 61):
        d = OUT / f"b_s{k}"
        if not (d / "recall.json").exists():
            continue
        done_b.append(k); rec = json.loads((d / "recall.json").read_text(encoding="utf-8"))
        for cfg, model in (("TG", f"TG_s{k}"), ("B", f"B_s{k}"), ("R2-B", f"R2B_s{k}")):
            mk, _ = img_means(d / "per_image.csv", model)
            for m, v in mk.items():
                var.append((cfg, k, m, v, f"audit/seed_eval/b_s{k}"))
            var.append((cfg, k, "recall_person", rec[cfg]["person"][0], f"audit/seed_eval/b_s{k}"))
            var.append((cfg, k, "recall_vehicle", rec[cfg]["vehicle"][0], f"audit/seed_eval/b_s{k}"))
        crit[k] = criteria(d, k)
    t = OUT / "tg10_clean98"
    tg10_done = []
    if (t / "recall.json").exists():
        rec = json.loads((t / "recall.json").read_text(encoding="utf-8"))
        for k in TG10:
            mk, rows = img_means(t / "per_image.csv", f"TG_s{k}")
            if not rows:
                continue
            tg10_done.append(k)
            for m, v in mk.items():
                var.append(("TG", k, m, v, "audit/seed_eval/tg10_clean98"))
            var.append(("TG", k, "recall_person", rec[f"TG_s{k}"]["person"][0], "audit/seed_eval/tg10_clean98"))
            var.append(("TG", k, "recall_vehicle", rec[f"TG_s{k}"]["vehicle"][0], "audit/seed_eval/tg10_clean98"))
    with open(CK / "seed_variance.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["config", "seed", "metric", "value", "set", "source"])
        w.writerows([[c, k, m, v, "clean98", s] for c, k, m, v, s in var])

    def ms(v):
        v = [x for x in v if x == x]
        return (f"{np.mean(v):.4f} ± {np.std(v, ddof=1):.4f} (n={len(v)})" if len(v) > 1 else (f"{v[0]:.4f} (n=1)" if v else "-"))
    paired = [42] + done_b
    L = ["# seed_summary (CP0-finish phase E; D21 / TEST_LOG #29; D20 config unchanged)", "",
         "Set: **clean98** (night152-clean, 98 images; the only set with TherA-B seeds ≥ 43). 256 px, diag_eval_v2 tol 2 (CPU), object "
         "recall = eval_adapter (= p6_objects_v2 on MSRS). mean ± std with ddof = 1 over seeds. **Describes variability only; no new conclusion.**", "",
         f"- Seed 42: {src42}.", f"- TherA-B / R2-B seeds: {paired} (n = {len(paired)}). R2-B = 0.5·TG_k + 0.5·tone-match(B_k), images not kept.",
         f"- TG seeds: paired {paired}" + (f" + E-TG10 {tg10_done} → TG10 n = {len(paired) + len(tg10_done)}" if tg10_done else " (E-TG10 not run)"), "",
         "## Paired seeds (TG, B, R2-B with the same seed k)", "", "| config | " + " | ".join(MET) + " |", "|---|" + "---|" * len(MET)]
    for cfg in ("TG", "B", "R2-B"):
        L.append(f"| {cfg} | " + " | ".join(ms([v for c, k, m, v, _ in var if c == cfg and k in paired and m == mm]) for mm in MET) + " |")
    if tg10_done:
        L.append(f"| TG (all seeds, n={len(paired) + len(tg10_done)}) | " + " | ".join(ms([v for c, k, m, v, _ in var if c == 'TG' and m == mm]) for mm in MET) + " |")
    L += ["", "## Per seed (clean98)", "", "| config | seed | " + " | ".join(MET) + " |", "|---|---|" + "---|" * len(MET)]
    for cfg in ("TG", "B", "R2-B"):
        for k in sorted({k for c, k, *_ in var if c == cfg}):
            L.append(f"| {cfg} | {k} | " + " | ".join(next((f"{v:.4f}" for c, kk, m, v, _ in var if c == cfg and kk == k and m == mm), "-") for mm in MET) + " |")
    L += ["", "## Δ(R2-B − TG), paired by seed", "", "| metric | per-seed values (seeds " + ", ".join(map(str, paired)) + ") | mean ± std |", "|---|---|---|"]
    for mm in MET:
        dv = []
        for k in paired:
            a = [v for c, kk, m, v, _ in var if c == "R2-B" and kk == k and m == mm]; b = [v for c, kk, m, v, _ in var if c == "TG" and kk == k and m == mm]
            if a and b:
                dv.append(a[0] - b[0])
        L.append(f"| {mm} | {', '.join(f'{x:+.4f}' for x in dv)} | {ms(dv)} |")
    L += ["", "## D20's 4 criteria per seed (R2-B vs TG, clean98; pass/fail per seed, NOT pooled)", "",
          "(1) Δ recall person ≥ +0.05 and CI > 0 (cluster bootstrap over images, 2000, seed 0); (2) CI low of Δ pearson ≥ −0.01 "
          "(per-image bootstrap, struct_eval.boot_ci, seed 0); (3) Δ DISTS ≤ +0.01 (point); (4) Δ false_hot_per_img ≤ +1.5 (point). "
          "D20 registered the criteria on night152; seeds ≥ 43 of TherA-B exist only on clean98, so all seeds are judged on clean98 here "
          "(seed 42 also passes on night152, D20).", "",
          "| seed | (1) Δ rec người | (2) Δ pearson [CI] | (3) Δ DISTS | (4) Δ false_hot | cả 4 |", "|---|---|---|---|---|---|"]
    for k in paired:
        c = crit[k]
        cell = lambda x: ("đạt " if x[0] else "**trượt** ") + x[1]
        L.append(f"| {k} | " + " | ".join(cell(c[x]) for x in ("c1", "c2", "c3", "c4")) + f" | {'đạt' if all(c[x][0] for x in ('c1', 'c2', 'c3', 'c4')) else '**trượt**'} |")
    (CK / "seed_summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8"); print("\n".join(L))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "b":
        k = int(sys.argv[2])
        if k == 42:
            raise SystemExit("seed 42 is not recomputed (frozen D20 values are used)")
        run_b(k)
    elif cmd == "tg10":
        run_tg10()
    else:
        summary()
