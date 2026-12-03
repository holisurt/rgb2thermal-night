#!/usr/bin/env python
"""P6 session pack: figures (plot_runs) + R1 numbers + SESSION_<S>_REPORT.md (static part written by hand in
P6/SESSION_<S>_REPORT_static.md + auto sections) + P4/handoff_P6_<S>.zip (<= 30 MB)."""
import argparse, csv, json, subprocess, sys, zipfile
from datetime import datetime
from pathlib import Path

P4 = Path(r"W:\RGB2Thermal\P4"); P6 = P4 / "P6"; P5 = P4 / "P5"; KIT = P4 / "thera_pid_kit"
LIMIT = 30 * 2**20

def rd(p): return list(csv.DictReader(open(p, encoding="utf-8"))) if Path(p).exists() else []

def md_table(rows, keys):
    if not rows: return "_(none)_"
    L = ["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)]
    for r in rows: L.append("| " + " | ".join(str(r.get(k, ""))[:12] for k in keys) + " |")
    return "\n".join(L)

def gpu_peaks(p):
    rows = rd(p) if p else []
    if not rows: return None
    used = [int(r["mem_used_MiB"]) for r in rows if r.get("mem_used_MiB", "").isdigit()]
    sh = [int(r["py_shared_MiB"]) for r in rows if (r.get("py_shared_MiB") or "").isdigit()]
    return {"samples": len(rows), "total_peak_MiB": max(used) if used else None, "py_shared_peak_MiB": max(sh) if sh else None,
            "n_shared_gt128": sum(1 for x in sh if x > 128)}

def r1(B):
    out = {"select": [], "val_loss_per_1000": [], "converged_at": None}
    for r in rd(B / "select.csv"):
        out["select"].append({"step": int(r["step"]), "weights": r["weights"], "pearson": float(r["pearson"]), "hot_frac": float(r["hot_frac"])})
    vl = {int(r["step"]): float(r["val_loss"]) for r in rd(B / "val_loss.csv")}
    for k in sorted(s for s in vl if s % 1000 == 0 and s > 0):
        if k - 1000 in vl:
            d = (vl[k - 1000] - vl[k]) / vl[k - 1000]
            out["val_loss_per_1000"].append({"step": k, "val_loss": vl[k], "rel_drop": d})
            if out["converged_at"] is None and d < 0.01: out["converged_at"] = k
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--session", default="P1"); ap.add_argument("--gpu-log", default=None)
    a = ap.parse_args(); S = a.session
    subprocess.run([sys.executable, str(KIT / "plot_runs.py")], check=False)
    subprocess.run([sys.executable, str(KIT / "p6_registry.py")], check=False)
    gp = gpu_peaks(a.gpu_log)
    st = P6 / f"SESSION_{S}_REPORT_static.md"
    L = [st.read_text(encoding="utf-8") if st.exists() else f"# SESSION {S} REPORT", "",
         f"---\n## AUTO: trạng thái lúc đóng gói ({datetime.now():%Y-%m-%d %H:%M})", ""]
    if (P6 / "status.json").exists():
        L += ["```json", (P6 / "status.json").read_text(encoding="utf-8-sig")[:3000], "```", ""]
    L += ["### Tiến độ từng stage", ""]
    for R in sorted((P6 / "runs").iterdir()) if (P6 / "runs").exists() else []:
        tl = rd(R / "train_log.csv"); sm = json.loads((R / "run_summary.json").read_text(encoding="utf-8")) if (R / "run_summary.json").exists() else {}
        L.append(f"- **{R.name}**: bước {tl[-1]['step'] if tl else 0}/{json.loads((R/'config.json').read_text(encoding='utf-8')).get('steps') if (R/'config.json').exists() else '?'}"
                 f", {'DONE' if (R / '.DONE').exists() else 'chưa xong'}; s/bước (đoạn cuối) {sm.get('s_per_step_mean_excl_first', float('nan')):.3f}; "
                 f"GPU tổng max khi train {sm.get('gpu_used_max_MiB')} MiB; torch reserved {sm.get('reserved_peak_MiB', 0):.0f} MiB; clip_frac {sm.get('clip_frac')}")
        L += ["", f"monitor.csv ({R.name}):", "", md_table(rd(R / "monitor.csv"), ["step", "pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int"]), "",
              f"select.csv ({R.name}):", "", md_table(rd(R / "select.csv"), ["step", "weights", "pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int", "kid"]), ""]
        vl = rd(R / "val_loss.csv")
        if vl: L += [f"val_loss.csv ({R.name}, các mốc 1000):", "", md_table([r for r in vl if int(r["step"]) % 1000 == 0], ["step", "val_loss", "val_eps_mse", "band0", "band2", "band5", "band9"]), ""]
    B = P6 / "runs" / "B0"
    if B.exists():
        x = r1(B); (P6 / f"R1_numbers_{S}.json").write_text(json.dumps(x, indent=1), encoding="utf-8")
        L += ["### Số liệu R1 của B0 (đã quyết ở D2: N = 4000, xem DECISIONS.md)", "", "B0, val30 (DDIM100, CFG 3.5/1.5, dark init):", "",
              md_table(x["select"], ["step", "weights", "pearson", "hot_frac"]), "",
              "Val loss (nhiễu cố định) mỗi 1000 bước, giảm tương đối; tiêu chí hội tụ = giảm < 1%/1000 bước:", "",
              md_table([{**r, "rel_drop": f"{100*r['rel_drop']:.2f}%"} for r in x["val_loss_per_1000"]], ["step", "val_loss", "rel_drop"]), "",
              f"Bước đầu tiên đạt tiêu chí: **{x['converged_at']}**", ""]
    # ---- S2: E7 aux (dark init) select rows, paired tables D4/D5, C1, C2
    for R in sorted((P6 / "runs").iterdir()) if (P6 / "runs").exists() else []:
        if (R / "select_aux.csv").exists():
            L += [f"select_aux.csv ({R.name}, ablation phụ, KHÔNG dùng cho luật chọn):", "",
                  md_table(rd(R / "select_aux.csv"), ["step", "weights", "pearson", "hot_frac", "hot_precision", "false_hot_per_img", "dists", "psnr", "ssim", "mean_int", "kid"]), ""]
    try:
        sys.path.insert(0, str(KIT)); import p6_paired
        L += ["### Bảng paired tự động (D4, D5)", ""] + [l.replace("## ", "#### ", 1) if l.startswith("## ") else l for l in p6_paired.main()] + [""]
    except Exception as e:
        L += [f"_p6_paired lỗi: {e}_", ""]
    c1 = P6 / "c1_hashes" / "summary.md"
    if c1.exists(): L += [c1.read_text(encoding="utf-8").replace("# ", "### ", 1), ""]
    for sub in ("objects_v2", "objects_v2_b0"):
        sm = P6 / "cpu" / sub / "summary.md"
        if sm.exists(): L += [f"### C2 ({sub})", "", sm.read_text(encoding="utf-8").replace("# ", "#### ", 1).replace("\n## ", "\n##### "), ""]
        elif sub == "objects_v2_b0": L += ["_C2 kèm B0 (objects_v2_b0): chưa có lúc đóng gói (chạy sau B0_N152)._", ""]
    if (P6 / "smoke" / "smoke_table.md").exists():
        L += ["### Smoke (6b/6c) — bảng tự động", "", (P6 / "smoke" / "smoke_table.md").read_text(encoding="utf-8"), ""]
    L += ["### VRAM (log 5 s của hàng đợi; trong pha train Get-Counter mỗi 60 s)", "", f"```\n{json.dumps(gp, indent=1)}\n```", ""]
    # ---- §8 CPU results (night152 re-eval, per-object, near-duplicates)
    L += ["### §8 CPU song song (TEST_LOG #14)", ""]
    for sz in (256, 480):
        sj = P6 / "cpu" / f"night152_{sz}" / "summary.json"
        if sj.exists():
            s = json.loads(sj.read_text(encoding="utf-8"))
            rows = []
            for name, d in s["models"].items():
                g = lambda k: (f"{d[k][0]:.4f}" if isinstance(d.get(k), list) else "-")
                rows.append({"model": name, "PSNR": g("psnr"), "SSIM": g("ssim"), "LPIPS": g("lpips"), "DISTS": g("dists"),
                             "KID": f"{d['kid'][0]:.4f}" if d.get("kid") else "-", "pearson": g("pearson"), "hot_frac": g("hot_frac")})
            L += [f"night152 @ {sz} px (n = {s['set']['n']}):", "", md_table(rows, ["model", "PSNR", "SSIM", "LPIPS", "DISTS", "KID", "pearson", "hot_frac"]), ""]
        else:
            L += [f"night152 @ {sz} px: chưa xong lúc đóng gói (job CPU 1 luồng / IDLE vẫn chạy hoặc chưa tới).", ""]
    for sub in ("objects", "neardup"):
        sm = P6 / "cpu" / sub / "summary.md"
        if sm.exists(): L += [sm.read_text(encoding="utf-8").replace("# ", "#### ", 1), ""]
    w = P6 / "logs" / "warnings.txt"
    L += ["### Cảnh báo / sự cố (warnings.txt)", "", "```", w.read_text(encoding="utf-8-sig")[-4000:] if w.exists() else "(none)", "```", ""]
    ph = P6 / "logs" / "p6_phases.txt"
    if ph.exists(): L += ["### p6_phases.txt (60 dòng cuối)", "", "```", "\n".join(ph.read_text(encoding="utf-8-sig").splitlines()[-60:]), "```", ""]
    figs = sorted((P6 / "figures").glob("*.png")) if (P6 / "figures").exists() else []
    L += ["### Hình", ""] + [f"- `figures/{p.name}` (+ .pdf)" for p in figs]
    rep = P6 / f"SESSION_{S}_REPORT.md"; rep.write_text("\n".join(L), encoding="utf-8")
    # ---- zip
    files = [rep, P6 / "RUNS.csv", P6 / "B0_DEFINITION.md", P6 / "TEST_LOG.md", P6 / "status.json", P6 / f"R1_numbers_{S}.json",
             P6 / "DECISIONS.md", P6 / "SESSION_P1_REPORT.md"]
    files += list((P6 / "paired").glob("*")) + list((P6 / "c1_hashes").glob("*")) + list((P6 / "night152_clean").glob("*.*"))
    for e in (P6 / "n152").rglob("eval_*") if (P6 / "n152").exists() else []:
        files += [e / n for n in ("summary.json", "summary.md", "per_image.csv")]
    files += list((P6 / "cpu").rglob("*.csv")) if (P6 / "cpu").exists() else []
    for n in ("WEEKEND_RESULTS.md", "S8_RESULTS.md", "P2d_REPORT.md"):
        files.append(P5 / n)
    files += [P5 / "logs" / "weekend_dryrun_WEEKEND_RESULTS.md", P5 / "logs" / "s8_dryrun_S8_RESULTS.md"]
    files += list((P6 / "smoke").glob("smoke_*")) + list((P6 / "smoke").glob("*/monitor.csv")) + list((P6 / "smoke").glob("*/config.json"))
    files += list((P6 / "regress").glob("*.json")) + list((P6 / "regress").glob("*.md"))
    files += list((P6 / "cpu").rglob("*.md")) + list((P6 / "cpu").rglob("summary.json")) if (P6 / "cpu").exists() else []
    files += list((P6 / "logs").glob("*.txt")) + list((P6 / "logs").glob("gpu_p6_*.csv"))
    for R in (P6 / "runs").iterdir() if (P6 / "runs").exists() else []:
        files += [R / n for n in ("config.json", "train_log.csv", "train_bands.csv", "val_loss.csv", "val.csv", "lora_norms.csv",
                                  "monitor.csv", "select.csv", "select_aux.csv", "best.json", "run_summary.json")]
        files += list(R.glob("select_per_image_*.csv")) + list((R / "samples").glob("*.png"))
    files += figs + (sorted((P6 / "figures").glob("*.pdf")) if (P6 / "figures").exists() else [])
    zp = P4 / f"handoff_P6_{S}.zip"
    def write(fl):
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for f in dict.fromkeys(fl):   # S2: de-duplicate
                if f.exists() and f.is_file():
                    arc = f.relative_to(P4) if str(f).startswith(str(P4)) else f.name
                    z.write(f, str(arc))
    write(files)
    if zp.stat().st_size > LIMIT:   # drop PDFs, then the 5-s GPU logs, then sample grids
        for drop in (lambda f: f.suffix == ".pdf", lambda f: f.name.startswith("gpu_p6_"), lambda f: f.parent.name == "samples"):
            files = [f for f in files if not drop(f)]; write(files)
            if zp.stat().st_size <= LIMIT: break
    print(f"{zp} {zp.stat().st_size / 2**20:.1f} MiB, report {rep}")

if __name__ == "__main__":
    main()
