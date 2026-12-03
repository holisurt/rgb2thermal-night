# Near-duplicate check: night152 RGB vs MSRS-train C1 RGB (1083 images: train_night + train_day + val30)

- pHash min Hamming: median 16, min 2, #<=4: 3, #<=8: 10
- best SSIM (gray 256, among 5 nearest by pHash): median 0.589, max 0.935, #>0.9: 2, #>0.8: 4, #>0.7: 25

| test | min Hamming | best SSIM | train match |
|---|---|---|---|
| 00686N | 4 | 0.935 | train_night/00687N |
| 00746N | 4 | 0.900 | train_night/00745N |
| 00894N | 2 | 0.850 | train_night/00895N |
| 00959N | 10 | 0.802 | train_night/00957N |
| 00862N | 12 | 0.798 | train_night/00861N |
| 00778N | 8 | 0.794 | train_night/00779N |
| 01028N | 10 | 0.794 | train_night/01029N |
| 00790N | 14 | 0.787 | train_night/00789N |
| 00955N | 10 | 0.771 | train_night/00958N |
| 00874N | 8 | 0.767 | train_night/00871N |