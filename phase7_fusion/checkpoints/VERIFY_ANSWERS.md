# VERIFY_ANSWERS (CP0+, 12/12/2026): V01–V18

Độ tin cậy: **C** = cao (đọc thẳng code hoặc file số, hoặc chạy lại được); **M** = trung bình (suy từ tài liệu, có điểm chưa kiểm); **T** = thấp.
Đường dẫn tương đối tính từ `W:\RGB2Thermal\`.

---

**V01. F0 khác TG (DISTS 0,203 so với 0,195; LPIPS 0,247 so với 0,240): do resample 256→480→256 hay do nguyên nhân khác?**

Trả lời: **Chỉ do resample 256→480→256.** Không có nguyên nhân nào khác.

Cách kiểm (CP0+, CPU):
1. Chạy lại `fuse.py --method F0` (script không sửa) trên ảnh TG s42 của night152.
   - F0 = TG upsample PIL BICUBIC 256→480, tính float, rồi `rint` về uint8 (`fuse.py:4, 36, 89`).
   - Kết quả: **152/152 ảnh giống bit với F0 cũ** (`P5\fusion\night152\F0`, max |Δ| = 0).
2. Eval diag_eval_v2 (256, tol 2), trong đó `load_gray` đưa 480 về 256 bằng BICUBIC:
   - F0 tái tạo: DISTS **0,203**, LPIPS **0,247**;
   - TG gốc: DISTS **0,195**, LPIPS **0,240**;
   - đúng như hai cặp số trong câu hỏi.
3. Δ theo cặp (F0 − TG):

| Metric | Δ [CI 95%] |
|---|---|
| DISTS | +0,008 [+0,008; +0,009] |
| LPIPS | +0,007 [+0,006; +0,008] |
| PSNR | +0,020 dB |
| pearson | +0,001 |
| hot_frac | −0,001 (ns) |
| false_hot | −0,039 (ns) |

   Hai lần resample bicubic làm mờ nhẹ, nên metric cảm nhận (DISTS, LPIPS) xấu đi một chút, còn metric pixel gần như không đổi.

**Hệ quả:** baseline trong bài là TG 256 gốc (§2). F0 chỉ là baseline nội bộ của Phase 5, nên khi so F1–F4 với F0 phải ghi rõ "cùng đường resample".

Bằng chứng: `audit\v01_eval\summary.md`, `audit\v01_cmp.log`, `audit\tools\v01_run.ps1`, `P4\thera_pid_kit\fuse.py`.

Tin cậy: **C**.

---

**V02. Thời gian thật mỗi ảnh (TherA, VLM, TG).**

Trả lời (đo lại G1 trên 10 ảnh đầu của clean98; RTX 5060 Ti 8 GB; chi tiết trong `timing.csv`):
- **TG** L/2, euler NFE20, 256 px:
  - **1,158 s/ảnh** (sd 0,002).
  - Một lần mỗi tiến trình: nạp model 13,7 s, warmup 2,8 s, import 46,5 s.
  - Run s42 cũ: 1,213 s/ảnh. Các seed G3: 1,16–1,18 s/ảnh.
- **VLM** (LLaVA-1.5-7B 4-bit + LoRA, prompt v1):
  - Nạp model **21,4 s** một lần.
  - **0,34–0,42 s/ảnh**: ảnh đầu 1,08 s, sau đó khoảng 0,34 s.
- **TherA** DDIM100, CFG 3.5/1.5, fp32, 480 px:
  - **30,7 s/ảnh** khi không có job CPU chạy cùng.
  - Khoảng 36,5 s/ảnh khi có job CPU nền (IDLE) chạy cùng.
  - Run s42 cũ: **29,3 s/ảnh** (sd 0,13).
  - Nạp model 12,6 s; import 74 s.
- Kết luận về hai số mâu thuẫn trong ledger: con số "TherA ~29,3 s + VLM 0,344 s + nạp 21,5 s" (handoff) **đúng**. Con số "VLM ~15 s/ảnh" là sai, có lẽ đã tính cả thời gian nạp model chia cho số ảnh nhỏ.

Bằng chứng:
- `audit\gpu_tmp\timing_TG.json`, `timing_B.json`, `vlm10\_extract_config.json`
- `P4\runs\thermalgen_L2e20_msrsN_s42\_timing.csv`
- `P4\P5\runs\thera_vlm4b_night_darkinit_night152_s42\_timing.csv`

Tin cậy: **C**.

---

**V03. R2T2-MSRS (1.340 cặp) có chứa ảnh night152 hoặc MSRS-test không?**

Trả lời: **KHÔNG TÌM THẤY** danh sách file R2T2 trên máy.
- Đã tìm tên thư mục chứa "R2T2" (độ sâu ≤ 5) trên mọi ổ C, F, G, P, W, cùng mọi file `*R2T2*` trong `W:\RGB2Thermal`. Đã tìm chữ "R2T2" trong .md/.csv/.json của W:. Kết quả: không có dữ liệu, chỉ có tài liệu nhắc tới.
- Bằng chứng gián tiếp: code train của TherA ghi rõ MSRS nằm trong dữ liệu train. `P4\TherA\llava\data\frozen_vlm_ip2p_dataset.py:156`: `Includes: All MIRAGE_HD datasets (FLIR/M3FD/AVIID1/MSRS/VIVID/NSAVP/VTMOT/IR500K)`. Code **không cho biết** split nào của MSRS.
- Con số 1.340 > 1.083 (số ảnh MSRS-train) gợi ý có thể đã gồm cả ảnh test (1.083 + 361 = 1.444), nhưng **chưa kiểm**.
- URL để kiểm ở CP sau (chưa tải, theo luật mạng): https://huggingface.co/datasets/donkeymouse/TherA-R2T2 (`P4\TherA\README.md:364`).

Tin cậy: **C** cho "không có trên máy"; **T** cho câu hỏi chồng lấn.

---

**V04. dev night30 lấy từ đâu? Có trùng night152 hoặc MSRS-train không?**

Trả lời: dev night30 của Phase 5 là `P4\C1\msrs\rgb_night30`:
- **30 ảnh đêm thuộc MSRS-test**, chính là phần bù của night152 trong 182 ảnh test-N (test-N − manifest_night152 = rgb_night30, khớp từng tên).
- **Không trùng** night152: 0 ảnh trùng tên, 0 ảnh cách ±3 khung.
- **30/30 cách ±3 khung so với một ảnh MSRS-train.** Mọi ảnh dev đều có "anh em" gần trùng trong train của ThermalGen.
- Phase 5 dùng tập này (480 px, dung sai 4 px; guide `thera_matched_msrs_s42`) để chọn tham số F1–F4. Danh sách ở `FROZEN\v1\dev_night30_names.txt`.
- Phân biệt với `P4\P5\C1\val30_night`: 30 ảnh **MSRS-train**, dùng cho P5/P6. Có 28/30 ảnh cách ±3 khung so với ảnh night152.

Bằng chứng:
- `audit\a4_splits.json` (khóa V04, night152.testN_minus_manifest_equals_C1_rgb_night30 = true)
- `P4\P5\fusion\selected_params.json`
- `ThermalGen\datasets_raw\MSRS\{train,test}`

Tin cậy: **C**.

---

**V05. z̄ được tính từ những ảnh nào?**

Trả lời: z̄ được tính từ **toàn bộ 517 ảnh** của `P4\P5\C1\train_night`, không phải khoảng 10 ảnh như ledger ghi.
- 517 ảnh này là ảnh nhiệt đêm MSRS-**train** trừ val30.
- Cách tính: 480 px, VAE mode × scaling factor, trung bình theo kênh.
- Không có ảnh test, nên không rò rỉ test.
- File .pt ghi `n = 517`, `source = "P5/C1/train_night ir_all, 480 px, VAE mode * sf"`, `channel_mean = [−0,72664; −1,65020; 0,63297; 0,76759]`. Khớp ledger.
- Tập train_night có 0 ảnh trùng val30, và cả 517 ảnh đều thuộc MSRS-train.
- Chuyển sang domain khác: z̄ là thống kê MSRS. Dùng nguyên cho FMB/M3FD là một lựa chọn cần ghi (đăng ký ở D23).

Bằng chứng:
- `P4\P5\core_sanity\overfit\train_night_latent_mean.pt` (bản sao trong `FROZEN\v1\raw\`)
- `audit\a4_splits.json` (V05_zbar_file, P5_C1_train_night)
- `P4\thera_pid_kit\core_overfit.py --latent-mean`

Tin cậy: **C**.

---

**V06. F4 vòng 2 có chọn lại tham số trên dev không?**

Trả lời: **Không.** Vòng 2 (dark init) dùng lại nguyên `P4\P5\fusion\selected_params.json` của vòng 1. Không có bước chọn lại.

Bằng chứng: `P4\P5\P2b_REPORT.md:94`; `P4\P5\TEST_LOG.md` mục #9; `selected_params.json` (bản sao trong `FROZEN\v1\raw\P4\P5\fusion\`).

Tin cậy: **C**.

---

**V07. DECISIONS/TEST_LOG nằm ở đâu, mục cuối là gì? D20 có khớp §2 không?**

Trả lời:
- DECISIONS đang dùng là `P4\P6\DECISIONS.md`. `P4\P5\DECISIONS.md` không tồn tại; D20 tự ghi điều này.
  - Trước CP0: D1–D20, mục cuối D20 (fusion theo vùng, ghi 2026-12-11 02:3x).
  - CP0+ thêm D21, D22.
- TEST_LOG gồm `P4\P5\TEST_LOG.md` (#1–#13) và `P4\P6\TEST_LOG.md` (#14–#28; mục cuối trước CP0 là #28, 2026-12-11, D20). CP0+ thêm #29.
- **D20 khớp §2 ledger:**
  - Bốn tiêu chí giống hệt: Δ recall người ≥ +0,05 và CI > 0; cận dưới CI Δ pearson ≥ −0,01; Δ DISTS ≤ +0,01; Δ false_hot ≤ +1,5.
  - Cùng 256 px và `load_gray`, cùng bootstrap 2000, cùng tập night152 và clean98.
  - D20 nói thêm: DISTS so trên ước lượng điểm. §2 không ghi chi tiết này, nhưng không mâu thuẫn.

Bằng chứng:
- `audit\DECISIONS_P6_before_CP0.md:52–…` (D20)
- `audit\TEST_LOG_P6_before_CP0.md` (dòng cuối #28)
- `audit_extended.md` §5

Tin cậy: **C**.

---

**V08. Split MSRS trên đĩa; ThermalGen dùng split nào; night152 và clean98 được tạo ra sao.**

Trả lời:
- Split trên đĩa (`ThermalGen\datasets_raw\MSRS`): train 1.083 (536 D / 547 N), test 361 (179 D / 182 N), detection 80.
- `ThermalGen\configs\datasets\MSRS.yml`: train = `MSRS/train`; val và test = `MSRS/test` (dòng 3–13). Nghĩa là **test được giữ ngoài train**.
- night152 = 182 ảnh test-N trừ 30 ảnh dev (`rgb_night30`). Manifest `P4\C1\msrs\manifest_night152.json` khớp thư mục `rgb_night152`.
- clean98:
  - Luật D5: bỏ ảnh night152 nếu ảnh MSRS-train giống nhất theo SSIM (`P6\cpu\neardup\neardup.csv`, best_ssim_train) cách ±3 số khung.
  - Chạy lại luật ra **đúng 98 ảnh**, giống hệt `night152_clean.json`.
  - Luật chỉ theo tên file ("có ảnh train nào cách ±3") cho 0 ảnh giữ lại, vì train và test xen kẽ khung. Vậy SSIM là bắt buộc.

Bằng chứng: `audit\a4_splits.json`; `P4\P6\night152_clean\night152_clean.json`; `ThermalGen\configs\datasets\MSRS.yml:3–13`.

Tin cậy: **C**.

---

**V09. Embedding VLM có phụ thuộc seed không? Có cache không?**

Trả lời: **Không phụ thuộc seed. Có cache.**
- Embedding là hidden states của một lượt forward, không lấy mẫu: `P4\thera_pid_kit\extract_vlm_cache.py:79`, `ex.extract_hidden_states(...)`.
- Cache 4-bit tái lập được đến sha256 (memory "VLM extract deterministic").
- Cache night152: `P4\P5\vlm_cache\night_night152\<stem>.pt`, prompt v1 ghi trong `_extract_config.json`.
- G3 dùng lại cache này cho mọi seed; seed chỉ ảnh hưởng nhiễu khởi tạo của TherA.
- Mười embedding G1 sinh mới (`audit\gpu_tmp\vlm10`) và ảnh G2 so với s42 cho max |Δpixel| = 1, PSNR ≥ 68,8 dB.

Tin cậy: **C**.

---

**V10. Code định nghĩa hot_frac, hot_z_med, hot_precision, false_hot.**

Trích `P4\thera_pid_kit\diag_eval_v2.py`, dòng 72–80, 94–95, 99–106:

```python
def hot_blobs(g):
    thr = max(np.percentile(g, 98.5), g.mean() + 3 * g.std()); lab, n = ndi.label(g >= thr)
    return [lab == k for k in range(1, n + 1) if (lab == k).sum() >= 15]
def hot_z(p, blobs):                       # K = 15x15 ellipse
    zs = []
    for m in blobs:
        ring = (cv2.dilate(m.astype(np.uint8), K) > 0) & ~m
        zs.append((p[m].mean() - p[ring].mean()) / (p[ring].std() + p[m].std() + 1e-6))
    return zs
# v2_cols: blobs = hot_blobs(GT); z = hot_z(pred, blobs)
"hot_frac": float(np.mean([v > 0.25 for v in z])) if z else float("nan"),
"hot_z_med": float(np.median(z)) if z else float("nan"),
def prec_cols(p_u8, g_u8):
    p, g = p_u8.astype(np.float64), g_u8.astype(np.float64)
    if p.std() < 1e-6:  # flat prediction
        return {"hot_precision": float("nan"), "false_hot_per_img": 0.0, ...}
    real = [v > 0.25 for v in hot_z(g, hot_blobs(p))]   # NaN z (empty ring) counts as not real
    return {"hot_precision": float(np.mean(real)) if real else float("nan"),
            "false_hot_per_img": float(len(real) - sum(real)), ...}
```

Lưu ý:
- hot_precision là NaN ở ảnh không có blob dự đoán. Bản gộp là `hot_precision_pooled` (dòng 224).
- Trên FMB/M3FD, ngưỡng μ + 3σ > 255 ở nhiều ảnh GT (FMB 8/38, M3FD 85/255), nên các metric blob suy biến. Xem `adapter_tests.md`.

Tin cậy: **C**.

---

**V11. Code recall: điều kiện "nóng trong GT", lõi/vành, ánh xạ lớp.**

Trích `P4\thera_pid_kit\p6_objects_v2.py`, dòng 36, 41–44, 67–83:

```python
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)); NAMES = {1: "car", 2: "person", 3: "bike"}
def objz(p, m):
    ring = (cv2.dilate(m.astype(np.uint8), K) > 0) & ~m
    if ring.sum() < 5: return np.nan
    return (p[m].mean() - p[ring].mean()) / (p[ring].std() + p[m].std() + 1e-6)
lab = np.asarray(lab.crop(tuple(it["crop_box"])).resize((A.size, A.size), Image.NEAREST))
for c, cn in NAMES.items():
    cc, n = ndi.label(lab == c)
    for i in range(1, n + 1):
        m = cc == i
        if m.sum() < 15: continue
        zg = objz(g, m)
        if not np.isfinite(zg): continue
        ... "gt_hot": bool(zg > A.thr), "pred_hot": bool(zp > A.thr)   # A.thr = 0.25
```

Diễn giải:
- Lõi = thành phần liên thông của mask nhãn MSRS (Segmentation_labels). Nhãn được crop theo box C1, rồi resize NEAREST về 256.
- Vành = dilate 15×15 trừ lõi.
- "Nóng trong GT" khi z_GT > 0,25. Recall = tỉ lệ vật nóng trong GT có z_pred > 0,25.
- Lớp: 1 = car ("xe" chỉ là car), 2 = person, 3 = bike (không vào bảng chính).

Adapter bbox (`audit\tools\eval_adapter.py`) dùng lại nguyên `objz`. Với mask MSRS nó cho recall **giống hệt** p6_objects_v2: person 0,505085 (n 295), car 0,634146 (n 41). Xem `adapter_tests.md` T4-ref.

Tin cậy: **C**.

---

**V12. Nguồn số FV (bảng 27/11), số seed, có dùng dark init không.**

Trả lời:
- Nguồn: `P4\P6\n152\FV_s{0,1,2}\eval_clean_256\summary.json`. Phần theo vật thể ở `P4\P6\cpu\objects_v2_final\summary_v2.csv`.
- FV = LoRA F (E3b: rank 16, LR 2e-4, 4.000 bước, palette NIGHT) + cache VLM theo ảnh.
- **3 seed là seed TRAIN** của LoRA (F_s0, F_s1, F_s2). Seed inference luôn là 42.
- **Có dark init**: `init_mean = P5\core_sanity\overfit\train_night_latent_mean.pt` (DDIM100, CFG 3.5/1.5).
- A2 đối chiếu 7 số FV ở ledger §4.8 với trung bình 3 seed: **cả 7 MATCH**.

Bằng chứng:
- `P4\P6\n152\FV_s0\pred\_run_config.json` (lora `P6\runs\E3b\ckpt\step_4000.pt`, init_mean, seed 42)
- `P4\P6\P6_FINAL_REPORT.md:7, :106`
- `ledger_check.csv` (§4.8)

Tin cậy: **C**, riêng FV_s1/s2 là **M** (chỉ đọc config của s0).

---

**V13. `fusion_region.py`: tone-match có đúng công thức §3 không; mặt nạ tính trên S hay S′.**

Trả lời:
- **Đúng công thức**:
  - `fusion_region.py:34–36`: `(s - s.mean()) / s.std() * tg.std() + tg.mean()`, theo từng ảnh.
  - std là độ lệch chuẩn quần thể của numpy (ddof = 0).
  - Nếu std(S) ≤ 1e-9 thì S′ = hằng mean(TG).
- **Mặt nạ tính trên S (thô), không phải S′**:
  - `fusion_region.py:56`: `sp = tone_match(s, tg); m, hard = soft_mask(s)`.
  - `soft_mask` (dòng 38–43): hợp các `hot_blobs(s)`, dilate elip 7×7, Gaussian σ = 2, clip [0, 1].
  - Điều này khớp D20, bước (2): "mặt nạ = hợp các blob `diag_eval_v2.hot_blobs(S)`".
  - Ngưỡng của hot_blobs là tương đối (percentile và μ + 3σ), nên phép biến đổi affine dương của tone-match **không đổi** tập blob. Hai cách cho cùng mặt nạ, trừ khác biệt làm tròn.
- R2 = `to_u8(0.5*tg + 0.5*sp)`; `to_u8` = clip 0–255 rồi làm tròn (dòng 45, 57).

Tin cậy: **C**.

---

**V14. Dữ liệu nào trong datasets.csv đã có trên máy; ai ghi "Registered test domain" (LLVIP) và "acquired and evaluated" (M3SVD); kết quả ở đâu.**

Trả lời:
- `datasets.csv` nằm ở `C:\Users\USER\Downloads\datasets.csv` (3.322 byte, 12/12 02:26).
- Theo `C:\Users\USER\Downloads\FUSION_SPEC_handoff_12-12.md:188–190`, đây là "Dữ liệu thầy gửi": **bảng kê do thầy gửi**, không chứa ảnh. Hai cụm từ nằm ở dòng 3 (LLVIP) và dòng 12 (M3SVD) của csv, nghĩa là **phía thầy hoặc người lập bảng** ghi.
- **Ảnh và kết quả đánh giá LLVIP 48 / M3SVD 30 trên máy: KHÔNG TÌM THẤY.**
  - Đã tìm tên thư mục (độ sâu ≤ 5) chứa LLVIP, M3SVD, KAIST, VTUAV, SegFly, Delft, OSM, Isaac, R2T2, FLIR, M3FD, FMB, … trên C, F, G, P, W, xem `data_inventory.csv`.
  - Đã tìm chữ trong .md/.csv/.json của W: (`audit\v14_textsearch.txt`).
  - Handoff dòng 264 ghi việc cần làm là "xin thầy gửi file ảnh và nhãn".
- Dữ liệu thực có trên máy:
  - MSRS (đầy đủ, `ThermalGen\datasets_raw\MSRS`).
  - FLIR: dữ liệu raw của ThermalGen cùng flir20 C1.
  - Chỉ có file preprocess list (1 file mỗi bộ), không có ảnh: KAIST, LLVIP, TARDAL (M3FD) trong `ThermalGen\datasets_preprocess\{KAIST,LLVIP,TARDAL}`.
  - FMB và M3FD do CP0+ tải.

Tin cậy: **C** cho vị trí; **M** cho "ai ghi" (theo handoff).

---

**V15. Cấu hình sampler của TherA và ThermalGen.**

Trả lời:
- **TherA**:
  - DDIM, **100 bước**, CFG text 3.5 và image 1.5, eta = 0.
  - Timestep đầu t0 = scheduler.timesteps[0] = **991**, với ᾱ = 0,00513, √ᾱ = 0,0716.
  - Dark init: z = √ᾱ0·z̄ + √(1−ᾱ0)·ε.
  - Seed mỗi ảnh = (seed + crc32(tên)) mod 2³¹.
  - Nguồn: `P4\thera_pid_kit\thera_infer_lora.py:4–6, 28–29, 40, 87–88`; số liệu ᾱ đối chiếu trong `ledger_check.csv`.
- **ThermalGen**:
  - L/2, **euler cố định NFE 20** (num_steps = 21 truyền vào sampler), **CFG 2**, style MSRS (dataset_index 10), 256 px.
  - **Có ngẫu nhiên theo seed**: `ThermalGen\thermalgen_demo.py:90`, `zs = torch.randn(...)`.
  - Seed mẫu = seed + chỉ số ảnh trong danh sách sắp theo tên (`rgb_night`, 182 ảnh).
  - Nguồn: `P4\runs\thermalgen_L2e20_msrsN_s42\_run_config.json`; `P4\thera_pid_kit\tg_infer_dir.py:5–7`.
  - Lưu ý: mặc định của `thermalgen_demo.py` là dopri5, 50 bước (dòng 15–16). Run s42 **không** dùng mặc định này.
- Hệ quả cho nhiều seed: cả TG và TherA đều cần chạy lại theo seed, nên G3 chạy TG 43–51.

Tin cậy: **C**.

---

**V16. Commit có email cá nhân (chỉ liệt kê).**

Trả lời: 1/26 commit dùng email không phải noreply: **`[commit removed]`** (`[email removed]`, merge PR #1). Không rewrite.

Bằng chứng: `audit\a6_hygiene.json` (V16), `audit_extended.md` §6.

Tin cậy: **C**.

---

**V17. Các số [F\*] ở §3–§4 có khớp file gốc không.**

Trả lời: A2 đối chiếu **542 số** ở ledger §2, §3, §4.1–4.8:
- 523 MATCH;
- 19 MATCH_ROUNDING (17 mean_int, 2 psnr): lệch chỉ vì ledger in ít chữ số; |diff| ≤ nửa đơn vị chữ số cuối;
- **0 MISMATCH, 0 NO_SOURCE.**

Các số [F\*] gồm: z̄, √ᾱ = 0,072, §4.1 TherA gốc (0,068 / 10,5 / 78,4), GT 18,5, FV §4.8. Tất cả khớp file gốc, nên có thể **nâng lên [F]**. CI ở các ô ledger bỏ trống được điền trong `ledger_ci_fill.csv` (59 dòng).

Bằng chứng: `ledger_check.csv`, `ledger_ci_fill.csv`, `audit\tools\a2_ledger_check.py`.

Tin cậy: **C**.

---

**V18. M3FD có trong train của ThermalGen không? (prompt bổ sung)**

Trả lời: **Có thể có, và không xác định được từng ảnh.**
- `ThermalGen\configs\datasets\TARDAL.yml` (dataset_index 7) dùng `TARDAL/M3FD_Detection/{train,test}`.
- `ThermalGen\preprocess\format_datasets_TARDAL.py` gọi `random.shuffle(all_pairs)` **không đặt seed**, rồi chia 80/20. Danh sách test 840 ảnh không khôi phục được, và repo không có file list.
- Mỗi ảnh M3FD-đêm có khoảng 80% khả năng nằm trong train của TG. Vì vậy ledger ghi "test 840 giữ ngoài" là **không dùng được** ở mức ảnh. `scene_clusters.csv` để cột `in_ThermalGen_M3FD_test = UNKNOWN`.
- Thêm: phía TherA, `P4\TherA\llava\data\frozen_vlm_ip2p_dataset.py:106,156` ghi M3FD **đã nằm trong train**, và M3FD/FLIR là validation mặc định của VLM (`vlm_guided_ip2p_dataset.py:101`). Ledger ghi M3FD "zero-shot" với TherA, điều này **mâu thuẫn với code**.

Tin cậy: **C** cho TG (code); **M** cho TherA (code trong repo, chưa đối chiếu dataset card).
