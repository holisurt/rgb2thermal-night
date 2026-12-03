# Phase 6 — LoRA ablation và model cuối F / FV

- **Nguồn sự thật:** **`P6_FINAL_REPORT.md`**, `../docs/decisions/DECISIONS_P6.md` (D1–D19), `../docs/decisions/TEST_LOG_P6.md`.
- `runs/<run>/`: `config.json`, `train_log.csv`, `train_bands.csv`, `lora_norms.csv`, `val.csv`, `val_loss.csv`, `monitor.csv`, `select*.csv`, `best.json`. Checkpoint thì không có trong repo.
- `n152/<model>/eval_{full,clean}_{256,480}/`: per_image và summary trên test.
- `paired/`, `final/` (`main_table.csv`, `objects_final.csv`, `paired_main.csv`), `cpu/` (đánh giá theo vật thể, near-dup), `figures/` (SVG/PDF/PNG).
- `SESSION_P*_REPORT.md`: báo cáo từng phiên hàng đợi. `B0_DEFINITION.md`: vì sao B0 = S1 kéo dài.