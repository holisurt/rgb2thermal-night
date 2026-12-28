"""CP3 §6.3 (new file): FROZEN/v2_draft = ledger draft + raw CSV copies + MANIFEST.sha256, then read-only (attrib +R).
Refuses to run if FROZEN/v2_draft already exists (never overwrites). Copies only CSV/JSON/MD tables (no images).
  ledger: every number of T1-T6 with its source file and field, D20-D29 headings (P4/P6/DECISIONS.md), TEST_LOG #28-#37 rows."""
import csv, re, shutil, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
from cp3_common import ROOT, now, sha256

import os
DRY = os.environ.get("CP3_FROZEN_DRY")   # rehearsal: write to this temp folder instead, no attrib +R
P7 = ROOT / "P4" / "P7"; FIN = P7 / "final"; DST = Path(DRY) if DRY else ROOT / "FROZEN" / "v2_draft"; RAW = DST / "raw"


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def main():
    if DST.exists():
        raise SystemExit(f"{DST} exists: refusing to overwrite")
    RAW.mkdir(parents=True)
    srcs = sorted(FIN.glob("T*.csv")) + [FIN / "TABLES_FINAL.md"] + sorted((P7 / "stats_cp3").rglob("*.csv")) + sorted((P7 / "stats_cp3").rglob("*.json")) + \
        [ROOT / "data" / "KAIST_v2" / f for f in ("eval_set.csv", "label_stats.csv", "power_MDE.csv", "eval_set_summary.json", "label_stats_per_image.csv")] + \
        [P7 / "tests_e8_cp3.json", ROOT / "audit" / "cp3" / "kaist_match.json", ROOT / "audit" / "cp3" / "kaist_fetch.json", ROOT / "audit" / "cp3" / "downloads.csv"]
    copied = []
    for s in srcs:
        if not s.exists():
            continue
        rel = s.relative_to(ROOT)
        d = RAW / rel; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(s, d); copied.append(rel)
    L = ["# FROZEN_LEDGER_v2_draft (BẢN NHÁP — Claude kiểm rồi mới đổi tên thành v2)", "", f"Tạo lúc {now()} bởi `P4\\P7\\tools\\cp3_frozen.py`. "
         "Mọi số của T1–T6 dưới đây kèm file nguồn (bản sao trong `raw\\`, cùng đường dẫn tương đối) và trường dữ liệu.", ""]
    src_of = {"T2_main.csv": "P4/P7/stats_cp3/<tag>/per_seed.csv (mean, sd: trung bình / độ lệch chuẩn qua seed của value) + levels.csv (level, ci_lo, ci_hi)",
              "T3_rules_vs_R2.csv": "P4/P7/stats_cp3/<tag>/deltas.csv (ref = R2: delta, ci_lo, ci_hi) + criteria.csv + holm.csv (p_holm)",
              "T4_controls.csv": "P4/P7/stats_cp3/<tag>/deltas.csv (delta, ci_lo, ci_hi)",
              "T5_mechanism.csv": "P4/P7/stats_cp3/mech/<tag>/mech_survival.csv (survival, ci) + mech_survival_diff.csv (delta, ci)",
              "T1_datasets.csv": "P4/P7/eval*/<dom>/s42*/per_object.csv (TG, gt_hot), levels.csv (seeds), checkpoints/power_MDE*.csv, data/KAIST_v2/power_MDE.csv",
              "T6_hypotheses.csv": "P4/P7/stats_cp3/kaistN/{deltas,criteria}.csv + stats_cp3/mech/kaistN/mech_survival_diff.csv (cp3_hyp.py)"}
    for t in ("T1_datasets.csv", "T2_main.csv", "T3_rules_vs_R2.csv", "T4_controls.csv", "T5_mechanism.csv", "T6_hypotheses.csv"):
        rows = rd(FIN / t)
        L += [f"## {t} ({len(rows)} dòng)", "", f"Nguồn: {src_of[t]}", "", "| # | khóa | trường | giá trị |", "|---|---|---|---|"]
        for i, r in enumerate(rows, 1):
            key = " · ".join(str(r.get(k, "")) for k in ("domain_pipeline", "tag", "config", "ref", "metric", "control", "kind", "cls", "group", "rule", "hypothesis") if r.get(k, "") != "")
            for k, v in r.items():
                if v in ("", None) or k in ("domain_pipeline", "tag", "config", "ref", "metric", "control", "kind", "cls", "group", "rule", "hypothesis"):
                    continue
                L.append(f"| {t[:2]}.{i} | {key} | {k} | {v} |")
        L.append("")
    dec = (ROOT / "P4" / "P6" / "DECISIONS.md").read_text(encoding="utf-8").splitlines()
    L += ["## Quyết định D20–D29 (tiêu đề trong P4\\P6\\DECISIONS.md)", ""]
    L += [f"- {l.lstrip('#').strip()}" for l in dec if re.match(r"^#+\s*D(2[0-9])\b", l)]
    tl = (ROOT / "P4" / "P6" / "TEST_LOG.md").read_text(encoding="utf-8").splitlines()
    L += ["", "## TEST_LOG #28–#37 (P4\\P6\\TEST_LOG.md)", ""]
    for l in tl:
        m = re.match(r"^\|\s*(\d+)\s*\|", l)
        if m and 28 <= int(m.group(1)) <= 37:
            cells = [c.strip() for c in l.strip("|").split("|")]
            L.append(f"- #{cells[0]} ({cells[1]}): {cells[2] if len(cells) > 2 else ''} — {cells[3][:160] if len(cells) > 3 else ''}")
    (DST / "FROZEN_LEDGER_v2_draft.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    man = []
    for p in sorted(DST.rglob("*")):
        if p.is_file():
            man.append(f"{sha256(p)}  {p.relative_to(DST).as_posix()}")
    (DST / "MANIFEST.sha256").write_text("\n".join(man) + "\n", encoding="utf-8")
    if not DRY:
        subprocess.run(["attrib", "+R", str(DST / "*"), "/S"], check=True)
    print(now(), "v2_draft:", len(copied), "files copied,", len(man), "in manifest")


if __name__ == "__main__":
    main()
