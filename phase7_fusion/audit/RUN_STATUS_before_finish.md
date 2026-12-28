# RUN_STATUS (CP0+)

- T0: 2026-12-12 03:13:13 | hard deadline 08:13 | GPU stop 07:48 | zip 07:58
- Updated: 2026-12-12 05:19:07
- W: free 24.9 GB | G: free 145.2 GB
- Phase: A DONE; D1-D4 DONE (D5 = written proposal in CP0_REPORT s8); VERIFY_ANSWERS done; G3 TherA-B seeds running; phase E runner waiting for gate (>=2 new TherA-B seeds); CP0_REPORT draft written
- GPU: G3 TherA-B seed 44 on clean98 running; finished TherA seeds: 43 (updated 04:59)
- GPU progress ~85.2% of plan (TG 1368/1368 images = 100%; TherA-B 131 images, est. plan 392: s43 98/98, s44 33/98)
- Downloads: 2026-12-12T03:21:51 M3FD/M3FD_Detection.zip OK 6117900029 bytes || 2026-12-12T03:21:51 ALL DONE

## Errors / deviations



## Notes (decisions taken without the user)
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


## WARN 2026-12-12 14:07:24 CP0-finish step 0
- WARN Windows Update NOT paused (PauseUpdatesExpiryTime empty; ActiveHours 09-03 => 03:00-09:00 restart window). RebootRequired=False, RebootPending=False, PendingFileRename=False.
- CP0-finish STOPPED at step 0 per prompt; waiting for user. No GPU job started. (05:29 Windows Update restart; see checkpoints\recovery\RECOVERY_REPORT.md)


## CP0-finish (operational log)
- 05:29 Windows Update restarted the machine (KB5143579; see checkpoints\recovery\RECOVERY_REPORT.md). 14:08 user paused Windows Update (until 2027-01-01), WARN 14:07 resolved.
- CP0-finish started 2026-12-12 14:08; s44 resumed 14:09 with --skip-existing (audit\tools\g3_s44_resume_v2.ps1, launcher PID 29132, deadline 15:24). Pre-resume SHA256 of the 49 existing images: audit\s44_pre_resume_sha.csv
- FROZEN\v1\MANIFEST_v1.1.sha256 created (ledger v1.1 only, +R); old MANIFEST.sha256 re-checked 58/58

