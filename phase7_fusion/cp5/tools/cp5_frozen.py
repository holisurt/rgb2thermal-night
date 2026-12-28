"""CP5 Pha 4.4 (new file, same design as P4/P7/tools/cp3_frozen.py): FROZEN/v3_draft = ledger + raw CSV/JSON/MD copies + MANIFEST.sha256,
then read-only (attrib +R). Refuses to run if FROZEN/v3_draft exists (never overwrites). No images.
Ledger: every number of T1-T6 (v3 and the v2 columns), E7 disjoint pairs (D32), V3 'v3 — đủ seed', V2 LLVIP-N (#41), with source file and field;
D32-D33 headings, TEST_LOG #40-#41 rows."""
import csv, os, re, shutil, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, P9, now, sha256

DRY = os.environ.get("CP5_FROZEN_DRY")
DST = Path(DRY) if DRY else ROOT / "FROZEN" / "v3_draft"; RAW = DST / "raw"
KEYS = ("domain_pipeline", "tag", "config", "ref", "metric", "control", "kind", "cls", "group", "rule", "hypothesis", "contrast", "comp", "feature", "name")


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if p.exists() else []


def main():
    if DST.exists():
        raise SystemExit(f"{DST} exists: refusing to overwrite")
    RAW.mkdir(parents=True)
    FIN = P9 / "final"
    srcs = sorted(FIN.glob("*.csv")) + sorted(FIN.glob("*.md")) + sorted((P9 / "stats").rglob("*.csv")) + sorted((P9 / "v3").rglob("*.csv")) + \
        sorted((P9 / "v3").glob("*.json")) + sorted((P9 / "v2").glob("*")) + [P9 / "seed_inventory.csv", P9 / "registry_appended_cp5.md", P9 / "V2_REPORT.md", P9 / "TG_STYLE_MAP.md"] + \
        [ROOT / "data" / "LLVIP_v2" / f for f in ("eval_set.csv", "eval_set_summary.json", "label_stats.csv", "label_stats_per_image.csv", "power_MDE.csv")] + \
        [ROOT / "audit" / "cp5" / f for f in ("downloads.csv", "llvip_selection.csv", "llvip_selection.json")]
    copied = []
    for s in srcs:
        if s.exists() and s.is_file():
            rel = s.relative_to(ROOT); d = RAW / rel; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(s, d); copied.append(rel)
    L = ["# FROZEN_LEDGER_v3_draft (BẢN NHÁP v3 — chờ Claude kiểm; v2 vẫn là bản đăng ký cho CP3)", "",
         f"Tạo lúc {now()} bởi `P4\\P9\\tools\\cp5_frozen.py`. Mọi số dưới đây kèm file nguồn (bản sao trong `raw\\`, cùng đường dẫn tương đối) và trường dữ liệu. "
         "Cột `v2_*` chép từ `FROZEN\\v2\\raw\\P4\\P7\\final\\`.", ""]
    tabs = [(FIN / "T1_datasets.csv", "P4/P9/eval*/ + P4/P7/eval*/ (TG s42 rows), P4/P9/stats/<tag>/levels.csv, power_MDE"),
            (FIN / "T2_main.csv", "P4/P9/stats/<tag>/per_seed.csv (mean, sd) + levels.csv (level, ci); v2_* = FROZEN v2 T2_main.csv"),
            (FIN / "T3_rules_vs_R2.csv", "P4/P9/stats/<tag>/deltas.csv (ref R2) + criteria.csv + holm.csv; v2_d_* = FROZEN v2 T3"),
            (FIN / "T4_controls.csv", "P4/P9/stats/<tag>/deltas.csv"),
            (FIN / "T5_mechanism.csv", "P4/P9/stats/mech/<tag>/mech_survival*.csv"),
            (FIN / "T6_hypotheses.csv", "P4/P9/stats/kaistN/{deltas,criteria}.csv + mech (cp3_hyp rules, TEST_LOG #35); v2_verdict = FROZEN v2 T6"),
            (FIN / "changes_vs_v2.csv", "cp5_final.tables (TEST_LOG #40)"),
            (P9 / "stats" / "e7_pairs.csv", "cp5_final.e7 (D32: R2-1 − X-ens-2, mean of 5 disjoint pairs, bootstrap by domain unit)"),
            (P9 / "v3" / "spearman.csv", "cp5_final.v3 (a1 vs Δ_img, all seeds)"), (P9 / "v3" / "gate_vs_refs.csv", "cp5_final.v3 (G_τ, τ* = 0.2224 fixed)"),
            (P9 / "v2" / "v2_hypotheses.csv", "cp5_v2.py (TEST_LOG #41)"), (P9 / "v2" / "v2_e7.csv", "cp5_v2.py"), (P9 / "v2" / "v2_levels.csv", "cp5_v2.py")]
    for p, src in tabs:
        rows = rd(p)
        L += [f"## {p.name} ({len(rows)} dòng)", "", f"Nguồn: {src}", "", "| # | khóa | trường | giá trị |", "|---|---|---|---|"]
        for i, r in enumerate(rows, 1):
            key = " · ".join(str(r.get(k, "")) for k in KEYS if r.get(k, "") not in ("", None))
            for k, v in r.items():
                if v in ("", None) or k in KEYS:
                    continue
                L.append(f"| {p.stem[:3]}.{i} | {key} | {k} | {v} |")
        L.append("")
    for f in ("verdict_v3_fullseeds.json",):
        p = P9 / "v3" / f
        if p.exists():
            L += [f"## {f}", "", "```json", p.read_text(encoding="utf-8"), "```", ""]
    p = P9 / "v2" / "v2_verdict.json"
    if p.exists():
        L += ["## v2_verdict.json (V2 LLVIP-N)", "", "```json", p.read_text(encoding="utf-8"), "```", ""]
    dec = (ROOT / "P4" / "P6" / "DECISIONS.md").read_text(encoding="utf-8").splitlines()
    L += ["## Quyết định D32–D33 (tiêu đề trong P4\\P6\\DECISIONS.md)", ""] + [f"- {l.lstrip('#').strip()}" for l in dec if re.match(r"^#+\s*D3[23]\b", l)]
    tl = (ROOT / "P4" / "P6" / "TEST_LOG.md").read_text(encoding="utf-8").splitlines()
    L += ["", "## TEST_LOG #40–#41", ""]
    for l in tl:
        m = re.match(r"^\|\s*(\d+)\s*\|", l)
        if m and int(m.group(1)) in (40, 41):
            L.append(f"- {l[:400]}")
    (DST / "FROZEN_LEDGER_v3_draft.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (DST / "README_v3_draft.md").write_text(
        "# FROZEN v3_draft (CP5)\n\n1. Bản nháp v3: CP5 đủ 10 seed (D32) + V2 LLVIP-N (D33). v2 không đổi.\n"
        "2. `FROZEN_LEDGER_v3_draft.md`: mọi số T1–T6, E7 cặp rời, V3 đủ seed, V2, kèm nguồn.\n3. `raw\\`: bản sao CSV/JSON/MD (đường dẫn tính từ `W:\\RGB2Thermal`).\n"
        "4. `MANIFEST.sha256`: `sha256  đường/dẫn`, không gồm chính manifest. Toàn bộ thư mục chỉ đọc (attrib +R).\n5. Không có ảnh, dataset, weights hay secret.\n", encoding="utf-8")
    man = [f"{sha256(p)}  {p.relative_to(DST).as_posix()}" for p in sorted(DST.rglob("*")) if p.is_file()]
    (DST / "MANIFEST.sha256").write_text("\n".join(man) + "\n", encoding="utf-8")
    if not DRY:
        subprocess.run(["attrib", "+R", str(DST / "*"), "/S"], check=True)
    print(now(), "v3_draft:", len(copied), "files copied,", len(man), "in manifest; MANIFEST sha256", sha256(DST / "MANIFEST.sha256"))


if __name__ == "__main__":
    main()
