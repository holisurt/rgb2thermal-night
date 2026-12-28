"""CP4a phase 1: append D30, D31 to P4/P6/DECISIONS.md and TEST_LOG #38, #39 to P4/P6/TEST_LOG.md (append-only), then flag
P4/P7/flags/CP4a_REGISTERED. Times from the system clock. Copies of the appended text -> P4/P8/registry_appended.md."""
import sys, time
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, FLAGS, changelog, status, sha256, state_update

DEC = ROOT / "P4" / "P6" / "DECISIONS.md"
TL = ROOT / "P4" / "P6" / "TEST_LOG.md"
FLAG = FLAGS / "CP4a_REGISTERED"
assert not FLAG.exists(), "already registered"
assert "## D30" not in DEC.read_text(encoding="utf-8"), "D30 exists"
assert "| 38 |" not in TL.read_text(encoding="utf-8"), "#38 exists"
T = time.strftime("%d/%m/%Y %H:%M")

d30 = f"""
## D30 — V1: pipeline TG trên KAIST-N (CP4a, ghi {T})

- **Câu hỏi:** TG style 14 yếu trên KAIST-N (pearson ≈ 0,24) do TG tổng quát hóa kém thật, hay do pipeline của mình (tiền xử lý, crop, style)?
- **Biến thể và job (prompt CP4a Pha 2.3):** V1-T0 train-night, style 14, tiền xử lý hiện tại (crop); V1-T1 train-night theo ThermalGen (P_k); V1-Pk KAIST-N 240 ảnh, style 14, mỗi biến thể P_k; V1-S10 KAIST-N style 10 (MSRS), tiền xử lý hiện tại; V1-S7 KAIST-N style 7 (TARDAL/M3FD), tiền xử lý hiện tại. Seed 42. Mọi đầu ra đưa về đúng vùng crop [64,0,576,512] và độ phân giải đánh giá 256 px của KAIST-N trước khi đo. Đánh giá chỉ TG theo EVAL-v1 (pearson, DISTS, PSNR, false_hot; thêm recall người cho KAIST-N).
- **Mốc:** TG14 hiện tại seed 42, pearson trung bình trên KAIST-N (p₀), tính lại đúng số của seed 42 từ `eval_cp3\\kaistN`.
- **Biến thể P_k chốt từ đọc code (2.1, `P4\\P8\\v1_tg_preproc.md`), trước mọi lần sinh ảnh:**
  - **P1 = "khung đầy đủ, ép vuông như ThermalGen test/val".** RGB 640×512 nguyên khung (không crop) đưa thẳng vào transform của TG: Resize((256,256)) bilinear antialias, không giữ tỉ lệ (`GenericDataloader.py:62-72`, `eval_cfg_experiments.py:57-63`). Đầu ra 256×256 phủ cả khung; lấy cột tương ứng vùng đánh giá x ∈ [64,576] → [25,6; 230,4] px, resize về 256×256 bicubic (như GT). Mọi thứ khác giữ nguyên: thứ tự kênh RGB, [0,1] → (x−0,5)/0,5, style 14, euler 20, CFG 2, seed ảnh = seed + chỉ số ảnh.
  - Các mục còn lại (chuẩn hóa RGB/LWIR, thứ tự kênh, 8-bit, không đảo cực, nội suy) **không khác**; không tạo biến thể cho chúng.
- **Sự thật từ 2.1 ảnh hưởng tới 2.2 (ghi trước khi tải):** mirror richidubey @32b66ff chỉ có ảnh trong `kaist_train/set00` (cấu trúc setXX/VXXX) và `kaist_train/set05` (cấu trúc phẳng `set05/lwir`, `set05/visible`); set01–04 không có ảnh. `format_datasets_KAIST.py:21-37` chỉ nhận cặp trong `setXX/VXXX/{{visible,lwir}}`, nên bỏ qua set05. Nếu TG dùng đúng mirror này thì style 14 chỉ học từ set00 (ban ngày) và **không có frame đêm nào TG đã thấy**.
  - Phương án cho 2.2: tải từ **set05** (đêm, split train của KAIST, cùng cảm biến; nguồn đã duyệt). Giữ luật cách nhau ≥ 200 chỉ số frame; set05 là một video ~2.920 frame nên tối đa ~15 frame, không đủ 30.
  - T0/T1 gắn nhãn "KAIST train-split đêm, TG không thấy theo code". Quy tắc #38 giữ nguyên câu chữ; kết quả đọc kèm nhãn này.
- **Trạng thái GPU lúc đăng ký:** Smart App Control chặn trình thông dịch TG từ 20:27 ngày 14/12. Job 2.3 chỉ chạy khi người dùng mở lại. Không chạy được → V1 = "KHÔNG KẾT LUẬN (chưa chạy)", báo người dùng.
- **Thống kê:** bootstrap 2000 seed 0; theo 82 cụm 10 s (KAIST-N) hoặc theo ảnh (train-night). Δpearson của biến thể so với p₀ ghép cặp theo ảnh, cùng seed 42. Quy tắc kết luận ở TEST_LOG #38.
- **Sau nhánh B/C:** tính lại H1–H5 theo đúng TEST_LOG #35, nhãn "v3 — pipeline sửa" hoặc "v3 — độ nhạy style"; kết quả H1–H6 bản v2 giữ nguyên.
"""

d31 = f"""
## D31 — V3: độ đồng thuận không cần GT (CP4a, ghi {T})

- **Dữ liệu (chỉ ảnh đã có ở v2):** MSRS clean98 s42–51 (98 ảnh); FMB-ALL · TG10 s42–48 (175); FMB-ALL · TG7 s42–48 (175); M3FD-N s42–43 (81); KAIST-N s42–45 (240). Ghép cặp TG seed k với B seed k như R2 ở v2. Ảnh mới của Pha 2 (nếu có) chỉ tính thêm, nhãn phụ lục.
- **Đặc trưng không dùng GT** (ảnh 256 px vùng đánh giá, `load_gray(·, 256)`; B′ = to_u8(tone_match(B, TG)) như D24 và ảnh 'Bp' đã đánh giá):
  - **a1 (chính):** pearson(TG, B′) toàn ảnh.
  - **a2:** Dice giữa hợp các blob nóng của TG và hợp các blob nóng của B′; blob theo `diag_eval_v2.hot_blobs` (luật EVAL-v1). Cả hai rỗng → NaN, bỏ khỏi a2.
  - **a3:** diện tích các đơn vị đơn nguồn (TG-only + B-only) chia tổng diện tích mọi đơn vị. Đơn vị theo `cp2_mech.units` (dilate 3 px, ellipse 7×7, gộp thành phần liên thông), áp lên **mọi** blob, không tách thật/giả vì không dùng GT. Không có blob → NaN.
  - Mỗi đặc trưng tính theo từng seed rồi lấy trung bình theo seed cho từng ảnh.
- **Kết cục (có GT, từ `per_image.csv` đã có):** Δ_img = pearson(R2) − max(pearson(TG), pearson(B)); tính theo từng seed rồi lấy trung bình theo seed.
- **Luật cổng G_τ:** ảnh có a1 ≥ τ dùng R2, ngược lại dùng B. Hàng của G_τ (theo seed, theo ảnh, theo vật) lấy từ hàng R2 hoặc B của chính ảnh đó. Chỉ số cấp domain tính bằng đúng code v2 (`cp1_stats.Data` / `pair_delta`):
  - trung bình theo seed;
  - recall theo `per_object` (vật có gt_hot);
  - false_hot trên ảnh có blob GT nóng (mọi domain trừ MSRS, như v2);
  - bootstrap 2000 seed 0 theo ảnh, hoặc theo cụm ở KAIST-N (82 cụm 10 s) và M3FD-N (34 cụm cảnh).
- **Chọn τ\*** (chỉ trên tập phát triển = MSRS ∪ FMB-ALL·TG10, gộp ảnh):
  - lưới τ = phân vị {{0; 0,1; …; 0,9}} của a1 trên tập phát triển, thêm τ = −∞ (luôn R2) và τ = +∞ (luôn B);
  - τ\* = giá trị làm pearson trung bình theo ảnh (mỗi ảnh một trọng số, trung bình theo seed) của G_τ lớn nhất; bằng nhau → chọn τ nhỏ hơn (gần R2 của v2);
  - τ\* ghi vào CHANGELOG và RUN_STATUS **trước** khi tính G_τ\* trên KAIST-N và M3FD-N;
  - τ\* giữ cố định để kiểm lại trên V2 (LLVIP) trước thứ 6.
- **Vai trò từng domain:** KAIST-N là kiểm chính (đã có số v2 nhưng chưa dùng cho V3). M3FD-N là đối chứng rò rỉ, chỉ báo. FMB-ALL·TG7 chỉ báo, vì dùng chung ảnh B với tập phát triển.
- **Spearman và CI:** bootstrap đơn vị (ảnh hoặc cụm), Spearman trên mọi ảnh của mẫu lại, CI phân vị 95 %. p hai phía = 2·min(P(≤0), P(≥0)). a2, a3 chỉ báo, Holm riêng (2 phép thử, KAIST-N). Quy tắc kết luận ở TEST_LOG #39.
- **Code:** `P4\\P8\\tools\\v3_cp4a.py` (mới).
"""

r38 = (f"| 38 | {time.strftime('%Y-%m-%d %H:%M')} (ghi trước khi sinh/đánh giá), CP4a V1 (GPU TG seed 42; hiện bị SAC chặn) | KAIST-N (240, 82 cụm) + KAIST train-split đêm set05 (≤ 15–30, xem D30) | "
       "TEST_LOG #38 (D30), quy tắc kết luận V1, CI theo cụm 10 s. **Trong phân phối:** median pearson của V1-T0 trên train-night ≥ 0,60 → \"TG chạy đúng trong phân phối với pipeline hiện tại\"; < 0,40 → \"nghi pipeline\" (kể cả khi 2.3 không có biến thể nào vượt ngưỡng). "
       "**Nhánh B (lỗi pipeline):** một biến thể P_k (style 14) có Δpearson so với p₀ ≥ +0,15 **và** CI dưới ≥ +0,10. **Nhánh C (nhạy style):** TG10 hoặc TG7 có Δpearson so với p₀ ≥ +0,15 **và** CI dưới ≥ +0,10; cả hai đạt → chọn style có pearson cao hơn. "
       "**Nhánh A:** không biến thể nào đạt B hoặc C, và trong phân phối ≥ 0,60 → \"TG yếu trên KAIST-N là giới hạn tổng quát hóa thật; kết luận KAIST v2 giữ nguyên\". Trường hợp còn lại (trong phân phối < 0,60 mà không biến thể nào đạt) → \"KHÔNG KẾT LUẬN\", báo, không chạy nhánh nào. "
       "**Sau nhánh B/C:** tính lại H1–H5 theo đúng #35; thêm g = pearson(B) − pearson(TG) mới và vị trí KAIST trên F_when; nếu \\|g\\| ≤ 0,10 thì đây là phép thử thứ hai cho nhánh \"ngang sức\" của H4: R2 > max(TG, B) về pearson với CI loại 0. "
       "Ghi chú D30: train-night = set05 (TG không thấy theo code), nhãn kèm khi đọc. | MỚI: TG s42 (T0, T1, P1, S10, S7) nếu được chạy; CŨ: TG14 s42 KAIST-N (p₀) | có (chỉ để đánh giá) | **Không**: P_k chốt từ đọc code trước khi sinh ảnh; ngưỡng cố định |\n")
r39 = (f"| 39 | {time.strftime('%Y-%m-%d %H:%M')} (ghi trước khi tính đặc trưng/kết cục), CP4a V3 (CPU) | MSRS clean98 + FMB-ALL·TG10 (phát triển, chọn τ*); KAIST-N (kiểm chính); M3FD-N, FMB-ALL·TG7 (chỉ báo) | "
       "TEST_LOG #39 (D31), quy tắc kết luận V3. **H7 (dự báo):** Spearman(a1, Δ_img) > 0 với CI 95 % loại 0 (bootstrap 2000 theo ảnh, theo cụm ở KAIST-N và M3FD-N) ở **KAIST-N**, và cùng dấu (ước lượng điểm) ở MSRS và FMB-ALL·TG10 → ĐẠT; CI trên < 0 ở KAIST-N hoặc khác dấu ở MSRS/FMB-TG10 → KHÔNG ĐẠT; CI KAIST-N chứa 0 → KHÔNG KẾT LUẬN. a2, a3 chỉ báo, Holm riêng. "
       "**H8 (luật dùng được):** trên KAIST-N, G_τ* hơn R2 về pearson (CI dưới > 0) **và** hơn B về false_hot (CI trên < 0), với recall người không kém cái tốt hơn trong hai (R2, B) quá 0,03 (CI dưới của recall(G_τ*) − recall(tốt hơn) ≥ −0,03; \"tốt hơn\" = recall điểm cao hơn trên KAIST-N). ĐẠT chỉ khi đủ cả ba; ngược lại KHÔNG ĐẠT. "
       "Nếu τ* = −∞ hoặc +∞ (hoặc phân vị 0, trùng −∞) thì G_τ* trùng R2 hoặc B: H8 KHÔNG ĐẠT theo cấu trúc; ghi rõ. | CŨ: ảnh TG, TherA-B v2 và per_image/per_object v2; không sinh ảnh | có (kết cục) | **Có, trên tập phát triển**: τ* chọn trên MSRS ∪ FMB-TG10; số trên đó là trong mẫu. KAIST-N, M3FD-N không ảnh hưởng τ* |\n")

with open(DEC, "a", encoding="utf-8") as f:
    f.write(d30 + d31)
with open(TL, "a", encoding="utf-8") as f:
    f.write(r38 + r39)
(P8 / "registry_appended.md").write_text("# Phần ghi nối CP4a\n\n## DECISIONS.md\n" + d30 + d31 + "\n## TEST_LOG.md\n\n" + r38 + r39, encoding="utf-8")
changelog("P4/P6/DECISIONS.md", "ghi nối D30 (V1) và D31 (V3)", "CP4a Pha 1 đăng ký trước", "D30; D31", DEC)
changelog("P4/P6/TEST_LOG.md", "ghi nối #38 (quy tắc V1) và #39 (quy tắc V3)", "CP4a Pha 1 đăng ký trước", "TEST_LOG #38 #39", TL)
FLAG.write_text(time.strftime("%Y-%m-%dT%H:%M:%S"), encoding="utf-8")
changelog("P4/P7/flags/CP4a_REGISTERED", "cờ đặt sau khi ghi D30 D31 #38 #39", "CP4a Pha 1", "D30 D31", FLAG)
status(f"CP4a Pha 1 xong: D30, D31, TEST_LOG #38, #39 ghi nối; cờ CP4a_REGISTERED. sha256 DECISIONS {sha256(DEC)[:12]}…, TEST_LOG {sha256(TL)[:12]}…")
state_update(phase="1", result="registered D30 D31 #38 #39")
print("registered", time.strftime("%H:%M:%S"))
