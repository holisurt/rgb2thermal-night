"""CP6 evaluator (new file; cp5_eval / cp1_eval / cp2_eval / fusion_rules imported, NOT modified). CPU only, no image is written.
  AVG       = to_u8(0.5*T + 0.5*B)                       plain pixel average of the raw outputs (no tone alignment)
  TAB_a<a>  = to_u8(mu(a) + sd(a)*((1-a)*Z_T + a*Z_B))   mu(a) = (1-a)mu_T + a mu_B, sd(a) = (1-a)sd_T + a sd_B
              a = 0 is TG, a = 0.5 is R2-sym, a = 1 is B: these three already exist and are not recomputed.
  python cp6_eval.py verify
  python cp6_eval.py avg   --part i/n --until 2026-12-23T18:00:00      seeds 42..51 (outer loop), 6 tags (inner loop)
  python cp6_eval.py sweep --part i/n --until 2026-12-23T18:00:00      seeds 42, 43 only
Output: P4/P10/eval/<tag>/<avg|sweep>_s<seed>_p<i>/{per_image,per_object}.csv ; resumable (cp1_eval.Writer)."""
import argparse, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
import cp5_eval as C5                       # domain patches: fmb style 7, m3fdN, kaistN, llvipN
from struct_eval import load_gray
E, F, C2, ROOT = C5.E, C5.F, C5.C3.C2, C5.ROOT
OUT = ROOT / "P4" / "P10" / "eval"
TAGS = ["msrs", "fmb7", "fmb", "m3fdN", "kaistN", "llvipN"]
ALPHAS = [0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9]


def f_avg(t, b):
    return 0.5 * np.asarray(t, np.float64) + 0.5 * np.asarray(b, np.float64)


def f_tab(t, b, a):
    t = np.asarray(t, np.float64); b = np.asarray(b, np.float64)
    zt, zb = (t - t.mean()) / t.std(), (b - b.mean()) / b.std()
    return (1 - a) * t.mean() + a * b.mean() + ((1 - a) * t.std() + a * b.std()) * ((1 - a) * zt + a * zb)


def dirs(tag, seed):
    dom = "fmb" if tag == "fmb7" else tag
    return dom, C2.tg_dir(dom, seed, tag == "fmb7"), E.b_dir(dom, seed)


def pair(td, bd, s):
    return load_gray(td / f"{s}.png", 256), load_gray(bd / f"{s}.png", 256)


def run(cmd, part, until):
    i, n = (int(x) for x in part.split("/"))
    seeds = range(42, 52) if cmd == "avg" else (42, 43)
    t0, done = time.time(), 0
    for seed in seeds:
        for tag in TAGS:
            dom, td, bd = dirs(tag, seed)
            D = E.Domain(dom)
            if not all((td / f"{s}.png").exists() and (bd / f"{s}.png").exists() for s in D.names):
                if i == 0:
                    print("SKIP incomplete source:", tag, seed, flush=True)
                continue
            W = E.Writer(OUT / tag / f"{cmd}_s{seed}_p{i}")
            for s in D.names[i::n]:
                if until and time.strftime("%Y-%m-%dT%H:%M:%S") >= until:
                    print("STOP at deadline:", cmd, tag, seed, s, flush=True)
                    return
                t, b = pair(td, bd, s)
                imgs = {"AVG": F.to_u8(f_avg(t, b))} if cmd == "avg" else {f"TAB_a{a}": F.to_u8(f_tab(t, b, a)) for a in ALPHAS}
                todo = {k: v for k, v in imgs.items() if (k, s) not in W.done}
                if todo:
                    E.eval_set(D, W, seed, s, todo, set(todo))
                    done += len(todo)
            print(time.strftime("%H:%M:%S"), cmd, tag, seed, part, "rows", done, f"{(time.time() - t0) / max(done, 1):.2f} s/row", flush=True)
    print("DONE", cmd, part, flush=True)


def verify():
    import cp5_stats as S5
    ok = True
    for tag in TAGS:
        dom, td, bd = dirs(tag, 42)
        D = E.Domain(dom); stored = S5.data(tag).I["R2-sym"]["42"]
        m0 = m5 = m1 = 0; dr = dd = df = 0.0
        for s in D.names[:10]:
            t, b = pair(td, bd, s)
            ref = F.to_u8(C2.r2_sym(t, b)); mid = F.to_u8(f_tab(t, b, 0.5))
            d = lambda x, y: int(np.abs(x.astype(int) - y.astype(int)).max())
            m0 = max(m0, d(F.to_u8(f_tab(t, b, 0.0)), t)); m1 = max(m1, d(F.to_u8(f_tab(t, b, 1.0)), b)); m5 = max(m5, d(mid, ref))
            r = E.metrics(ref, D.item(s), True); o = stored[s]
            dr = max(dr, abs(r["pearson"] - float(o["pearson"]))); dd = max(dd, abs(float(r["dists"]) - float(o["dists"])))
            df = max(df, abs(r["false_hot_per_img"] - float(o["false_hot_per_img"])))
        good = m0 == 0 and m1 == 0 and m5 <= 1 and dr < 1e-6 and dd < 1e-4 and df == 0
        ok &= good
        print("PASS" if good else "FAIL", tag, f"| max gray diff a=0:{m0} a=0.5:{m5} a=1:{m1} | vs stored R2-sym: r {dr:.1e} DISTS {dd:.1e} FHR {df}", flush=True)
    print("VERIFY", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["verify", "avg", "sweep"]); ap.add_argument("--part", default="0/1"); ap.add_argument("--until", default="")
    a = ap.parse_args()
    verify() if a.cmd == "verify" else run(a.cmd, a.part, a.until)
