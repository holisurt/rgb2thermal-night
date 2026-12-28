# FROZEN v2 (tạo 2026-12-14T20:21:05)

1. v2 là bản đóng băng chính thức các kết quả CP1–CP3 (MSRS, FMB, FMB-TG7, M3FD-N, KAIST-N), chuyển từ `FROZEN\v2_draft` (13:45 ngày 14/12) sau khi Claude kiểm độc lập.
2. `FROZEN_LEDGER_v2.md`: bản sao nguyên byte của `v2_draft\FROZEN_LEDGER_v2_draft.md` (sha256 79e5e77540f3a13bb1b11818d4fdde6437f29538b42b4b44654f1c7722080500); chỉ đổi tên file.
3. `FROZEN_v2_AUDIT_14-12.md`: biên bản kiểm của Claude, chép nguyên byte; các ghi chú N1–N8 và giới hạn V1–V3 là một phần của v2.
4. `raw\`: bản sao nguyên của `v2_draft\raw\` (bảng final, stats, CSV KAIST, audit CP3).
5. `raw_eval\`: mọi `per_image.csv`, `per_object.csv` dưới `P4\P7\eval*\` (CP1, CP2, CP3), đường dẫn tính từ `P4\P7\`.
6. `registry\`: bản chụp DECISIONS, TEST_LOG, CHANGELOG, DATA_PROVENANCE, `eval_set.csv` KAIST tại thời điểm tạo v2 (CHANGELOG chưa có dòng tạo v2).
7. `code\`: script `P4\P7\tools\` (*.py, *.ps1, *.json) và các module dùng chung chúng import, đường dẫn tính từ `W:\RGB2Thermal`; `code\GIT_STATE.txt` ghi HEAD và trạng thái repo.
8. Không chứa ảnh, dataset, weights hay secret.
9. Đối chiếu: trong `FROZEN\v2\`, tính SHA256 từng file và so với `MANIFEST_v2.sha256` (định dạng `sha256  đường/dẫn`, sắp theo tên, không gồm chính manifest).
10. PowerShell: `Get-FileHash -Algorithm SHA256 <file>`; Python: `hashlib.sha256(open(f,'rb').read()).hexdigest()`.
11. Toàn bộ `v2\` đặt chỉ đọc (attrib +R); `v1\` và `v2_draft\` giữ nguyên.
12. Quy tắc: kết quả mới (seed thêm, sửa pipeline TG trên KAIST, đêm tối…) ghi ở v3, **không sửa v2**.
