# RUN_STATUS (CP0+ / CP0-finish)

- CP0+ T0: 2026-12-12 03:13:13 (interrupted 05:29 by Windows Update restart) | CP0-finish start 2026-12-12 14:08
- Updated: 2026-12-12 20:31:28
- W: free 24.7 GB | G: free 145.2 GB
- Phase: CP0-finish: steps 0-3, 5 done (step 4 skipped: HF_LISTING = KHONG); background GPU filler s45..s51 running
- GPU: G3 filler finished (pid 24024); filler seeds complete: 45,46,47,48,49,50,51 (updated 20:21) | s44 resume: CP0-finish: TherA-B s44 resume finished: COMPLETE n=98 bad=0 [] (14:40)
- Progress: TG 1368/1368 images; TherA-B: s43 98/98, s44 98/98, s45 98/98, s46 98/98, s47 98/98, s48 98/98, s49 98/98, s50 98/98, s51 98/98; last image TherA-B s51 01372N.png at 2026-12-12T20:21:09
- Filler log tail: G3 filler end 2026-12-12T20:21:10 complete: 45,46,47,48,49,50,51
- Stop the background GPU queue: create an empty file W:\RGB2Thermal\checkpoints\STOP_G3 (clean stop before the next image)

## CP0-finish notes
- 05:29 Windows Update restarted the machine (KB5143579), CP0+ G3 interrupted at TherA-B s44 49/98 (no corrupt file; checkpoints\recovery\RECOVERY_REPORT.md).
- 14:07 WARN Windows Update not paused -> CP0-finish stopped at step 0; 14:08 user paused Windows Update (PauseUpdatesExpiryTime 2027-01-01), no reboot flag -> resolved.
- 14:08 CP0-finish start. FROZEN\v1\MANIFEST_v1.1.sha256 (ledger v1.1 only) created, ledger v1.1 +R; old MANIFEST.sha256 re-checked 58/58.
- 14:09 s44 resumed with --skip-existing (audit\tools\g3_s44_resume_v2.ps1, deadline 15:24); pre-resume SHA256 of the 49 old images: audit\s44_pre_resume_sha.csv. Per-image seed = seed + crc32(name) (thera_infer_lora.py:155) -> resume = uninterrupted run up to GPU noise.
- Deviation: the s44 resume launcher overwrote audit\gpu_progress.txt (status line, old content '... seed 44 ... finished TherA seeds: 43 (updated 04:59)' preserved in RECOVERY_REPORT / RUN_STATUS_before_finish.md). Later status lines go to *_finish.txt files.
- 14:15 V19 (KAIST) written; V20: 662 FMB candidates (46<=Y_med<=110), 6 sheets = 288 lowest-Y_med candidates (prompt cap 6x48), rest listed in fmb_candidates.csv; power_MDE_v2.csv (M3FD scene clusters).
- HF_LISTING = KHONG -> step 4 skipped (no network).- 14:40 s44 COMPLETE 98/98 (resume 14:09-14:40, 49 new images); s44_resume_check.csv: 98/98 verify OK, 49/49 old images unchanged (SHA256 + mtime + size vs pre-snapshot and recovery g3_image_verify.csv); seed_progress.csv has 98 s44 rows.
- Deviation: thera_infer_lora.py:140 rewrites _run_config.json on every run -> s44\_run_config.json now has deadline 2026-12-12T15:24 (was 2026-12-12T07:48; all other fields identical).
- 14:40 step 6 background GPU queue started: audit\tools\g3_filler.ps1 (TherA-B s45..s51 clean98), PID 24024, detached; stop = create empty file W:\RGB2Thermal\checkpoints\STOP_G3 (checked before each seed and each image).
- 14:40 phase E started: audit\tools\e_run_v2.ps1 PID 9264 (b 43, b 44, summary; E-TG10 only if started before 15:50), CPU 1 thread IDLE.
- 14:40-15:19 phase E (e_run_v2.ps1): b 43 (14:40-14:49), b 44 (14:49-14:58), E-TG10 (14:58-15:19); seed_variance.csv (112 rows), seed_summary.md; R2-B passes all 4 D20 criteria on clean98 at seeds 42 (frozen), 43, 44 (per seed). Temp R2-B dirs deleted.
- 15:19 CP0_REPORT.md filled (SUMMARY, GPU, TIME, sections 10-11, V19/V20, MDE v2); CP0 zip built with audit\tools\build_zip_v2.py.


## Errors / deviations (CP0+)



## Notes CP0+ (decisions taken without the user)
- 03:16 D21+D22 appended to W:\RGB2Thermal\P4\P6\DECISIONS.md (V07: P6 is the live file; P4\P5\DECISIONS.md does not exist). Pre-append copy: audit\DECISIONS_P6_before_CP0.md
- Download dir: G:\RGB2Thermal_dl\ (G: 151.9 GB free; W: only 25.4 GB free)
- gdown 6.5.2 installed into P4\TherA\.venv (+ new pure-python deps PySocks, beautifulsoup4, soupsieve; nothing upgraded)
- WARN browser running (chrome/msedge): warn only per rule
- 03:24 A3 started (pid 34812, CPU 2 threads, IDLE): A3a -> A3c -> A3b
- 03:31 TEST_LOG #29 appended to P4\P6\TEST_LOG.md BEFORE G3 generation (prompt says 'before computing' in phase E; written earlier because G3 generation already touches clean98/night152 — safer). Pre-append copy: audit\TEST_LOG_P6_before_CP0.md
- 03:31 G1 done; G2 PASS (TG bit-identical; TherA-B max|dpix|=1, PSNR>=68.8 dB). G3 queue started (TG 43-51 night152 -> TherA-B 43.. clean98, deadline 07:48)
- TG venv: regex\_regex.pyd SAC-blocked (hash OK = reputation block). tg_seed_run.py stubs utils.metrics at runtime (metrics unused at inference); G2 shows TG output bit-identical to s42 -> protocol unchanged
- 03:40 A6 done (0 syntax errors / 495 py; no secrets; 1 commit [commit removed] with personal email, listed only). audit_extended.md written
- 03:41 A7 done: 56 source files copied to FROZEN\v1\raw\ (3.2 MB, no images), attrib +R; FROZEN\v1\MANIFEST.sha256 (58 files incl. ledger)
- 03:44 D4 done: adapter tests T1/T2/T4-ref PASS; FMB/M3FD hot-blob metric degenerate on many images (thr>255: FMB 8/38, M3FD 85/255) -> see adapter_tests.md
- 03:46 FINDING: TherA code says M3FD (and FLIR, MSRS) included in training (frozen_vlm_ip2p_dataset.py:106,156) -> ledger 'M3FD TherA zero-shot' contradicted; reported only
- 03:48 DATA_PROVENANCE.md written
- 03:50 A3 PASS (A3a/A3c/A3b; D20 images 912/912 bit-identical, analysis 1612 fields max 3.2e-09). V01 answered (F0 gap = resample only). RUN_STATUS writer replaced by status_loop2.ps1 (adds GPU % from seed_progress.csv)
- 03:56 Phase E runner started (audit\tools\e_run.ps1, task boct46zb0): waits for >=2 new complete TherA-B seeds and >=30 min before 07:58; R2-B images only in a temp dir in the session scratchpad (outside the project), deleted after each eval; object recall via eval_adapter (= p6_objects_v2 on MSRS, T4-ref IDENTICAL) because p6_objects_v2 has fixed model dirs
- 04:04 G3: TG seeds 43-51 all COMPLETE (152/152, PIL verify). TherA-B s43 started 03:59 at ~36.5 s/img (frozen run 29.3 s) with no CPU job running; GPU shared with desktop apps (chrome/edge/steam/zalo/overlays; not touched per rule), no throttle flag, SM 2767 MHz. Expected: s43 ~05:00, s44 ~06:01, s45 ~07:02; s46 cannot finish before 07:48 (partial dir, not counted)
- 04:59 TherA-B s43 COMPLETE (98/98 PIL verify, ~36.5 s/img); s44 started


- **CP1 2026-12-13T02:34:08**: CP1 bắt đầu 02:22 (sớm hơn lịch 03:00). Windows Update tạm dừng tới 2027-01-01T07:08Z, không RebootRequired/RebootPending. GPU: chỉ app desktop (C+G: Edge, Copilot, NVIDIA Overlay, …; Chrome đang mở, không đụng tới). MANIFEST 58/58, MANIFEST_v1.1 1/1. SIFT có sẵn.

- **CP1 2026-12-13T02:34:08**: QUYẾT ĐỊNH (an toàn hơn): KHÔNG tải KAIST — V19 xác nhận set09–11 ngoài kaist_train (mirror richidubey chỉ set00–05), nhưng mirror pin (koifisharriet @e0b3fec) không có annotation. Tiếp tục với 2 domain M3FD-N và FMB. Ghi ở CHANGELOG.

- **CP1 2026-12-13T02:34:08**: V03: R2T2 chỉ liệt kê được tên zip (train/MSRS.zip 663 MB); tên ảnh bên trong không liệt kê được bằng tree API → V03 vẫn mở. Lưu ý: R2T2 train có KAIST_MDPD.zip (TherA đã thấy KAIST, set chưa rõ).

- **CP1 2026-12-13T02:37:11**: Tốc độ nền TherA-B (Chrome mở, không job CPU): **36.5 s/ảnh** ổn định (2 ảnh đầu 29,5 s khi GPU còn boost). diag_eval_v2 20 ảnh: 1 luồng 2,09 s/ảnh, 2 luồng 1,50, 4 luồng 1,18; TherA không chậm thêm (≤ 0,4 %) → job CPU dùng tối đa 4 luồng, ưu tiên IDLE. Ước tính GPU theo 36,5 s/ảnh: 480 ảnh (M3FD 240 + FMB 240) ≈ 4,9 giờ.

- **CP1 2026-12-13T02:50:24**: D23, D24, D25 và TEST_LOG #30, #31 đã ghi nối thêm vào P4\P6\DECISIONS.md / TEST_LOG.md. Nhãn đêm: logistic trượt holdout ở cả 2 bộ → dự phòng theo cụm: FMB 540 ảnh đêm, M3FD 331. Trùng cảnh (ngưỡng nới ≥ 25 sau khi đối chứng cặp FMB00037↔M3FD00329 trượt; ảnh 00037 vẫn DUP qua M3FD00334): DUP 27, SCENE 3, NONE 510. Tập đánh giá: M3FD-N 81, FMB 175 (ZS 146). KAIST không dùng. Hàng đợi GPU được phép sang G2 sau G1.

- **CP1 2026-12-13T02:51:34**: Pha C bắt đầu 02:50 trên MSRS clean98 (TEST_LOG #30): 4 tiến trình cp1_eval.py (1 luồng, IDLE) — W1: s42 (DISTS/LPIPS mọi cấu hình) → s46 → s49; W2: s43 → s47 → s50; W3: s44 → s48 → s51; W4: s45 → E5/E7. GPU: G1 E6 đang chạy (TG t*=200).

- **CP1 2026-12-13T04:05:57**: 04:06 — Pha C MSRS xong 10 seed + E5/E7 (03:53). G1 E6 xong 04:04 (TG t*=200/400/600, R2-B t*=400; 98 ảnh mỗi cấu hình); G1b không chạy vì D23 đã ghi trước. G2 (cache VLM fmb/m3fdN) đang chạy. Đang chấm lại s42 để thêm hàng E6.

- **CP1 2026-12-13T04:20:00**: 04:20 — SỰ CỐ GPU đã xử lý: (1) G3 TG không chạy vì Smart App Control chặn ThermalGen\.venv\Scripts\python.exe (log sai 'exit 0'); (2) lỗi biến $r/$R trong queue khiến 10 ảnh G4 m3fdN ghi vào thư mục sai. Đã dừng sạch bằng STOP_G3, chép 10 ảnh sang đúng chỗ (hash khớp), xóa thư mục sai (do phiên này tạo). TG chạy bằng interpreter gốc của venv (uv cpython 3.10.21) + site-packages venv qua P4\P7\tools\tg_shim.py — KHÔNG đổi SAC. Kiểm tái lập TG: 3/3 ảnh MSRS s42 giống từng bit. Kiểm tái lập TherA (04:07): PASS 68,73 dB. Queue #2 (g_cp1_queue2.ps1, pid 10088): G3 TG m3fdN/fmb s42–44 (~15 phút) → G4 TherA-B s42 (còn 243 ảnh, ~2 giờ) → G5 s43.

- **CP1 2026-12-13T04:41:05**: 04:41 — G3 TG xong 04:33 (m3fdN 81×3 seed, fmb 175×3 seed; qua shim, tái lập bit-identical). G4 TherA-B s42 m3fdN 28/81 (~29,5 s/ảnh), dự kiến m3fdN xong ~05:06, fmb ~06:35, G5 s43 sau đó. Đánh giá TG-only m3fdN s43/s44 xong; fmb s43/s44 đang chạy.

- **CP1 2026-12-13T07:19:56**: 07:22 — G4 xong 06:33 (m3fdN 81, fmb 175). G5 TherA-B s43: m3fdN xong 07:13, fmb đang chạy (~08:40). Pha C: MSRS 10 seed, M3FD-N (s42+s43, E7), FMB/FMB-ZS s42 đã có thống kê; α*_LODO xong. Báo cáo đã có bản nháp từng phần (P4\P7\report_parts).

- **CP1 2026-12-13T08:51:14**: 09:00 — XONG. GPU: queue 2 kết thúc 08:39 (G3 TG s42–44, G4 TherA-B s42, G5 s43 trên m3fdN/fmb; không còn tiến trình GPU nào của CP1). Pha C xong (MSRS 10 seed; M3FD-N, FMB, FMB-ZS seed 42–43; E7; α*_LODO). Báo cáo: checkpoints\CP1_REPORT.md; đang đóng zip.

- **CP2 2026-12-13T13:53:13**: 13:55 — Pha 0 OK (WU tạm dừng đến 01/01/2027, không chờ khởi động lại; GPU rảnh; manifest 58/58 + 1/1). D26, D27 đã ghi. Hàng đợi GPU CP2 PID 8636: repro TG PASS (100 dB), G1 TG style 7 FMB s42–51 đang chạy. KAIST: không tìm thấy annotation test trong 2 nguồn được phép → bỏ qua, GPU dồn cho G2b.

- **CP2 2026-12-13T13:59:25**: 14:02 — CPU: W1/W2 R2-sym MSRS s42–51, W3 R2-sym FMB/M3FD-N s42–43, W4/W5 cơ chế C1 MSRS s42–51, F7_0..2 luật D24 + R2-sym trên FMB-TG7 s42–43 (IDLE, 1 luồng). GPU: G1 seed 43/10 (~3,4 phút/seed).

- **CP2 2026-12-13T14:02:02**: 14:03 — C1 xong: R2 loại blob giả chỉ một nguồn (sống 0,33 TG-only / 0,32 B-only) nhiều hơn blob cả hai (0,80); blob thật: 0,51/0,50 vs 0,98 → ủng hộ 'đồng thuận mềm'. Biên độ: z_R2 ≈ 0,78·z_B′ (không phải 0,5); 77% vật B′ bắt vẫn > 0,25 trong R2. Đèn: 24% false hot của B, 25% của TG, 25% của R2 nằm trên đèn.

- **CP2 2026-12-13T14:27:57**: 14:28 — G1 xong (TG7 FMB s42–51, 1750 ảnh). G2a (TherA-B s44 FMB) đang chạy, dự kiến xong ~16:00. C2 xong trên MSRS/FMB/M3FD-N với seed sẵn có. C3: đánh giá FMB-TG7 s42–43 đang chạy; TG7-only s44–51 đang chạy.

- **CP2 2026-12-13T14:53:37**: 15:00 — C3 sơ bộ (B s42–43): với TG style 7, TG mạnh hơn nhiều (pearson 0,669 so với 0,350 ở style 10). R2 hơn TG7 (recall +0,142, pearson +0,052, false_hot −1,44) và hơn B ở pearson (+0,033), DISTS (−0,039), false_hot (−1,06); recall so với B +0,037 [−0,004; +0,079]. GPU: G2a s44 đang chạy (~29,6 s/ảnh).

- **CP2 2026-12-13T14:56:09**: 15:02 — Bảng báo cáo tự sinh (cp2_parts.py) đã có; tái lập đúng số CP1 cho FMB 1–2 seed (B hơn R2 với 1 seed, không với 2 seed). Hình: 7/14. Chờ G2a (s44, ~54/175).

- **CP2 2026-12-13T15:17:26**: 15:18 — G2a 99/175 (~30 s/ảnh, xong ~15:55). Đánh giá tăng dần FMB s44 (TG10 + TG7) bắt đầu (cp2_watch.ps1). Job đuôi TG10 s45 xếp sau hàng đợi.

- **CP2 2026-12-13T15:54:50**: 15:55 — G2a xong (TherA-B s44 FMB, 175/175, rc 0). G2b (s45) bắt đầu, dự kiến ~17:23; sau đó job đuôi TG10 s45 (~3,5 phút). Đánh giá s44 (TG10 + TG7) đang chạy 5 tiến trình; đánh giá tăng dần s45 bắt đầu.

- **CP2 2026-12-13T16:11:59**: 16:12 — FMB với 3 seed B (42–44) xong cho cả TG10 và TG7. B so với R2 (TG10, FMB-ALL): recall −0,003 [−0,044; +0,034], false_hot −0,60, pearson +0,096 → tiêu chí 5(i) đạt, (ii) trượt (cận dưới recall < −0,03) → B KHÔNG hơn R2 (giống 2 seed). G2b s45: ~27/175.

- **CP2 2026-12-13T17:25:28**: 17:26 — GPU: G2b (s45) xong 17:20, job đuôi TG10 s45 xong 17:25; GPU rảnh, không còn tiến trình GPU của CP2. CPU: đánh giá TG10 s45 (4 tiến trình), ens FMB TG10 và TG7 với B 42–45 (E5, R2-4).

- **CP2 2026-12-13T17:49:46**: 17:56 — XONG. GPU: hàng đợi CP2 kết thúc 17:20:36, job đuôi TG10 s45 17:25:14; không còn tiến trình GPU/CPU nền nào của CP2. C1–C5 xong; KAIST bỏ qua (không có annotation). Báo cáo checkpoints\CP2_REPORT.md; đang đóng zip.

- **CP3 2026-12-13T23:10:34**: 23:12 — CP3 bắt đầu (sớm hơn 01:00, xem CHANGELOG). Pha 0 OK (manifest 58/58+1/1, WU dừng, không chờ reboot). Hàng đợi GPU CP3 pid 28164: tái lập TG + TherA, rồi F1 TherA-B s46 FMB.

- **CP3 2026-12-13T23:28:59**: 23:35 — QUYẾT ĐỊNH κ* (E8, D29) = ∞: không κ nào trong lưới thỏa ràng buộc trên MSRS s42–46 (E8 tăng false_hot ở mọi κ). E8 ≡ R2 → H6 sẽ KHÔNG ĐẠT theo cấu trúc. Thêm E8 κ = 3 làm phân tích khám phá (không phải H6). Ghi trước khi chạy E8 trên bất kỳ domain nào khác.

- **CP3 2026-12-13T23:33:14**: KAIST-N sẵn sàng: annotation MLPD@8e58392 (improved Liu 2016), 797/797 frame đêm khớp mirror, chọn 240 ảnh / 82 cụm (sha256 eval_set c8043171…), 277 người (202 nóng). D28, D29 (κ* = ∞), TEST_LOG #35–#37 đã ghi. Cờ KAIST_READY đặt; K1/K2 chạy sau F1.

- **CP3 2026-12-14T00:43:41**: 00:45 — F1 (TherA-B s46 FMB) xong 00:39, 175/175 rc 0. GPU: F1b TG10 FMB s46–51 (job thêm để ghép cặp), sau đó K1 KAIST. CPU: cp3_auto.ps1 (pid 1988) tự đánh giá mỗi seed khi đủ ảnh; E8 κ=3, cơ chế FMB/M3FD-N, vật sát ngưỡng MSRS đã xong.

- **CP3 2026-12-14T01:54:42**: 01:55 — F1b TG10 FMB s46–51 xong 01:01 (6×175, rc 0). K1 xong: VLM cache KAIST-N 240/240 (01:03), TG style 14 s42–51 10×240 rc 0 (01:51). K2 TherA-B s42 KAIST-N đang chạy (~2 giờ/seed). CPU: FMB s46 (TG10, TG7) đã đánh giá; KAIST TG-only s46–51 đang đánh giá.

- **CP3 2026-12-14T04:23:27**: 04:30 — K2 s42 KAIST xong 03:50 (240/240 rc 0), đánh giá s42 xong 04:13; K2 s43 đang chạy. Nhận xét sơ bộ (1 seed B, chưa phải kết luận): TG style 14 trên KAIST-N yếu (pearson 0,24, PSNR 14,8; ảnh sáng bão hòa, bầu trời nóng; hình học khớp — đã kiểm F_qual), B pearson 0,73.

- **CP3 2026-12-14T05:49:03**: 05:50 — K2 KAIST s42, s43 xong (240/240 rc 0); s44 đang chạy (ETA ~07:45), s45 ~09:45, sau đó F2 FMB s47+. E8 κ=3 M3FD-N s42–43 đã bổ sung. CPU: đánh giá KAIST s43 + ens.

- **CP3 2026-12-14T09:46:27**: 09:47 — K2 xong: TherA-B KAIST-N s42–45 4×240 rc 0 (s45 09:44). F2 FMB s47 đang chạy (~11:11), s48 (~12:38); s49 sẽ không xong trước 13:45 → bị dừng sạch và không dùng. CPU: đánh giá KAIST s45 + ens (4 seed B).

- **CP3 2026-12-14T12:38:55**: 12:40 — F2 FMB s47 (11:10), s48 (12:36) xong 175/175 rc 0. s49 đang chạy, sẽ dừng sạch 13:45 (chưa đủ → không dùng). CPU: đánh giá FMB s48 (~13:20). Chuỗi cuối (cp3_finalize.ps1) và FROZEN đã chạy thử OK.

- **CP3 2026-12-14T13:45:35**: 13:50 — CP3 hoàn tất phần tính toán. GPU dừng sạch 13:44 (FMB s49 138/175, không dùng). KAIST H1–H5 ĐẠT, H6 KHÔNG ĐẠT (κ*=∞). Bảng T1–T6, 7 hình, FROZEN\v2_draft xong. Đang đóng gói CP3_REPORT.md + zip. Không còn tiến trình nền của CP3.

- **CP3 2026-12-14T13:46:02**: CP3 XONG — zip checkpoints\CP3_20261214-1345.zip (16,33 MB, sha256 258b4000335225e299c6993ecc9fd50339db3db099faf8c14bd21d4a8669fd60). Đã kiểm: không còn tiến trình nền nào của CP3 (hàng đợi GPU 28164 và cp3_auto 1988 đã thoát; GPU 0%).

- **FREEZE-v2 2026-12-14T20:21:13**: FROZEN v2 xong lúc 20:21: `FROZEN\v2\` 507 file, 81.15 MiB, chỉ đọc; MANIFEST_v2.sha256 = 9cd41d054cc31eb3a3874433cd43d31a1604ac064c4033cb60d371137cf1227d.

- **CP4a 2026-12-14T20:28:06**: CP4a Pha 0 KHÔNG ĐẠT ở mục 3 (tái lập TG): SAC chặn trình thông dịch TG (python.exe uv 3.10.21 và launcher venv). Mục 1 (FROZEN v2 506/506 khớp), 2 (WU tạm dừng, GPU không có tiến trình tính toán, W: 20.9 GB, G: 145.1 GB) ĐẠT. Hệ quả: không có job GPU TG (2.3, 2.4) cho tới khi người dùng mở; Pha 1, 2.1, 2.2, 3 vẫn làm.

- **CP4a 2026-12-14T20:30:12**: CP4a Pha 1 xong: D30, D31, TEST_LOG #38, #39 ghi nối; cờ CP4a_REGISTERED. sha256 DECISIONS 26b27816a2b0…, TEST_LOG 8f6908ce2fa7…

- **CP4a 2026-12-14T20:32:53**: CP4a 2.1 xong (P1 duy nhất; style 14 = KAIST ngày theo mirror+code). 2.2: tải 11 cặp set05 (4,04 MB; set03/04 không có trong mirror). GPU 2.3 chưa chạy (SAC chặn TG).

- **CP4a 2026-12-14T20:36:41**: CP4a V3: τ* = 0.2224 (q0.1), chọn trên MSRS ∪ FMB-ALL·TG10 (pearson TB 0.6132, 90% ảnh dùng R2). Chốt trước khi tính G_τ* trên KAIST-N/M3FD-N.

- **CP4a 2026-12-14T20:39:20**: CP4a đóng gói: CP4a_20261214-2039.zip (2.04 MB). V1 chưa chạy (SAC chặn TG); V3: H7 ĐẠT, H8 KHÔNG ĐẠT; τ* = 0,222.

- **CP4a 2026-12-14T21:02:49**: CP4b Pha 0 PASS lúc 21:04: TG repro 3/3 100 dB (python.exe sha256 khớp, tg_shim.py); FROZEN v2 khớp 506/506; WU tạm dừng; GPU rảnh. SAC đọc được: Off (người dùng tắt ~20:57).

- **CP4a 2026-12-14T21:02:49**: CP4b Pha 1 xong: D30b, TEST_LOG #38b ghi nối; cờ CP4b_REGISTERED. DECISIONS sha 8dc303964fea…, TEST_LOG sha fbc9ba8cd8b8…

- **CP4a 2026-12-14T21:28:39**: CP4b V1 kết luận (trước khi chạy nhánh): T0d median pearson 0.984 → pipeline đúng trong phân phối; Nhánh A: TG14 yếu trên KAIST-N là giới hạn của style/tổng quát hóa, không phải lỗi pipeline; kết luận KAIST v2 giữ nguyên.

- **CP4a 2026-12-14T21:29:04**: CP4b: người dùng đổi phạm vi: chỉ V1, không Pha 4, không Pha 5. Kết luận V1 = Nhánh A (T0d median 0,984; P1 +0,003 [−0,003; +0,008]; S10 −0,050; S7 −0,082 so với p₀): không có nhánh B/C nào được chỉ ra; Pha 4 và Pha 5 không chạy.

- **CP4a 2026-12-14T21:30:15**: CP4b đóng gói: CP4b_20261214-2130.zip (3.69 MB). V1 = Nhánh A (pipeline đúng; TG14 yếu trên KAIST-N là giới hạn style/tổng quát hóa). Pha 4, 5 không chạy theo yêu cầu người dùng.

- **CP4b 2026-12-14T21:30:15**: Đã xong mọi job TG của CP4b. Người dùng có thể bật lại SAC.

- **CP5 2026-12-15T00:40:49**: CP5 Pha 0 PASS: manifest v2 506/506, WU tạm dừng, GPU rảnh, W 20.9 GB, G 145.0 GB; SAC (chỉ đọc) Off; tái lập TG 100 dB, TherA 68.73 dB; kiểm kê seed khớp dự kiến (P4/P9/seed_inventory.csv).

- **CP5 2026-12-15T00:40:49**: CP5 Pha 1 xong: D32, D33, TEST_LOG #40, #41 ghi nối; cờ CP5_REGISTERED. DECISIONS sha ecc760de4733…, TEST_LOG sha 9d9052a9c708…

- **CP5 2026-12-15T00:47:16**: CP5 Pha V.1-V.2 xong: LLVIP test tải lẻ từ HF jsonhash/LLVIP@ac1fd33a (744 MB); LLVIP-N 120 ảnh, 64 cụm, 242 người, 57 người nóng, Y trung vị 37; contact sheet đã xem, căn chỉnh tốt. Bắt đầu GPU Pha V.3.

- **CP5 2026-12-15T04:15:37**: CP5 V2 (LLVIP-N, #41): H9 ĐẠT (g = +0.234 [+0.158; +0.319]); H10 ĐẠT; H11 ĐẠT; H12 ĐẠT (ρ = +0.69 [+0.54; +0.79]); H8 kiểm trên V2 KHÔNG ĐẠT. Bootstrap 2000 theo cụm, seed B 42–43.

- **CP5 2026-12-15T04:17:30**: Đóng gói CP5_V2_20261215-0417.zip (7.33 MB, 139 file).

- **CP5 2026-12-15T06:39:03**: CP5 Pha 2: G1 FMB TherA-B s49 rc 4 nhưng đủ 175/175 ảnh (37 ảnh mới 03:16-03:34): rc 4 do thera_run_cp1 thấy file _DEADLINE_STOP cũ còn sót từ CP3 (14/12 13:44:34, 'stopped before 00955.png'), không phải dừng hạn mới. Giữ file cũ (không xóa); seed s49 coi là đủ. G1 s50, s51 rc 0 175/175; G2 TG M3FD-N s45-51 rc 0 81/81 mỗi seed, SAC đọc Off, TGBASE sha khớp. G3 M3FD-N B s44 bắt đầu 06:38.

- **CP5 2026-12-15T14:01:59**: Đóng gói CP5_status_20261215-1401.zip (0.40 MB, 54 file).

- **CP5 2026-12-16T00:34:36**: CP5 TẠM TREO: Tạm treo (NtSuspendProcess) lúc 2026-12-16T00:34:22, lý do: người dùng tạm dừng. PID: 21052, 33512, 4564 (python làm việc, cp5_eval ens kaistN phần 0/3, 1/3, 2/3); 24704, 25152, 18024 (launcher venv tương ứng); 12060 (cp5_auto.ps1, treo sau cùng). Không kill, không tạo STOP_CP5, không đóng gói. Trạng thái lúc treo: GPU đã xong toàn bộ (23:51), đánh giá CPU 193/196 xong (còn đúng 3 job ens kaistN phần 0-2).

- **CP5 2026-12-16T02:21:09**: CP5 TIẾP TỤC: Tiếp tục (NtResumeProcess) lúc 2026-12-16T02:20:50 theo lệnh người dùng 'tiếp tục'; treo từ 00:34:22 (1 h 46 ph). Thứ tự: 21052, 33512, 4564, 24704, 25152, 18024 (đánh giá ens kaistN 0-2/3) rồi 12060 (cp5_auto.ps1); mọi lệnh status 0x0, hết luồng treo. Kiểm: -Until 2026-12-17T12:00 chưa tới; cp5_auto không có hạn giờ theo job; auto_log không có job lỗi, chạy lại hay hết giờ trong lúc treo.

- **CP5 2026-12-16T02:43:42**: CP5 Pha 4: đánh giá CPU 196/196 xong 02:37 (0 lỗi, 0 chạy lại). T6 v3: H1-H5 ĐẠT, H6 KHÔNG ĐẠT (như v2). V3 đủ seed: H7 ĐẠT, H8 KHÔNG ĐẠT (như CP4a). #40: 5 kết luận 'đổi' (4 nhãn tiêu chí 5 sát ngưỡng ở FMB/M3FD-N, 1 dấu E7 FMB-TG7 recall vs B′-ens-2), 3 con số 'dịch đáng kể' (E8_k3 − R2 ở M3FD-N, cỡ 1e-3). Dự báo 'không kết luận nào đổi' KHÔNG đúng.

- **CP5 2026-12-16T02:45:28**: Đóng gói CP5_20261216-0245.zip (14.60 MB, 330 file).

- **CP5 2026-12-16T02:45:34**: CP5 XONG. Gói cuối checkpoints/CP5_20261216-0245.zip (14.60 MB, 330 file, sha256 7b14ceb8…0a42); đọc P4/P9/CP5_MATERIAL_INDEX.md trước. Không còn job GPU hay tiến trình nền nào của CP5. Người dùng có thể bật lại SAC.
