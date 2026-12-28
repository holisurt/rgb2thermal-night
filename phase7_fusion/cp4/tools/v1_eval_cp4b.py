"""CP4b V1 evaluation (D30, D30b, TEST_LOG #38, #38b). TG-only, EVAL-v1 (cp1_eval.metrics / eval_set, cp3_eval KAIST-N patch).
  align JOB      P1 outputs (full frame squeezed to 256x256) -> upscale 640x512 (bicubic) -> crop [64:576, 0:512] -> 256x256 bicubic
                 (as GT): v1/<job>_s42_raw -> v1/<job>_s42      JOB in train_T1, kaistN_P1 (also for branch-B seeds)
  eval JOB       -> P4/P8/v1_eval/<set>/<job>/{per_image.csv, per_object.csv}
                 JOB: T0d T0 T1 (train sets) | P1 S10 S7 (KAIST-N, seed 42)
  summary        -> P4/P8/v1_eval/v1_summary.csv, v1_verdict.json (rules #38 + #38b), CHANGELOG + RUN_STATUS"""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, changelog, status, now, state_update  # noqa: E402

V1 = P8 / "v1"; OUT = P8 / "v1_eval"; NB = 2000
JOBS = {"T0d": ("train_day", V1 / "train_T0d_s42", "TG14"), "T0": ("train_night", V1 / "train_T0_s42", "TG14"),
        "T1": ("train_night", V1 / "train_T1_s42", "TG14_P1"), "P1": ("kaistN", V1 / "kaistN_P1_s42", "TG14_P1"),
        "S10": ("kaistN", V1 / "kaistN_S10_s42", "TG10"), "S7": ("kaistN", V1 / "kaistN_S7_s42", "TG7")}


def align(job, seed=42):
    src, dst = V1 / f"{job}_s{seed}_raw", V1 / f"{job}_s{seed}"
    dst.mkdir(parents=True, exist_ok=True); n = 0
    for p in sorted(src.glob("*.png")):
        o = dst / p.name
        if o.exists():
            continue
        with Image.open(p) as im:
            x = im.convert("L")
        assert x.size == (256, 256), x.size
        x.resize((640, 512), Image.BICUBIC).crop((64, 0, 576, 512)).resize((256, 256), Image.BICUBIC).save(o); n += 1
    print("aligned", job, seed, n, "->", dst)


class TrainDomain:
    """train_day / train_night: GT 256 of the crop, no object labels (no recall)."""
    def __init__(self, name):
        import fusion_rules as F
        from struct_eval import load_gray
        from diag_eval_v2 import hot_blobs
        self.F, self.load_gray, self.hot_blobs = F, load_gray, hot_blobs
        self.dom = name; self.d = P8 / "data" / name
        self.names = [Path(l).stem for l in (self.d / "names.txt").read_text(encoding="utf-8").split()]

    def item(self, s):
        g = np.asarray(Image.open(self.d / "gt256" / f"{s}.png").convert("L")); rgbp = self.d / "rgb_tg" / f"{s}.png"
        rgb_c = Image.open(rgbp).convert("RGB"); rgb256 = np.asarray(rgb_c.resize((256, 256), Image.BICUBIC)); L = self.F.lamp_mask(rgb256)
        from scipy.ndimage import distance_transform_edt
        return {"g": g, "ge": g.astype(np.float64), "rgb256": rgb256, "rgb_gray": self.load_gray(rgbp, 256), "L": L,
                "blobs": self.hot_blobs(g.astype(np.float64)), "objs": [], "Ymean": float(np.asarray(rgb_c.convert("L"), np.float64).mean()),
                "dL": distance_transform_edt(~L) if L.any() else None}


def evaluate(job, seed=42, d=None, cfg=None, sub=None):
    import cp3_eval as C3  # noqa: F401  (KAIST-N Domain patch)
    import cp1_eval as E
    from struct_eval import load_gray
    st, d0, cfg0 = JOBS[job]
    d = d or d0; cfg = cfg or cfg0
    D = E.Domain("kaistN") if st == "kaistN" else TrainDomain(st)
    W = E.Writer(OUT / st / (sub or job)); n = 0
    for s in D.names:
        p = d / f"{s}.png"
        if not p.exists():
            continue
        E.eval_set(D, W, seed, s, {cfg: load_gray(p, 256)}, {cfg}, {cfg: p}); n += 1
    print(now(), "eval", job, cfg, "seed", seed, "images", n, flush=True)


def rows(st, job):
    f = OUT / st / job
    ri = list(csv.DictReader(open(f / "per_image.csv", encoding="utf-8"))) if (f / "per_image.csv").exists() else []
    ro = list(csv.DictReader(open(f / "per_object.csv", encoding="utf-8"))) if (f / "per_object.csv").exists() else []
    return ri, ro


def fnum(x):
    try:
        v = float(x); return v if v == v else None
    except (TypeError, ValueError):
        return None


def boot_mean(vals_by_unit, fn=np.mean):
    U = sorted(vals_by_unit); allv = [v for u in U for v in vals_by_unit[u]]
    est = float(fn(allv)); rng = np.random.default_rng(0); bs = []
    for _ in range(NB):
        j = rng.integers(0, len(U), len(U)); bs.append(fn([v for k in j for v in vals_by_unit[U[k]]]))
    lo, hi = np.percentile(bs, [2.5, 97.5]); return est, float(lo), float(hi)


def summary():
    import cp3_stats as S3  # noqa: F401
    import cp1_stats as S
    p0 = json.loads((V1 / "p0.json").read_text(encoding="utf-8"))["p0_mean_pearson_TG14_s42_kaistN"]
    D = S.Data("kaistN"); base_i = D.I["TG"]["42"]; base_o = D.O["TG"]["42"]; cl = D.cl
    out = []
    for job, (st, _, cfg) in JOBS.items():
        ri, ro = rows(st, job)
        if not ri:
            out.append({"job": job, "set": st, "config": cfg, "n_images": 0}); continue
        pe = {r["name"]: fnum(r["pearson"]) for r in ri}
        unit = (lambda n: cl[n]) if st == "kaistN" else (lambda n: n)
        byu = defaultdict(list)
        for n, v in pe.items():
            if v is not None:
                byu[unit(n)].append(v)
        m, mlo, mhi = boot_mean(byu); med, dlo, dhi = boot_mean(byu, np.median)
        r = {"job": job, "set": st, "config": cfg, "n_images": len(ri), "pearson_mean": m, "pearson_mean_lo": mlo, "pearson_mean_hi": mhi,
             "pearson_median": med, "pearson_median_lo": dlo, "pearson_median_hi": dhi,
             "dists": float(np.mean([fnum(x["dists"]) for x in ri if fnum(x["dists"]) is not None])),
             "psnr": float(np.mean([fnum(x["psnr"]) for x in ri if fnum(x["psnr"]) is not None]))}
        fh = [fnum(x["false_hot_per_img"]) for x in ri if int(x["n_blobs_gt"]) > 0 and fnum(x["false_hot_per_img"]) is not None]
        r["false_hot_per_img"] = float(np.mean(fh)) if fh else None
        if st == "kaistN":
            o = [x for x in ro if x["cls"] == "person" and x["gt_hot"] == "True"]
            r["recall_person"] = sum(x["pred_hot"] == "True" for x in o) / len(o) if o else None
            dv = defaultdict(list)
            for n, v in pe.items():
                b = fnum(base_i[n]["pearson"]) if n in base_i else None
                if v is not None and b is not None:
                    dv[cl[n]].append(v - b)
            r["d_pearson_vs_p0"], r["d_lo"], r["d_hi"] = boot_mean(dv)
            dr = defaultdict(list)
            for x in o:
                k = (x["stem"], x["obj"])
                if k in base_o:
                    dr[cl[x["stem"]]].append(float(x["pred_hot"] == "True") - float(base_o[k]["pred_hot"] == "True"))
            r["d_recall_person_vs_TG14"], r["dr_lo"], r["dr_hi"] = boot_mean(dr)
            r["passes_branch_rule"] = bool(r["d_pearson_vs_p0"] >= 0.15 and r["d_lo"] >= 0.10)
        out.append(r)
    keys = []
    for r in out:
        keys += [k for k in r if k not in keys]
    with open(OUT / "v1_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys, restval=""); w.writeheader(); w.writerows(out)
    J = {r["job"]: r for r in out}
    t0d = J["T0d"].get("pearson_median")
    indist = None if t0d is None else ("pipeline đúng trong phân phối" if t0d >= 0.60 else ("nghi pipeline" if t0d < 0.40 else "không rõ"))
    B = bool(J["P1"].get("passes_branch_rule")); Cs = [k for k in ("S10", "S7") if J[k].get("passes_branch_rule")]
    Cpick = max(Cs, key=lambda k: J[k]["pearson_mean"]) if Cs else None
    if B or Cpick:
        concl = "Nhánh " + " + ".join((["B (P1)"] if B else []) + ([f"C ({Cpick})"] if Cpick else []))
    elif t0d is not None and t0d >= 0.60:
        concl = "Nhánh A: TG14 yếu trên KAIST-N là giới hạn của style/tổng quát hóa, không phải lỗi pipeline; kết luận KAIST v2 giữ nguyên"
    else:
        concl = "KHÔNG KẾT LUẬN (T0d < 0,60 và không biến thể nào đạt): báo, không chạy nhánh"
    v = {"time": now(), "p0": p0, "T0d_median": t0d, "in_distribution_38b": indist, "branch_B": B, "branch_C_candidates": Cs, "branch_C_pick": Cpick,
         "conclusion": concl, "jobs": J}
    (OUT / "v1_verdict.json").write_text(json.dumps(v, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v[k] for k in v if k != "jobs"}, indent=1, ensure_ascii=False))
    for r in out:
        print({k: (round(x, 4) if isinstance(x, float) else x) for k, x in r.items()})
    changelog("P4/P8/v1_eval/v1_verdict.json", f"V1 kết luận theo #38 #38b: T0d median {t0d:.3f} ({indist}); P1 đạt nhánh B: {B}; S10/S7 đạt nhánh C: {Cs or 'không'} -> {concl}",
              "CP4b Pha 3 (ghi trước khi chạy nhánh)", "D30 D30b #38 #38b", OUT / "v1_verdict.json")
    status(f"CP4b V1 kết luận (trước khi chạy nhánh): T0d median pearson {t0d:.3f} → {indist}; {concl}.")
    state_update(phase="CP4b-3", verdict=concl)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "align":
        align(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 42)
    elif c == "eval":
        evaluate(sys.argv[2])
    else:
        summary()
