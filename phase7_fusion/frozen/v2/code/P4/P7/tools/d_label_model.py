"""CP1 D-a steps 4-6 + D-b (new file).
D-a4: logistic regression in numpy (features standardised on the TRAIN sample; loss = mean cross-entropy + 1e-2 * ||w||^2
      (bias not penalised); Newton/IRLS to convergence), target N vs (D or T). Night := p >= 0.8.
D-a5: acceptance on the holdout sample: precision(N) >= 0.97 and recall(N) >= 0.85. Fail -> fallback = visual N labels +
      scene-cluster propagation (a cluster is night iff it has >= 1 visual N and no visual D or T).
D-b : scene clusters over ALL images of the set: sort by integer file number; new cluster unless the number is consecutive
      AND NCC(64 px thermal thumbnails) >= 0.90  (CP0 D4 rule; CP0 used RGB thumbnails of the night subset, CP1 uses
      thermal thumbnails of every image as the CP1 prompt says -> CHANGELOG).
Outputs: data/<set>_v2/scene_clusters_<set>_v2.csv, night_v2.csv (id, p_night, night, cluster, ...), night_model.json"""
import csv, json, sys
from pathlib import Path
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, state_update

FEATS = ["Y_med", "Y_p10", "Y_p90", "frac_Y200", "sky", "sat_mean", "thermal_mean", "thermal_std"]
L2, THR = 1e-2, 0.8
D22 = {"FMB": 38, "M3FD": 255}


def fit_logreg(X, y, lam=L2, iters=100):
    n, d = X.shape
    Xb = np.hstack([X, np.ones((n, 1))]); w = np.zeros(d + 1)
    R = np.diag([2 * lam] * d + [0.0])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-Xb @ w))
        g = Xb.T @ (p - y) / n + R @ w
        H = (Xb.T * (p * (1 - p))) @ Xb / n + R + 1e-10 * np.eye(d + 1)
        step = np.linalg.solve(H, g); w -= step
        if np.abs(step).max() < 1e-10:
            break
    return w


def predict(w, X):
    return 1 / (1 + np.exp(-(np.hstack([X, np.ones((len(X), 1))]) @ w)))


def clusters(ds, rows):
    z = np.load(ROOT / "P4" / "P7" / "data_work" / f"features_{ds}.npz")
    ids = list(z["ids"]); th = z["th64"].astype(np.float64)
    pos = {k: i for i, k in enumerate(ids)}
    order = sorted(range(len(rows)), key=lambda i: int(rows[i]["stem"]))
    nums = [int(rows[i]["stem"]) for i in order]
    if len(set(nums)) != len(nums):
        raise SystemExit(f"{ds}: file numbers not unique across splits")
    cid, out, prev = 0, {}, None
    for i in order:
        r = rows[i]; t = th[pos[r["id"]]]
        ncc = float(t @ th[pos[rows[prev]["id"]]]) if prev is not None else None
        if prev is None or not (int(r["stem"]) == int(rows[prev]["stem"]) + 1 and ncc >= 0.90):
            cid += 1
        out[r["id"]] = (cid, ncc)
        prev = i
    return out


def main(ds):
    D = ROOT / "data" / f"{ds}_v2"
    rows = list(csv.DictReader(open(D / "features.csv", encoding="utf-8")))
    byid = {r["id"]: r for r in rows}
    lab = list(csv.DictReader(open(D / f"night_labels_{ds}.csv", encoding="utf-8")))
    cl = clusters(ds, rows)
    with open(D / f"scene_clusters_{ds}_v2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "split", "stem", "cluster", "ncc_prev"])
        for r in sorted(rows, key=lambda r: int(r["stem"])):
            c, n = cl[r["id"]]; w.writerow([r["id"], r["split"], r["stem"], c, "" if n is None else f"{n:.4f}"])
    X = lambda L: np.array([[float(byid[l["id"]][k]) for k in FEATS] for l in L])
    tr = [l for l in lab if l["split"] == "train"]; ho = [l for l in lab if l["split"] == "holdout"]
    Xtr = X(tr); mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-9
    ytr = np.array([l["label"] == "N" for l in tr], float)
    wgt = fit_logreg((Xtr - mu) / sd, ytr)
    pho = predict(wgt, (X(ho) - mu) / sd)
    pred = pho >= THR; true = np.array([l["label"] == "N" for l in ho])
    tp, fp, fn = int((pred & true).sum()), int((pred & ~true).sum()), int((~pred & true).sum())
    prec = tp / (tp + fp) if tp + fp else float("nan"); rec = tp / (tp + fn) if tp + fn else float("nan")
    conf = {f"{t}->{'N' if p else 'notN'}": int(sum(1 for l, q in zip(ho, pred) if l["label"] == t and q == p)) for t in "NDT" for p in (True, False)}
    passed = bool(prec >= 0.97 and rec >= 0.85)
    pall = predict(wgt, (np.array([[float(r[k]) for k in FEATS] for r in rows]) - mu) / sd)
    if passed:
        night = {r["id"]: bool(p >= THR) for r, p in zip(rows, pall)}; method = "chính (logistic p >= 0.8)"
    else:
        vis = {}
        for l in lab:
            vis.setdefault(cl[l["id"]][0], []).append(l["label"])
        good = {c for c, v in vis.items() if "N" in v and not ({"D", "T"} & set(v))}
        night = {r["id"]: cl[r["id"]][0] in good for r in rows}; method = "dự phòng (nhãn mắt N + lan truyền theo cụm)"
    with open(D / "night_v2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["id", "split", "stem", "Y_med", "p_night", "night", "cluster", "night_D22"])
        for r, p in zip(rows, pall):
            w.writerow([r["id"], r["split"], r["stem"], r["Y_med"], f"{p:.4f}", night[r["id"]], cl[r["id"]][0], float(r["Y_med"]) < 46])
    nn = sum(night.values()); ncl = len({cl[i][0] for i, v in night.items() if v})
    res = {"set": ds, "features": FEATS, "l2": L2, "threshold": THR, "n_train": len(tr), "n_holdout": len(ho),
           "train_label_counts": {k: sum(l["label"] == k for l in tr) for k in "NDT"},
           "holdout_label_counts": {k: sum(l["label"] == k for l in ho) for k in "NDT"},
           "holdout_precision_N": prec, "holdout_recall_N": rec, "tp": tp, "fp": fp, "fn": fn, "confusion_holdout": conf,
           "accepted": passed, "method": method, "n_night": nn, "n_night_clusters": ncl, "n_images": len(rows),
           "n_clusters_all": len({c for c, _ in cl.values()}), "D22_n_night": D22[ds],
           "n_night_D22_rule_recomputed_on_crop": int(sum(float(r["Y_med"]) < 46 for r in rows)),
           "weights_standardised": wgt.tolist(), "feat_mean": mu.tolist(), "feat_std": sd.tolist(),
           "visual_N_total": sum(l["label"] == "N" for l in lab)}
    (D / "night_model.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("weights_standardised", "feat_mean", "feat_std")}, indent=1, ensure_ascii=False))
    state_update(phase="D", step=f"D-a4/D-b {ds}", done=f"D-a-model-{ds}", outputs={f"night_{ds}": f"data/{ds}_v2/night_v2.csv"})


if __name__ == "__main__":
    for ds in sys.argv[1:]:
        main(ds)
