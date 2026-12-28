
## D23 — Dữ liệu đa domain và đường ảnh vào mô hình (13/12/2026)

- **Thay D22** (luật đêm Y_med < 46) bằng nhãn đêm hiệu chỉnh từ nhãn bằng mắt (logistic numpy, 8 đặc trưng chuẩn hóa, L2 = 1e-2, đêm khi p ≥ 0,8; mẫu 288 train + 96 holdout chia đều theo 10 decile Y_med, seed 0; sheet chỉ RGB, không ảnh nhiệt, không output mô hình).
  - Holdout FMB: precision N = 0,935 (43/46), recall N = 0,86 (43/50) → **trượt** (cần ≥ 0,97 và ≥ 0,85; 3 FP đều là ảnh nhãn T).
  - Holdout M3FD: precision N = 0,667 (2/3), recall N = 0,25 (2/8) → **trượt**.
  - Phương án dùng: **dự phòng theo cụm** cho cả hai bộ (cụm là đêm nếu có ≥ 1 ảnh nhãn mắt N và không có ảnh D hay T nào).
  - Số ảnh đêm: **FMB 540** (83 cụm; D22: 38), **M3FD 331** (34 cụm; D22: 255).
  - Cụm cảnh (D-b) tính trên toàn bộ ảnh: FMB 508 cụm / 1.500 ảnh, M3FD 1.340 cụm / 4.200 ảnh (thumbnail **ảnh nhiệt** 64 px, file liền số, NCC ≥ 0,90).
- **Trùng cảnh FMB↔M3FD** (SIFT + ratio 0,75 + RANSAC; lọc sơ bộ top 10 theo cosine vector nhiệt 32×24, M3FD crop 1,0/0,9/0,8):
  - Ngưỡng đăng ký (match khi inlier ≥ 40 và tỉ lệ ≥ 0,3; DUP khi NCC sau warp ≥ 0,85): DUP 25, SCENE 1, NONE 514 (trên 540 ảnh FMB-đêm).
  - Đối chứng dương FMB00037↔M3FD00329: **trượt ở mức cặp** (10 inlier, tỉ lệ 0,526, NCC 0,938 → NONE). Ảnh FMB00037 vẫn ra DUP với M3FD00334, khung cùng cụm cảnh CP0 với 00329 (74 inlier, tỉ lệ 1,000, NCC 1,000).
  - Theo luật đã đăng ký, nới tham số một lần (inlier ≥ 25): **DUP 27, SCENE 3, NONE 510**. Cặp 00037↔00329 vẫn NONE (10 inlier).
  - **Dùng kết quả nới (≥ 25)** vì bảo thủ hơn cho kết luận zero-shot. Kiểm bằng mắt: 24 cặp điểm cao nhất là cùng khung; 1 SCENE gần ngưỡng (FMB train/00974↔M3FD 01258) có vẻ dương tính giả, làm loại thừa 1 cụm.
  - FMB-ZS = **494 ảnh** (66 cụm) trước lấy mẫu; FMB-ALL = 540 ảnh có cờ trùng.
- **Tập đánh giá** (tối đa 3 ảnh/cụm, ≤ 240 ảnh, seed 0):
  - M3FD-N **81** (34 cụm) (eval_set.csv sha256 `540fd6f084a74a9a2f671f5b33ba3109657b44b0d82ed5a44070d8812bcbe520`);
  - FMB **175** (trong đó ZS **146**, 66 cụm; cờ trùng 29) (sha256 `e9015fcc0cd5c6834535a500f75368a83d0f7334861f8cf3e6066a87aceddb63`);
  - KAIST-N: **không dùng**. V19 xác nhận set09–11 ngoài kaist_train (mirror richidubey @32b66ff chỉ có set00–05). Mirror pin koifisharriet/KAIST-Multispectral-Pedestrian-Benchmark @e0b3fec chỉ có ảnh `kaist_test` (1 Hz), không có annotation → không tải.
  - Tên domain trong thư mục run: `m3fdN`, `fmb`.
- **Phân loại rò rỉ:**
  - MSRS: in-distribution cho cả hai mô hình;
  - M3FD: rò rỉ khả dĩ cho cả hai mô hình (nghiêng về TG thì kết luận vượt TG là thận trọng);
  - FMB-ZS: zero-shot nếu không trùng cảnh (146 ảnh ≥ 60 → được kết luận zero-shot);
  - KAIST set09–11: không dùng ở CP1 (V19: set09–11 ngoài kaist_train của TG; TherA: R2T2 train có `KAIST_MDPD.zip`, set chưa rõ).
- **Đường ảnh vào mô hình:**
  - crop vuông giữa ở độ phân giải gốc (FMB `[100,0,700,600]`, M3FD `[128,0,896,768]`); TherA 480 (BICUBIC), TG đọc crop gốc rồi tự resize 256; eval 256 (load_gray cho ảnh, NEAREST cho mask, bbox tỉ lệ hóa theo box);
  - style TG: M3FD = 7, FMB = 10 (KAIST = 14 không dùng); CFG 2, NFE 20;
  - TherA-B v1: prompt v1 (cache VLM trích mới, môi trường G:\fresh_test), z̄ của MSRS, DDIM 100, CFG 3.5/1.5;
  - seed mỗi ảnh = seed + crc32(tên) (TherA); TG: seed + chỉ số trong danh sách file đã sắp xếp (như tg_seed_run).
- **Metric blob** trên domain có ảnh nhiệt sáng: chỉ tính trên ảnh mà GT có ≥ 1 blob hợp lệ theo EVAL-v1, báo n (M3FD-N 50/81, FMB 128/175). Biến thể ngưỡng p98,5 (khi μ + 3σ ≥ 255) chỉ để khám phá.
- MDE Δ recall người (80 %, theo cụm, var_d tham chiếu MSRS clean98): M3FD-N 0,118 (ρ = 0,082) / 0,151 (ρ = 0,2); FMB 0,099 / 0,119.

## D24 — Đặc tả luật fusion E0–E7 (13/12/2026)

- **Ký hiệu chung:** TG, B ở 256 px, float64; B′ = tone_match(B, TG) (D20). z cục bộ: z_X = (X − G_σ * X) / (√(G_σ * X² − (G_σ * X)²) + 1), σ = 8 px. hot_blobs theo EVAL-v1; riêng trong luật (không phải trong đánh giá): nếu μ + 3σ ≥ 255 thì dùng ngưỡng p98,5. L (vùng đèn) = dilate 5 px của {max kênh RGB ≥ 245}, RGB ở 256 px cùng crop. softmask(K) = dilate elip 7×7, rồi Gaussian σ = 2, rồi clip [0, 1].
- **E1:** F = (1 − α)·TG + α·B′. α = 0,5 là R2. Đường α ∈ {0; 0,1; …; 1} chỉ để mô tả. α*_LODO: chọn trên các domain khác, α* = argmax trung bình Δrecall người so với TG, với điều kiện cận dưới CI của Δpearson ≥ −0,01 và ΔDISTS ≤ 0,01; rồi áp lên domain còn lại.
- **E2:** mỗi blob b ∈ hot_blobs(B): (a) đồng thuận: giữ b nếu median z_TG trên b > 0, trọng số s_b = sigmoid(median z_TG / 0,25); (b) lọc đèn: bỏ b nếu ≥ 20 % pixel của b nằm trong L; (c) = (a) + (b). m = softmask(hợp các blob được giữ), nhân trọng số s_b với (a) và (c). F = m·B′ + (1 − m)·G, G ∈ {TG, R2}. **Headline đăng ký trước: E2c-R2.**
- **E3:** S_X = max(0, z_X); w = S_B^p / (S_B^p + S_TG^p + 1e-6), p = 1; biến thể p = ∞ là w = 1[S_B > S_TG]. Làm mịn w bằng Gaussian σ = 2; đặt w = 0 trên L. F = w·B′ + (1 − w)·TG.
- **E4:** dùng m của E2c. Pha trộn Laplacian pyramid 4 tầng của B′ và G ∈ {TG, R2}, trọng số theo Gaussian pyramid của m (Burt & Adelson 1983).
- **E5:** K = 4 seed (42–45). μ_TG, σ²_TG, μ_B′, σ²_B′ theo pixel qua các seed (B′_k tone-match với TG_k). w = σ²_TG / (σ²_TG + σ²_B′ + 1e-6), làm mịn Gaussian σ = 2. F = w·μ_B′ + (1 − w)·μ_TG. Đối chứng: R2-K = 0,5·μ_TG + 0,5·μ_B′.
- **E6:** SDEdit với base ∈ {TG, R2-B} và t* ∈ {200, 400, 600}. z_{t*} = √ᾱ·E(base) + √(1 − ᾱ)·ε; TherA-B khử nhiễu tiếp từ t* (không dark init). Output thô được xem như một nguồn.
- **E7:** X-ens-k = trung bình k seed đầu tiên (42, …), k ∈ {1, 2, 4, 10}. R2-k = 0,5·TG-ens-k + 0,5·B′-ens-k. So sánh chính, cùng số mẫu = 2: R2-1 đối với TG-ens-2 và B′-ens-2.
- **E0** (MSRS): tương quan theo pixel của |TG − GT| và |B′ − GT| trong 3 vùng (vật nóng = blob GT ∪ vật có nhãn nóng; đèn L; nền); trần hợp hai nguồn; tỉ lệ vật chỉ một nguồn bắt được.
- Không chọn tham số nào trên domain test, trừ α*_LODO như trên.
- Ghi chú hiện thực (không đổi đặc tả): z_B trong E3 tính trên B′; mặt nạ có trọng số của E2 = dilate xám (max) của bản đồ trọng số; σ² trong E5 dùng ddof = 1 (tỉ số không phụ thuộc ddof). Code: `P4\P7\tools\fusion_rules.py`; unit test: `P4\P7\tests_rules.md` (9/9 đạt; E1 α = 0,5 giống từng bit R2-B của D20 trên 98/98 ảnh).

## D25 — Kế hoạch phân tích (13/12/2026)

- **Vai trò domain:** MSRS-clean98 là domain phát triển và phân tích sâu (10 seed). M3FD-N, FMB (ZS và ALL) là domain xác nhận (KAIST-N không dùng ở CP1, xem D23). Mọi luật ở D24 đều được báo cáo; không bỏ luật nào.
- **Metric:** chính: recall người, recall xe, pearson, DISTS, false_hot (trên ảnh hợp lệ); phụ: PSNR, SSIM, LPIPS, hot_frac, hot_precision, mEF1, kept/leak/hall/lost, false_hot_on_lamp.
- **So với TG:** tiêu chí D20 (1–4).
- **So với R2 (tiêu chí 5).** Một luật "hơn R2" khi đạt (i) và không vi phạm (ii): (i) Δrecall người ≥ +0,02 với CI > 0, hoặc Δfalse_hot ≤ −0,3 với CI < 0; (ii) không gây hại rõ: cận dưới CI Δpearson ≥ −0,01, ΔDISTS ≤ +0,005, cận dưới CI Δrecall người ≥ −0,03.
- **Bội số so sánh:** Holm giữa các luật trong cùng domain, cho phép so với R2 trên recall người và false_hot.
- **Seed:** mean ± sd (ddof = 1) theo seed; CI bootstrap 2000 lần trên metric theo ảnh đã trung bình qua các seed có sẵn; đơn vị bootstrap: ảnh (MSRS, FMB), cụm cảnh (M3FD), đoạn sequence (KAIST); vật thể thì cluster theo ảnh.
- **Phân tầng đăng ký trước:** kích thước vật (tertile theo diện tích ở 256 px), lớp vật, TG bắt được / bỏ sót, khoảng cách tới L (< 10 px hay ≥ 10 px), tertile độ sáng ảnh RGB.
- **Báo cáo:** mọi kết quả (kể cả kết quả bất lợi) đều được báo; khám phá ngoài kế hoạch phải ghi nhãn "exploratory".
