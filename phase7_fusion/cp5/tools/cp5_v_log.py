"""CP5 Pha V.1-V.2 bookkeeping: audit/cp5/downloads.csv, DATA_PROVENANCE section, CHANGELOG lines, RUN_STATUS (run once)."""
import csv, collections, json, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, AUD, now, sha256, changelog, status

src = "hf:jsonhash/LLVIP@ac1fd33a71b5b6290638800a724c323f99307152:LLVIP.zip (LFS sha256 b3b55475c093ac54663c467859eb31a82b840b53a7196ad1887cb547e4518b45)"
rows = list(csv.DictReader(open(AUD / "llvip_files.csv", encoding="utf-8")))
g = collections.defaultdict(lambda: [0, 0])
for r in rows:
    m = r["source"].split("::")[1]
    k = "LLVIP/Annotations (test stems)" if "/Annotations/" in m else "/".join(m.split("/")[:3])
    g[k][0] += 1; g[k][1] += int(r["bytes"])
out = AUD / "downloads.csv"
assert not out.exists()
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["time", "source", "member_group", "files", "bytes", "dest", "sha256_ref"])
    w.writerow([now(), src, "central directory (HTTP Range, listing)", 1, "", str(AUD / "llvip_zip_listing.json"), sha256(AUD / "llvip_zip_listing.json")])
    for k, (n, b) in sorted(g.items()):
        w.writerow([now(), src, k, n, b, r"G:\RGB2Thermal_dl\LLVIP\LLVIP", "per-file sha256 + CRC32: audit/cp5/llvip_files.csv sha256 " + sha256(AUD / "llvip_files.csv")])
tot = sum(v[1] for v in g.values())
print({k: v for k, v in g.items()}, f"{tot / 2**20:.1f} MB")
S = json.loads((ROOT / "data" / "LLVIP_v2" / "eval_set_summary.json").read_text(encoding="utf-8"))
with open(ROOT / "checkpoints" / "DATA_PROVENANCE.md", "a", encoding="utf-8") as f:
    f.write(f"""
## CP5 (15/12/2026) — LLVIP (V2, D33)

- Nguồn: link chính thức trong README `bupt-ai-cz/LLVIP` (`download_dataset.md`) chỉ có Google Drive và Baidu, nên dùng mirror Hugging Face `jsonhash/LLVIP`, **ghim commit** `ac1fd33a71b5b6290638800a724c323f99307152`, file `LLVIP.zip` (4 003 858 172 B; LFS sha256 `b3b55475…8b45`, trùng bản `McCheng/LLVIP@e50976ad`).
- Cách tải: chỉ đọc central directory của zip bằng HTTP Range (liệt kê trước khi tải, `audit/cp5/llvip_zip_listing.json`), rồi **tải lẻ chỉ tập test**: `visible/test` 3463, `infrared/test` 3463, `Annotations` của 3463 tên test. Không tải train, không tải cả file zip. CRC32 của từng file được zipfile kiểm khi đọc; SHA256 từng file trong `audit/cp5/llvip_files.csv`.
- Dung lượng: {tot / 2**20:.1f} MB trên đĩa (HTTP 744.9 MB), lưu `G:\\RGB2Thermal_dl\\LLVIP\\LLVIP\\`; trần 5 GB.
- Tập đánh giá: `data/LLVIP_v2/` ({S['n']} ảnh, {S['n_clusters']} cụm, {S['n_scenes']} cảnh), `eval_set.csv` sha256 `{S['eval_set_sha256']}`.
- Lưu ý rò rỉ: LLVIP train có trong tập train của ThermalGen; LLVIP test là val của ThermalGen (D33).
""")
changelog("audit/cp5/downloads.csv", f"tải LLVIP test xong: {len(rows)} file, {tot / 2**20:.1f} MB trên đĩa, HTTP 744.9 MB; nguồn HF jsonhash/LLVIP ghim ac1fd33a; sha256 từng file trong llvip_files.csv", "CP5 Pha V.1", "D33", out)
changelog("checkpoints/DATA_PROVENANCE.md", "ghi nối mục CP5 LLVIP", "CP5 Pha V.1", "D33", ROOT / "checkpoints" / "DATA_PROVENANCE.md")
changelog("data/LLVIP_v2", f"LLVIP-N: {S['n']} ảnh, {S['n_clusters']} cụm, {S['n_scenes']} cảnh; {S['n_person']} người trong crop ({S['n_person_xml']} hộp XML), {S['n_hot_person']} người nóng; "
          f"Y trung vị {S['Y_median']:.1f} (p10 {S['Y_p10']:.1f}, p90 {S['Y_p90']:.1f}), {S['n_Y_lt_40']} ảnh Y<40; MDE recall người {S['MDE_rho0.082']:.3f} (rho 0.082) / {S['MDE_rho0.2']:.3f} (rho 0.2); "
          "contact sheet 24 ảnh đã xem: căn chỉnh RGB-IR và hộp người khớp; cảnh 26 sáng hơn hẳn (chỉ báo, không lọc)", "CP5 Pha V.2", "D33", ROOT / "data" / "LLVIP_v2" / "eval_set.csv")
status(f"CP5 Pha V.1-V.2 xong: LLVIP test tải lẻ từ HF jsonhash/LLVIP@ac1fd33a ({tot / 2**20:.0f} MB); LLVIP-N {S['n']} ảnh, {S['n_clusters']} cụm, {S['n_person']} người, {S['n_hot_person']} người nóng, "
       f"Y trung vị {S['Y_median']:.0f}; contact sheet đã xem, căn chỉnh tốt. Bắt đầu GPU Pha V.3.")
