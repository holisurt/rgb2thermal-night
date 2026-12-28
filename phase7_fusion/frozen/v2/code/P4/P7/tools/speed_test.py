"""CP1 phase 0: (a) diag_eval_v2 time on 20 clean98 images with 1/2/4 CPU threads; (b) TherA-B baseline speed (no CPU job)
and TherA speed while each CPU eval setting runs -> choose the largest thread count with TherA slowdown <= 5 %.
TherA output goes to a NEW dir P4/P7/speed/... (never an existing run dir). Chrome etc. are left as they are (recorded only).
Outputs: audit/cp1/eval_speed.csv, audit/cp1/speed_result.json"""
import csv, json, os, subprocess, sys, time
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp1_common import ROOT, now, state_update

PY = str(ROOT / "P4" / "TherA" / ".venv" / "Scripts" / "python.exe")
KIT = ROOT / "P4" / "thera_pid_kit"
MS = ROOT / "P4" / "C1" / "msrs"
OUTD = ROOT / "audit" / "cp1"
CLEAN = sorted(json.loads((ROOT / "P4" / "P6" / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
SPEED = ROOT / "P4" / "P7" / "speed" / "thera_b_clean98_seed42_speedtest"
names20 = OUTD / "speed_names20"
names20.mkdir(parents=True, exist_ok=True)
for s in CLEAN[:20]:
    (names20 / f"{s}.png").write_bytes(b"")
thera_names = OUTD / "speed_thera_names.txt"
thera_names.write_text("\n".join(f"{s}.png" for s in CLEAN[-18:]) + "\n", encoding="utf-8")


def thera_rows():
    f = SPEED / "_timing.csv"
    if not f.exists():
        return []
    out = []
    for line in f.read_text(encoding="utf-8").splitlines():
        n, sec, _ = line.split(",")
        p = SPEED / n
        end = p.stat().st_mtime if p.exists() else time.time()
        out.append((n, float(sec), end - float(sec), end))
    return out


def wait_images(k, timeout=900):
    t0 = time.time()
    while len(thera_rows()) < k:
        if time.time() - t0 > timeout or th.poll() is not None:
            raise SystemExit(f"TherA did not reach {k} images (rc={th.poll()})")
        time.sleep(2)


def diag(threads, tag):
    env = dict(os.environ, CUDA_VISIBLE_DEVICES="", OMP_NUM_THREADS=str(threads), MKL_NUM_THREADS=str(threads),
               OPENBLAS_NUM_THREADS=str(threads))
    out = OUTD / "speed_eval" / tag
    cmd = [PY, str(KIT / "diag_eval_v2.py"), "--gt", str(MS / "ir_all"), "--rgb", str(MS / "rgb_all"), "--manifest",
           str(MS / "manifest_night152.json"), "--no-kid", "--no-baselines", "--device", "cpu", "--size", "256", "--tol", "2",
           "--out", str(out), "--names-dir", str(names20), "--pred", f"TG=W:\\RGB2Thermal\\P4\\runs\\thermalgen_L2e20_msrsN_s42"]
    t0 = time.time()
    r = subprocess.run(cmd, cwd=str(KIT), env=env, capture_output=True, text=True, creationflags=subprocess.IDLE_PRIORITY_CLASS)
    t1 = time.time()
    if r.returncode:
        raise SystemExit(r.stderr[-2000:])
    return t0, t1


cmd = [PY, str(KIT / "thera_infer_lora.py"), "--rgb-dir", str(MS / "rgb_night152"), "--output-dir", str(SPEED), "--cache-dir",
       str(ROOT / "P4" / "P5" / "vlm_cache" / "night_night152"), "--init-mean",
       str(ROOT / "P4" / "P5" / "core_sanity" / "overfit" / "train_night_latent_mean.pt"), "--num-steps", "100", "--cfg-text", "3.5",
       "--cfg-image", "1.5", "--seed", "42", "--names", str(thera_names)]
print(now(), "start TherA speed run", flush=True)
th = subprocess.Popen(cmd, cwd=str(KIT), stdout=open(OUTD / "speed_thera_log.txt", "w", encoding="utf-8"), stderr=subprocess.STDOUT)
try:
    wait_images(4)          # image 1 may include warm-up; baseline = images 2..4 (no CPU job)
    windows = {"baseline": (thera_rows()[0][3], thera_rows()[3][3])}
    evals = []
    for n in (1, 2, 4):
        w0 = time.time(); runs = []
        while True:   # keep the CPU load on until >= 3 TherA images lie fully inside the window
            t0, t1 = diag(n, f"t{n}_r{len(runs)}")
            runs.append(t1 - t0)
            inside = [r for r in thera_rows() if r[2] >= w0 and r[3] <= time.time()]
            if len(inside) >= 3 or len(runs) >= 6:
                break
        windows[f"t{n}"] = (w0, time.time())
        evals.append((n, runs))
        print(now(), f"threads {n}: eval runs {[round(x, 1) for x in runs]} s", flush=True)
    th.wait(timeout=1200)
finally:
    if th.poll() is None:
        th.terminate()
rows = thera_rows()
base = [r[1] for r in rows[1:4]]
bmean = sum(base) / len(base)
res = {"thera_baseline_s_per_img": bmean, "thera_baseline_images": [r[0] for r in rows[1:4]], "settings": {}}
with open(OUTD / "eval_speed.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["threads", "eval_runs_s", "eval_s_per_img_20", "thera_imgs_in_window", "thera_s_per_img", "thera_baseline_s", "slowdown_pct"])
    for n, runs in evals:
        w0, w1 = windows[f"t{n}"]
        ins = [r[1] for r in rows if r[2] >= w0 and r[3] <= w1]
        ts = sum(ins) / len(ins) if ins else float("nan")
        sd = 100 * (ts / bmean - 1) if ins else float("nan")
        res["settings"][n] = {"eval_s": runs, "eval_s_per_img": min(runs) / 20, "thera_s": ts, "n_thera": len(ins), "slowdown_pct": sd}
        w.writerow([n, ";".join(f"{x:.1f}" for x in runs), f"{min(runs) / 20:.2f}", len(ins), f"{ts:.2f}", f"{bmean:.2f}", f"{sd:.1f}"])
ok = [n for n, v in res["settings"].items() if v["slowdown_pct"] == v["slowdown_pct"] and v["slowdown_pct"] <= 5]
res["chosen_threads"] = max(ok) if ok else 1
res["chosen_rule"] = "largest thread count with TherA slowdown <= 5 % (else 1 thread, IDLE priority)"
(OUTD / "speed_result.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
state_update(phase="0", step="0-speed", done="0-speed", outputs={"eval_speed": "audit/cp1/eval_speed.csv"})
