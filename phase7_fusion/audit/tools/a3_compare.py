"""CP0+ A3a/A3c comparisons.
A3a: audit\\repro_eval\\summary.json vs P5\\results\\night152_hotprec\\summary.json and P5\\fusion_region\\step0_check\\summary.json
     (every list-valued metric: mean, CI lo, CI hi). Pass: max |diff| <= 1e-6.
A3c: audit\\repro_eval20\\per_image.csv vs the same 20 images in audit\\repro_eval\\per_image.csv: bit-identical strings.
Writes audit\\a3_compare.md."""
import csv, json
from pathlib import Path

A = Path(r"W:\RGB2Thermal\audit")
L = ["# A3a / A3c comparison", ""]
new = json.loads((A / "repro_eval" / "summary.json").read_text(encoding="utf-8"))
for name, p in (("night152_hotprec", Path(r"W:\RGB2Thermal\P4\P5\results\night152_hotprec\summary.json")),
                ("fusion_region/step0_check", Path(r"W:\RGB2Thermal\P4\P5\fusion_region\step0_check\summary.json"))):
    old = json.loads(p.read_text(encoding="utf-8"))
    same_set = old["set"]["names"] == new["set"]["names"]
    worst, worst_k, n = 0.0, "", 0
    for m in new["models"]:
        if m not in old["models"]:
            L.append(f"- {name}: model {m} missing in old"); continue
        for k, v in new["models"][m].items():
            if not isinstance(v, list) or k == "kid" or k not in old["models"][m]:
                continue
            for a, b in zip(old["models"][m][k], v):
                if a is None or b is None or a != a or b != b:
                    continue
                d = abs(a - b); n += 1
                if d > worst:
                    worst, worst_k = d, f"{m}.{k}"
    L.append(f"- A3a vs {name}: same image set = {same_set}; {n} numbers compared; max |diff| = {worst:.3e} ({worst_k}); "
             f"PASS(<=1e-6) = {worst <= 1e-6}")
rows_full = {(r["model"], r["name"]): r for r in csv.DictReader(open(A / "repro_eval" / "per_image.csv", encoding="utf-8"))}
p20 = A / "repro_eval20" / "per_image.csv"
if p20.exists():
    r20 = list(csv.DictReader(open(p20, encoding="utf-8")))
    diff = 0; cells = 0
    for r in r20:
        f = rows_full[(r["model"], r["name"])]
        for k, v in r.items():
            cells += 1
            if f.get(k) != v:
                diff += 1
    L.append(f"- A3c: second run on 20 images ({len(r20)} rows, {cells} cells): cells not bit-identical (string compare "
             f"of CSV) = {diff}; PASS = {diff == 0}")
(A / "a3_compare.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
