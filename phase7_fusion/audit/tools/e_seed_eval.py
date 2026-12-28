#!/usr/bin/env python
"""CP0+ phase E (D21, TEST_LOG #29): per-seed evaluation of TG_k, B_k and R2-B_k (D20 config unchanged).
  tg            : diag_eval_v2 (256, tol 2, CPU, --no-kid --no-baselines) of TG seeds 43..51 on night152 -> audit/seed_eval/tg_night152
  b K           : R2-B_K = 0.5*TG_K + 0.5*tone_match(B_K) (fusion_region.tone_match / to_u8, unchanged), written to a TEMP dir
                  outside the project (deleted afterwards, R2-B images are not kept), diag_eval_v2 on clean98 for B_K and R2-B_K;
                  object recall (person, car) for TG_K, B_K, R2-B_K with eval_adapter (identical to p6_objects_v2 on MSRS, see
                  adapter_tests T4-ref) -> audit/seed_eval/b_sK
  summary       : checkpoints/seed_variance.csv (config, seed, set, metric, value) and checkpoints/seed_summary.md
No parameter is chosen; every completed seed is reported."""
import csv, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

KIT = Path(r"W:\RGB2Thermal\P4\thera_pid_kit"); sys.path.insert(0, str(KIT)); sys.path.insert(0, str(Path(__file__).resolve().parent))
A = Path(r"W:\RGB2Thermal\audit"); OUT = A / "seed_eval"; CK = Path(r"W:\RGB2Thermal\checkpoints")
MS = Path(r"W:\RGB2Thermal\P4\C1\msrs"); MSR = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS\test")
TMP = Path(r"C:\Users\USER\AppData\Local\Temp\claude\s\963638849096\scratchpad")
CLEAN = sorted(json.loads(Path(r"W:\RGB2Thermal\P4\P6\night152_clean\night152_clean.json").read_text(encoding="utf-8"))["keep"])
MAN = json.loads((MS / "manifest_night152.json").read_text(encoding="utf-8"))


def tg_dir(k):
    return Path(r"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_s42") if k == 42 else Path(rf"W:\RGB2Thermal\P4\runs\thermalgen_L2e20_msrsN_night152_s{k}")


def b_dir(k):
    return Path(r"W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42") if k == 42 else Path(rf"W:\RGB2Thermal\P4\P5\runs\thera_vlm4b_night_darkinit_clean98_s{k}")


def diag(preds, out, names_dir=None):
    cmd = [sys.executable, str(KIT / "diag_eval_v2.py"), "--gt", str(MS / "ir_all"), "--rgb", str(MS / "rgb_all"),
           "--manifest", str(MS / "manifest_night152.json"), "--no-kid", "--no-baselines", "--device", "cpu", "--size", "256", "--tol", "2",
           "--out", str(out)]
    if names_dir:
        cmd += ["--names-dir", str(names_dir)]
    for n, d in preds.items():
        cmd += ["--pred", f"{n}={d}"]
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    r = subprocess.run(cmd, cwd=str(KIT), env=env, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stdout[-1500:] + r.stderr[-1500:])


def clean_names_dir():
    d = A / "seed_eval" / "clean98_names"; d.mkdir(parents=True, exist_ok=True)
    for s in CLEAN:
        if not (d / f"{s}.png").exists():
            (d / f"{s}.png").write_bytes(b"")
    return d


def run_tg():
    preds = {f"TG_s{k}": tg_dir(k) for k in range(43, 52) if len(list(tg_dir(k).glob("*.png"))) >= 152}
    diag(preds, OUT / "tg_night152")


def run_b(k):
    import fusion_region as fr
    import eval_adapter as EA
    from struct_eval import load_gray
    TMP.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=f"r2b_s{k}_", dir=str(TMP)))
    try:
        for s in CLEAN:
            tg = load_gray(tg_dir(k) / f"{s}.png", 256).astype(np.float64)
            sb = load_gray(b_dir(k) / f"{s}.png", 256).astype(np.float64)
            Image.fromarray(fr.to_u8(0.5 * tg + 0.5 * fr.tone_match(sb, tg))).save(tmp / f"{s}.png")
        if k == 42:  # self-check: must equal the frozen D20 R2-B images
            ref = Path(r"W:\RGB2Thermal\P4\P5\fusion_region\img\R2-B")
            md = max(int(np.abs(np.asarray(Image.open(tmp / f"{s}.png"), int) - np.asarray(Image.open(ref / f"{s}.png"), int)).max()) for s in CLEAN)
            print(f"[e] s42 R2-B vs frozen D20 R2-B (clean98): max|d| = {md}", flush=True)
            if md:
                raise SystemExit("R2-B s42 differs from frozen D20 -> stop")
        diag({f"TG_s{k}": tg_dir(k), f"B_s{k}": b_dir(k), f"R2B_s{k}": tmp}, OUT / f"b_s{k}", clean_names_dir())
        rows = []
        for s in CLEAN:
            it = next(i for i in MAN["items"] if Path(i["name"]).stem == s)
            g = EA.load_eval(MS / "ir_all" / f"{s}.png")
            objs = EA.mask_objects(Image.open(MSR / "Segmentation_labels" / f"{s}.png"), EA.CLASSES["MSRS"], box=tuple(it["crop_box"]))
            preds = {"TG": EA.load_eval(tg_dir(k) / f"{s}.png"), "B": EA.load_eval(b_dir(k) / f"{s}.png"), "R2-B": EA.load_eval(tmp / f"{s}.png")}
            rows += EA.object_rows(g, preds, objs, s)
        rec = {m: {c: EA.recall(rows, c, m) for c in ("person", "vehicle")} for m in ("TG", "B", "R2-B")}
        (OUT / f"b_s{k}" / "recall.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
        with open(OUT / f"b_s{k}" / "per_object.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)   # own temporary files only; R2-B images are not kept


MET = ["pearson", "false_hot_per_img", "dists", "hot_frac"]


def means(per_csv, model, stems):
    rows = [r for r in csv.DictReader(open(per_csv, encoding="utf-8")) if r["model"] == model and r["name"] in stems]
    out = {}
    for m in MET:
        v = [float(r[m]) for r in rows if r[m] not in ("", "nan")]
        v = [x for x in v if x == x]
        out[m] = float(np.mean(v)) if v else float("nan")
    return out, len(rows)


def summary():
    var = []
    cs = set(CLEAN); n152 = {Path(i["name"]).stem for i in MAN["items"]}
    # TG on night152 and clean98, all seeds (s42 from the A3a re-eval = frozen values)
    tgp = OUT / "tg_night152" / "per_image.csv"
    for setname, stems in (("night152", n152), ("clean98", cs)):
        m42, _ = means(A / "repro_eval" / "per_image.csv", "ThermalGen", stems)
        for m, v in m42.items():
            var.append(["TG", 42, setname, m, v])
        if tgp.exists():
            for k in range(43, 52):
                mk, n = means(tgp, f"TG_s{k}", stems)
                if n:
                    for m, v in mk.items():
                        var.append(["TG", k, setname, m, v])
    done_b = []
    for k in range(42, 61):
        d = OUT / f"b_s{k}"
        if not (d / "recall.json").exists():
            continue
        done_b.append(k)
        rec = json.loads((d / "recall.json").read_text(encoding="utf-8"))
        for cfg, model in (("TG", f"TG_s{k}"), ("B", f"B_s{k}"), ("R2-B", f"R2B_s{k}")):
            mk, _ = means(d / "per_image.csv", model, cs)
            for m, v in mk.items():
                var.append([cfg + "_pairedB", k, "clean98", m, v])
            var.append([cfg + "_pairedB", k, "clean98", "recall_person", rec[cfg]["person"][0]])
            var.append([cfg + "_pairedB", k, "clean98", "recall_vehicle", rec[cfg]["vehicle"][0]])
    with open(CK / "seed_variance.csv", "w", newline="", encoding="utf-8") as f:   # columns as in the prompt; set folded into config
        w = csv.writer(f); w.writerow(["config", "seed", "metric", "value"])
        w.writerows([[f"{c}@{st}", k, m, v] for c, k, st, m, v in var])
    L = ["# seed_summary (CP0+ phase E, D21 / TEST_LOG #29)", "",
         "mean ± std (ddof = 1) over seeds. Describes variability only; no new conclusion. `*_pairedB` rows = the seeds for which a "
         "TherA-B run exists (TG_k, B_k, R2-B_k with the same k, clean98). R2-B = D20 config unchanged (0.5·TG + 0.5·tone-match(B)).",
         f"TherA-B seeds evaluated: {done_b}", ""]
    def ms(v):
        v = [x for x in v if x == x]
        return (f"{np.mean(v):.4f} ± {np.std(v, ddof=1):.4f} (n={len(v)})" if len(v) > 1 else (f"{v[0]:.4f} (n=1)" if v else "-"))
    cfgs = sorted({r[0] for r in var}); mets = MET + ["recall_person", "recall_vehicle"]
    for setname in ("night152", "clean98"):
        L += [f"## {setname}", "", "| config | " + " | ".join(mets) + " |", "|---|" + "---|" * len(mets)]
        for c in cfgs:
            if not any(r[0] == c and r[2] == setname for r in var):
                continue
            L.append(f"| {c} | " + " | ".join(ms([r[4] for r in var if r[0] == c and r[2] == setname and r[3] == m]) for m in mets) + " |")
        L.append("")
    if len(done_b) >= 1:
        L += ["## Δ(R2-B − TG) per seed (clean98, paired by seed)", "", "| metric | per-seed values | mean ± std |", "|---|---|---|"]
        for m in mets:
            dv = []
            for k in done_b:
                a = [r[4] for r in var if r[0] == "R2-B_pairedB" and r[1] == k and r[3] == m]
                b = [r[4] for r in var if r[0] == "TG_pairedB" and r[1] == k and r[3] == m]
                if a and b:
                    dv.append(a[0] - b[0])
            L.append(f"| {m} | {', '.join(f'{x:+.4f}' for x in dv)} | {ms(dv)} |")
    (CK / "seed_summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "tg":
        run_tg()
    elif cmd == "b":
        run_b(int(sys.argv[2]))
    else:
        summary()
