# audit_extended (CP0+ A6, 12/12/2026)

Công cụ: `audit\tools\a6_hygiene.py`, kết quả thô `audit\a6_hygiene.json`. Chỉ đọc, không sửa file nào.

## 1. Lỗi cú pháp

- 495 file `.py` trong `W:\RGB2Thermal`. Đã bỏ qua `.venv*`, `venv`, `site-packages`, `__pycache__`, `.git`. Kiểm bằng `compile()` trong bộ nhớ, không ghi `.pyc`.
- **0 lỗi cú pháp.**

## 2. Bí mật / thông tin cá nhân trong file repo đã track

Repo: `repo\rgb2thermal-night`, 1.896 file tracked. Mẫu tìm: `hf_`, `ghp_`, `github_pat_`, `sk-`, `api_key`, `token=`, `password`, email.

- **Không có token hay khóa nào.**
- Có 4 email, tất cả là địa chỉ ví dụ `res***@example.org` trong User-Agent của test `code/thermalgen_scripts/tests/test_phase2_commons.py` (dòng 75, 99, 122, 147). Đây là domain `example.org` dành cho ví dụ, không phải email cá nhân, nên không cần xử lý.
- Lịch sử git (V16): xem §6.

## 3. File lớn và `.gitignore`

- Có 2 file tracked lớn hơn 5 MB:
  - `phase3_downstream_yolo/results/manifests/split_manifest.json` (10,8 MB);
  - `phase1_thermalgen_baseline/results/sampling_steps/sweep_boson_mixed_flights_…/results_full.json` (8,6 MB).
  - Cả hai là JSON kết quả, không phải ảnh hay trọng số.
- Có 115 file PNG/JPG được track. Các file này nằm trong các ngoại lệ `!**/figures/...` và `!phase3_downstream_yolo/results/**/*.png` của `.gitignore`.
- Thử `git check-ignore` với 9 đường dẫn mẫu: ảnh `.png`/`.jpg`, `datasets/`, `data/`, `.pt`, `.safetensors`, `.ckpt`, `.venv/`, `venv/`. **Cả 9 đều bị ignore (True).** Riêng `data/` bị ignore nhờ luật `*.bin`/`*.png`, vì không có dòng `data/` riêng.
- **Khuyến nghị (không thực hiện):** thêm dòng `data/` vào `.gitignore` trước khi có ai chép thư mục `W:\RGB2Thermal\data\` (FMB/M3FD) vào repo. Lý do: các file CSV hoặc nhãn `.xml` trong đó không bị luật ảnh chặn.

## 4. Câu đã bị thay thế (ledger §5: X01, X02)

Chuỗi tìm: `−0,033`, `-0.033`, `136 ảnh`, `chỉ xuất hiện sau khi fine-tune`, `mất vật nóng`.

- **Trong `W:\RGB2Thermal` (.md và .docx):**
  - `−0,033` chỉ có trong chính ledger.
  - `-0.033` xuất hiện 118 lần, trong các `summary.md` và báo cáo P5/P6. Đây là **số đo trong bảng**, ví dụ CI hoặc giá trị metric, không phải câu X01, nên là dương tính giả.
  - `chỉ xuất hiện sau khi fine-tune` chỉ có trong ledger (§5 X02).
  - `136 ảnh`: 0 lần.
- **Ngoài workspace, chỉ đọc, các .docx trong `C:\Users\USER\Downloads\` (nơi ledger nói các tài liệu cũ còn nằm):**

| Tài liệu | Câu cũ còn sót |
|---|---|
| `Fusion_2Vong_DayDu_11-12.docx` và bản `(1)` | `−0,033` ×3, `mất vật nóng` ×2, `chỉ xuất hiện sau khi fine-tune` ×1 (X01 + X02) |
| `Fusion_2Vong_KetQua_KhoiTaoToi_11-12.docx` | `−0,033` ×2, `mất vật nóng` ×2 |
| `OnTap_Fusion_PromptTuning_FineTune_RGB2Thermal_10-12.docx` | `−0,033` ×4, `mất vật nóng` ×1 |
| `BaoCao_Fusion_Vung_TrungBinh_11-12.docx` và bản `(1)` | `−0,033` ×1 |
| `finetune+fusion.docx` | `−0,033` ×2 |
| `HanhTrinh_RGB2Thermal_Dem_FineTune_Fusion_27-10_16-11.docx` | `−0,033` ×2 |

  `−0,033` có thể là số khác, cần đọc ngữ cảnh. Còn `mất vật nóng` và `chỉ xuất hiện sau khi fine-tune` chắc chắn là câu X01/X02. **Chưa sửa**, vì CP0 không được ghi ra ngoài các thư mục cho phép. Cần sửa ở CP sau.
- Không tìm thấy file nào tên `GiaiThich_…`. Đã tìm trong `W:\RGB2Thermal` và `C:\Users\USER\Downloads`. **KHÔNG TÌM THẤY.**

## 5. DECISIONS / TEST_LOG

- `P4\P6\DECISIONS.md`: mã D1 đến D22 liên tục, không trùng, không thiếu. D21 và D22 là phần CP0+ thêm vào.
- TEST_LOG:
  - `P4\P5\TEST_LOG.md` có #1–#13; `P4\P6\TEST_LOG.md` có #14–#29.
  - Không trùng, không thiếu số. Ngày không giảm.
  - Mọi mã D được nhắc tới đều tồn tại.
  - 15 mục không nhắc D nào: #1–#14 và #22. Các mục #1–#13 có trước hệ D của P6, nên đây không phải lỗi, chỉ ghi nhận.
- #29 do CP0+ thêm, **trước** bước sinh ảnh G3. Lý do ở RUN_STATUS và CP0_REPORT §8.

## 6. V16: commit có email cá nhân (chỉ liệt kê, KHÔNG rewrite)

- 26 commit (mọi nhánh).
- **1 commit** dùng email không phải noreply: `[commit removed]`, email `[email removed]`. Đây là commit merge PR #1, khớp memory "gh rejects noreply author".
- Các commit còn lại dùng noreply.
