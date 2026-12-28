# FROZEN_LEDGER_v2_draft (BẢN NHÁP — Claude kiểm rồi mới đổi tên thành v2)

Tạo lúc 2026-12-14T13:45:00 bởi `P4\P7\tools\cp3_frozen.py`. Mọi số của T1–T6 dưới đây kèm file nguồn (bản sao trong `raw\`, cùng đường dẫn tương đối) và trường dữ liệu.

## T1_datasets.csv (7 dòng)

Nguồn: P4/P7/eval*/<dom>/s42*/per_object.csv (TG, gt_hot), levels.csv (seeds), checkpoints/power_MDE*.csv, data/KAIST_v2/power_MDE.csv

| # | khóa | trường | giá trị |
|---|---|---|---|
| T1.1 | MSRS · msrs | role | phát triển (development) |
| T1.1 | MSRS · msrs | n_images | 98 |
| T1.1 | MSRS · msrs | bootstrap_unit | ảnh |
| T1.1 | MSRS · msrs | n_units | 98 |
| T1.1 | MSRS · msrs | n_hot_person | 181 |
| T1.1 | MSRS · msrs | n_hot_vehicle | 34 |
| T1.1 | MSRS · msrs | n_hot_two_wheeler | 3 |
| T1.1 | MSRS · msrs | leak_status | TG: train gồm MSRS (val30 trong train; clean98 = MSRS test cùng phân bố). TherA-B: fine-tune trên MSRS train đêm; κ*, α chọn trên MSRS |
| T1.1 | MSRS · msrs | seeds_TG | 42 43 44 45 46 47 48 49 50 51 |
| T1.1 | MSRS · msrs | seeds_B | 42 43 44 45 46 47 48 49 50 51 |
| T1.1 | MSRS · msrs | n_seeds_TG | 10 |
| T1.1 | MSRS · msrs | n_seeds_B | 10 |
| T1.1 | MSRS · msrs | MDE_delta_recall_person (rho 0.082 / 0.2) | 0.096 |
| T1.2 | FMB-ALL · TG10 · fmb | role | mốc đã đăng ký D23 |
| T1.2 | FMB-ALL · TG10 · fmb | n_images | 175 |
| T1.2 | FMB-ALL · TG10 · fmb | bootstrap_unit | ảnh |
| T1.2 | FMB-ALL · TG10 · fmb | n_units | 175 |
| T1.2 | FMB-ALL · TG10 · fmb | n_hot_person | 219 |
| T1.2 | FMB-ALL · TG10 · fmb | n_hot_vehicle | 88 |
| T1.2 | FMB-ALL · TG10 · fmb | n_hot_two_wheeler | 0 |
| T1.2 | FMB-ALL · TG10 · fmb | leak_status | TG: FMB không thấy trong train đã biết; 27 khung trùng M3FD (có trong train TG và TherA gốc) → FMB-ZS loại các cụm trùng |
| T1.2 | FMB-ALL · TG10 · fmb | seeds_TG | 42 43 44 45 46 47 48 |
| T1.2 | FMB-ALL · TG10 · fmb | seeds_B | 42 43 44 45 46 47 48 |
| T1.2 | FMB-ALL · TG10 · fmb | n_seeds_TG | 7 |
| T1.2 | FMB-ALL · TG10 · fmb | n_seeds_B | 7 |
| T1.2 | FMB-ALL · TG10 · fmb | MDE_delta_recall_person (rho 0.082 / 0.2) | 0.099 / 0.119 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | role | mốc D23, tập con zero-shot |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_images | 146 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | bootstrap_unit | ảnh |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_units | 146 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_hot_person | 185 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_hot_vehicle | 65 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_hot_two_wheeler | 0 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | leak_status | như FMB, đã loại cụm trùng M3FD |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | seeds_TG | 42 43 44 45 46 47 48 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | seeds_B | 42 43 44 45 46 47 48 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_seeds_TG | 7 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | n_seeds_B | 7 |
| T1.3 | FMB-ZS · TG10 · fmb_ZS | MDE_delta_recall_person (rho 0.082 / 0.2) | n/a (tập con) |
| T1.4 | FMB-ALL · TG7 · fmb7 | role | độ nhạy D26 |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_images | 175 |
| T1.4 | FMB-ALL · TG7 · fmb7 | bootstrap_unit | ảnh |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_units | 175 |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_hot_person | 219 |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_hot_vehicle | 88 |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_hot_two_wheeler | 0 |
| T1.4 | FMB-ALL · TG7 · fmb7 | leak_status | như FMB |
| T1.4 | FMB-ALL · TG7 · fmb7 | seeds_TG | 42 43 44 45 46 47 48 49 50 51 |
| T1.4 | FMB-ALL · TG7 · fmb7 | seeds_B | 42 43 44 45 46 47 48 |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_seeds_TG | 10 |
| T1.4 | FMB-ALL · TG7 · fmb7 | n_seeds_B | 7 |
| T1.4 | FMB-ALL · TG7 · fmb7 | MDE_delta_recall_person (rho 0.082 / 0.2) | 0.099 / 0.119 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | role | độ nhạy D26, tập con zero-shot |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_images | 146 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | bootstrap_unit | ảnh |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_units | 146 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_hot_person | 185 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_hot_vehicle | 65 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_hot_two_wheeler | 0 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | leak_status | như FMB-ZS |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | seeds_TG | 42 43 44 45 46 47 48 49 50 51 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | seeds_B | 42 43 44 45 46 47 48 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_seeds_TG | 10 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | n_seeds_B | 7 |
| T1.5 | FMB-ZS · TG7 · fmb7_ZS | MDE_delta_recall_person (rho 0.082 / 0.2) | n/a (tập con) |
| T1.6 | M3FD-N · m3fdN | role | đối chứng rò rỉ |
| T1.6 | M3FD-N · m3fdN | n_images | 81 |
| T1.6 | M3FD-N · m3fdN | bootstrap_unit | cụm cảnh |
| T1.6 | M3FD-N · m3fdN | n_units | 34 |
| T1.6 | M3FD-N · m3fdN | n_hot_person | 196 |
| T1.6 | M3FD-N · m3fdN | n_hot_vehicle | 75 |
| T1.6 | M3FD-N · m3fdN | n_hot_two_wheeler | 6 |
| T1.6 | M3FD-N · m3fdN | leak_status | TG: M3FD trong train (pearson TG–GT 0,967); TherA gốc: M3FD trong MIRAGE_HD train → rò rỉ cả hai |
| T1.6 | M3FD-N · m3fdN | seeds_TG | 42 43 44 |
| T1.6 | M3FD-N · m3fdN | seeds_B | 42 43 |
| T1.6 | M3FD-N · m3fdN | n_seeds_TG | 3 |
| T1.6 | M3FD-N · m3fdN | n_seeds_B | 2 |
| T1.6 | M3FD-N · m3fdN | MDE_delta_recall_person (rho 0.082 / 0.2) | 0.118 / 0.151 |
| T1.7 | KAIST-N · kaistN | role | xác nhận D28 (chưa chạm) |
| T1.7 | KAIST-N · kaistN | n_images | 240 |
| T1.7 | KAIST-N · kaistN | bootstrap_unit | cụm 10 s |
| T1.7 | KAIST-N · kaistN | n_units | 82 |
| T1.7 | KAIST-N · kaistN | n_hot_person | 202 |
| T1.7 | KAIST-N · kaistN | n_hot_vehicle | 0 |
| T1.7 | KAIST-N · kaistN | n_hot_two_wheeler | 0 |
| T1.7 | KAIST-N · kaistN | leak_status | TG: kaist_train = set00–05, test set09–11 ngoài train (V19); TherA gốc: KAIST không có trong danh sách MIRAGE_HD của code, IR500K chưa kiểm |
| T1.7 | KAIST-N · kaistN | seeds_TG | 42 43 44 45 46 47 48 49 50 51 |
| T1.7 | KAIST-N · kaistN | seeds_B | 42 43 44 45 |
| T1.7 | KAIST-N · kaistN | n_seeds_TG | 10 |
| T1.7 | KAIST-N · kaistN | n_seeds_B | 4 |
| T1.7 | KAIST-N · kaistN | MDE_delta_recall_person (rho 0.082 / 0.2) | 0.105 / 0.127 |

## T2_main.csv (385 dòng)

Nguồn: P4/P7/stats_cp3/<tag>/per_seed.csv (mean, sd: trung bình / độ lệch chuẩn qua seed của value) + levels.csv (level, ci_lo, ci_hi)

| # | khóa | trường | giá trị |
|---|---|---|---|
| T2.1 | MSRS · msrs · TG · recall_person | n_seeds | 10 |
| T2.1 | MSRS · msrs · TG · recall_person | mean | 0.48563535911602207 |
| T2.1 | MSRS · msrs · TG · recall_person | sd | 0.015286560566811897 |
| T2.1 | MSRS · msrs · TG · recall_person | level_seedavg | 0.4856353591160221 |
| T2.1 | MSRS · msrs · TG · recall_person | ci_lo | 0.42864782849158767 |
| T2.1 | MSRS · msrs · TG · recall_person | ci_hi | 0.545807123655914 |
| T2.1 | MSRS · msrs · TG · recall_person | n_units | 75 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | n_seeds | 10 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | mean | 0.6294117647058823 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | sd | 0.03970285633591488 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | level_seedavg | 0.6294117647058824 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | ci_lo | 0.4878787878787879 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | ci_hi | 0.7545454545454546 |
| T2.2 | MSRS · msrs · TG · recall_vehicle | n_units | 28 |
| T2.3 | MSRS · msrs · TG · pearson | n_seeds | 10 |
| T2.3 | MSRS · msrs · TG · pearson | mean | 0.549154281686645 |
| T2.3 | MSRS · msrs · TG · pearson | sd | 0.003223060995519907 |
| T2.3 | MSRS · msrs · TG · pearson | level_seedavg | 0.5491542816866453 |
| T2.3 | MSRS · msrs · TG · pearson | ci_lo | 0.5155317035517708 |
| T2.3 | MSRS · msrs · TG · pearson | ci_hi | 0.5812887676707326 |
| T2.3 | MSRS · msrs · TG · pearson | n_units | 98 |
| T2.4 | MSRS · msrs · TG · dists | n_seeds | 10 |
| T2.4 | MSRS · msrs · TG · dists | mean | 0.2013247090334795 |
| T2.4 | MSRS · msrs · TG · dists | sd | 0.0009548848819904862 |
| T2.4 | MSRS · msrs · TG · dists | level_seedavg | 0.2013247090334795 |
| T2.4 | MSRS · msrs · TG · dists | ci_lo | 0.19418296939864452 |
| T2.4 | MSRS · msrs · TG · dists | ci_hi | 0.20920387096246898 |
| T2.4 | MSRS · msrs · TG · dists | n_units | 98 |
| T2.5 | MSRS · msrs · TG · lpips | n_seeds | 10 |
| T2.5 | MSRS · msrs · TG · lpips | mean | 0.24648737119776865 |
| T2.5 | MSRS · msrs · TG · lpips | sd | 0.0010544702290103429 |
| T2.5 | MSRS · msrs · TG · lpips | level_seedavg | 0.2464873711977686 |
| T2.5 | MSRS · msrs · TG · lpips | ci_lo | 0.23385009167411802 |
| T2.5 | MSRS · msrs · TG · lpips | ci_hi | 0.2586355738166948 |
| T2.5 | MSRS · msrs · TG · lpips | n_units | 98 |
| T2.6 | MSRS · msrs · TG · psnr | n_seeds | 10 |
| T2.6 | MSRS · msrs · TG · psnr | mean | 25.865706899804458 |
| T2.6 | MSRS · msrs · TG · psnr | sd | 0.03540096796612599 |
| T2.6 | MSRS · msrs · TG · psnr | level_seedavg | 25.86570689980445 |
| T2.6 | MSRS · msrs · TG · psnr | ci_lo | 25.184081238627606 |
| T2.6 | MSRS · msrs · TG · psnr | ci_hi | 26.543481268175565 |
| T2.6 | MSRS · msrs · TG · psnr | n_units | 98 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | n_seeds | 10 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | mean | 3.2071428571428577 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | sd | 0.17061476741942785 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | level_seedavg | 3.2071428571428573 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | ci_lo | 2.9030102040816326 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | ci_hi | 3.5306377551020396 |
| T2.7 | MSRS · msrs · TG · false_hot_per_img | n_units | 98 |
| T2.8 | MSRS · msrs · TG · hot_precision | n_seeds | 10 |
| T2.8 | MSRS · msrs · TG · hot_precision | mean | 0.6223383174667767 |
| T2.8 | MSRS · msrs · TG · hot_precision | sd | 0.015587193289393113 |
| T2.8 | MSRS · msrs · TG · hot_precision | level_seedavg | 0.6223383174667767 |
| T2.8 | MSRS · msrs · TG · hot_precision | ci_lo | 0.5891927070805756 |
| T2.8 | MSRS · msrs · TG · hot_precision | ci_hi | 0.6552751702072857 |
| T2.8 | MSRS · msrs · TG · hot_precision | n_units | 98 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | n_seeds | 10 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | mean | 0.6104972375690607 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | sd | 0.016316800319216694 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | level_seedavg | 0.6104972375690608 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | ci_lo | 0.5579796380090498 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | ci_hi | 0.6637469033856316 |
| T2.9 | MSRS · msrs · B (TherA-B) · recall_person | n_units | 75 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | n_seeds | 10 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | mean | 0.6794117647058824 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | sd | 0.03236779219454741 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | level_seedavg | 0.6794117647058823 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | ci_lo | 0.5548190932868353 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | ci_hi | 0.8000694444444441 |
| T2.10 | MSRS · msrs · B (TherA-B) · recall_vehicle | n_units | 28 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | n_seeds | 10 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | mean | 0.46638806653522896 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | sd | 0.0025000087847402166 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | level_seedavg | 0.466388066535229 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | ci_lo | 0.43670211484633464 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | ci_hi | 0.49632349994126496 |
| T2.11 | MSRS · msrs · B (TherA-B) · pearson | n_units | 98 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | n_seeds | 10 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | mean | 0.22397218693275844 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | sd | 0.0005843757324479571 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | level_seedavg | 0.2239721869327584 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | ci_lo | 0.21852849525608578 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | ci_hi | 0.22960573983739835 |
| T2.12 | MSRS · msrs · B (TherA-B) · dists | n_units | 98 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | n_seeds | 10 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | mean | 0.291537741754128 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | sd | 0.0014014329535827958 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | level_seedavg | 0.291537741754128 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | ci_lo | 0.28228853543536087 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | ci_hi | 0.3007219329974329 |
| T2.13 | MSRS · msrs · B (TherA-B) · lpips | n_units | 98 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | n_seeds | 10 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | mean | 23.816978070199003 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | sd | 0.05519511130350104 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | level_seedavg | 23.816978070199003 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | ci_lo | 23.257125591021595 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | ci_hi | 24.340968758852252 |
| T2.14 | MSRS · msrs · B (TherA-B) · psnr | n_units | 98 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | n_seeds | 10 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | mean | 5.356122448979592 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | sd | 0.188550150461902 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | level_seedavg | 5.356122448979591 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | ci_lo | 4.821377551020408 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | ci_hi | 5.879642857142858 |
| T2.15 | MSRS · msrs · B (TherA-B) · false_hot_per_img | n_units | 98 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | n_seeds | 10 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | mean | 0.5857870792655943 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | sd | 0.01728688670033717 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | level_seedavg | 0.5857870792655943 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | ci_lo | 0.5563720390168548 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | ci_hi | 0.616390924828379 |
| T2.16 | MSRS · msrs · B (TherA-B) · hot_precision | n_units | 98 |
| T2.17 | MSRS · msrs · R2 · recall_person | n_seeds | 10 |
| T2.17 | MSRS · msrs · R2 · recall_person | mean | 0.6524861878453038 |
| T2.17 | MSRS · msrs · R2 · recall_person | sd | 0.025577982402160828 |
| T2.17 | MSRS · msrs · R2 · recall_person | level_seedavg | 0.6524861878453039 |
| T2.17 | MSRS · msrs · R2 · recall_person | ci_lo | 0.6 |
| T2.17 | MSRS · msrs · R2 · recall_person | ci_hi | 0.7069406707549662 |
| T2.17 | MSRS · msrs · R2 · recall_person | n_units | 75 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | n_seeds | 10 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | mean | 0.7705882352941176 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | sd | 0.030376339970254216 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | level_seedavg | 0.7705882352941176 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | ci_lo | 0.6451260080645161 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | ci_hi | 0.8763364661654135 |
| T2.18 | MSRS · msrs · R2 · recall_vehicle | n_units | 28 |
| T2.19 | MSRS · msrs · R2 · pearson | n_seeds | 10 |
| T2.19 | MSRS · msrs · R2 · pearson | mean | 0.5986471948248087 |
| T2.19 | MSRS · msrs · R2 · pearson | sd | 0.002202712744948522 |
| T2.19 | MSRS · msrs · R2 · pearson | level_seedavg | 0.5986471948248087 |
| T2.19 | MSRS · msrs · R2 · pearson | ci_lo | 0.5694252497381812 |
| T2.19 | MSRS · msrs · R2 · pearson | ci_hi | 0.6264241680355044 |
| T2.19 | MSRS · msrs · R2 · pearson | n_units | 98 |
| T2.20 | MSRS · msrs · R2 · dists | n_seeds | 10 |
| T2.20 | MSRS · msrs · R2 · dists | mean | 0.2042828555009803 |
| T2.20 | MSRS · msrs · R2 · dists | sd | 0.0012649523066674453 |
| T2.20 | MSRS · msrs · R2 · dists | level_seedavg | 0.20428285550098027 |
| T2.20 | MSRS · msrs · R2 · dists | ci_lo | 0.19779732746129133 |
| T2.20 | MSRS · msrs · R2 · dists | ci_hi | 0.21180946052378535 |
| T2.20 | MSRS · msrs · R2 · dists | n_units | 98 |
| T2.21 | MSRS · msrs · R2 · lpips | n_seeds | 10 |
| T2.21 | MSRS · msrs · R2 · lpips | mean | 0.24378838212210305 |
| T2.21 | MSRS · msrs · R2 · lpips | sd | 0.0012061920157709616 |
| T2.21 | MSRS · msrs · R2 · lpips | level_seedavg | 0.24378838212210305 |
| T2.21 | MSRS · msrs · R2 · lpips | ci_lo | 0.23275192054748842 |
| T2.21 | MSRS · msrs · R2 · lpips | ci_hi | 0.25539544546520526 |
| T2.21 | MSRS · msrs · R2 · lpips | n_units | 98 |
| T2.22 | MSRS · msrs · R2 · psnr | n_seeds | 10 |
| T2.22 | MSRS · msrs · R2 · psnr | mean | 26.65815818342628 |
| T2.22 | MSRS · msrs · R2 · psnr | sd | 0.0386104300184491 |
| T2.22 | MSRS · msrs · R2 · psnr | level_seedavg | 26.658158183426274 |
| T2.22 | MSRS · msrs · R2 · psnr | ci_lo | 25.969774166478867 |
| T2.22 | MSRS · msrs · R2 · psnr | ci_hi | 27.33807644045252 |
| T2.22 | MSRS · msrs · R2 · psnr | n_units | 98 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | n_seeds | 10 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | mean | 3.510204081632653 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | sd | 0.11504445255297789 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | level_seedavg | 3.510204081632653 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | ci_lo | 3.099948979591837 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | ci_hi | 3.9530612244897965 |
| T2.23 | MSRS · msrs · R2 · false_hot_per_img | n_units | 98 |
| T2.24 | MSRS · msrs · R2 · hot_precision | n_seeds | 10 |
| T2.24 | MSRS · msrs · R2 · hot_precision | mean | 0.6782924542654751 |
| T2.24 | MSRS · msrs · R2 · hot_precision | sd | 0.013116230124974704 |
| T2.24 | MSRS · msrs · R2 · hot_precision | level_seedavg | 0.6782924542654751 |
| T2.24 | MSRS · msrs · R2 · hot_precision | ci_lo | 0.6468999132215717 |
| T2.24 | MSRS · msrs · R2 · hot_precision | ci_hi | 0.7091665271993045 |
| T2.24 | MSRS · msrs · R2 · hot_precision | n_units | 98 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | n_seeds | 10 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | mean | 0.6541436464088397 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | sd | 0.025808984222990567 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | level_seedavg | 0.6541436464088397 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | ci_lo | 0.6015677222717812 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | ci_hi | 0.708385773906732 |
| T2.25 | MSRS · msrs · R2-sym (khám phá) · recall_person | n_units | 75 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | n_seeds | 10 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | mean | 0.7705882352941176 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | sd | 0.030376339970254216 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | level_seedavg | 0.7705882352941176 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | ci_lo | 0.6451260080645161 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | ci_hi | 0.8763364661654135 |
| T2.26 | MSRS · msrs · R2-sym (khám phá) · recall_vehicle | n_units | 28 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | n_seeds | 10 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | mean | 0.5986803166143193 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | sd | 0.0021943168983690315 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | level_seedavg | 0.5986803166143193 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | ci_lo | 0.5694805157717164 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | ci_hi | 0.6264889379889187 |
| T2.27 | MSRS · msrs · R2-sym (khám phá) · pearson | n_units | 98 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | n_seeds | 10 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | mean | 0.19479216696048268 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | sd | 0.0006232480644282243 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | level_seedavg | 0.19479216696048268 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | ci_lo | 0.18926920536829503 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | ci_hi | 0.20155915390472018 |
| T2.28 | MSRS · msrs · R2-sym (khám phá) · dists | n_units | 98 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | n_seeds | 10 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | mean | 0.24031568306441212 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | sd | 0.001048584445250324 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | level_seedavg | 0.24031568306441206 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | ci_lo | 0.23014242077626434 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | ci_hi | 0.2511241262178031 |
| T2.29 | MSRS · msrs · R2-sym (khám phá) · lpips | n_units | 98 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | n_seeds | 10 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | mean | 26.327970759181834 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | sd | 0.03383909600292561 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | level_seedavg | 26.327970759181834 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | ci_lo | 25.68275286046258 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | ci_hi | 26.955143115249882 |
| T2.30 | MSRS · msrs · R2-sym (khám phá) · psnr | n_units | 98 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | n_seeds | 10 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | mean | 3.5081632653061225 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | sd | 0.12062128032272923 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 3.508163265306122 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | ci_lo | 3.0999744897959185 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | ci_hi | 3.951020408163265 |
| T2.31 | MSRS · msrs · R2-sym (khám phá) · false_hot_per_img | n_units | 98 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | n_seeds | 10 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | mean | 0.6775660063655656 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | sd | 0.013506327738099113 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | level_seedavg | 0.6775660063655655 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | ci_lo | 0.6461743309761906 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | ci_hi | 0.7087792354719461 |
| T2.32 | MSRS · msrs · R2-sym (khám phá) · hot_precision | n_units | 98 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | n_seeds | 10 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | mean | 0.6386740331491713 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | sd | 0.021350094653686102 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | level_seedavg | 0.6386740331491713 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | ci_lo | 0.5859646658781786 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | ci_hi | 0.6934598214285713 |
| T2.33 | MSRS · msrs · E2c-R2 · recall_person | n_units | 75 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | n_seeds | 10 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | mean | 0.7676470588235293 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | sd | 0.0257527951697327 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | level_seedavg | 0.7676470588235293 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | ci_lo | 0.6366590909090909 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | ci_hi | 0.8762142857142857 |
| T2.34 | MSRS · msrs · E2c-R2 · recall_vehicle | n_units | 28 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | n_seeds | 10 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | mean | 0.5875604298636129 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | sd | 0.002242009283172735 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | level_seedavg | 0.587560429863613 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | ci_lo | 0.5586541968814731 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | ci_hi | 0.6161428441819733 |
| T2.35 | MSRS · msrs · E2c-R2 · pearson | n_units | 98 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | n_seeds | 10 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | mean | 0.20298817559164398 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | sd | 0.0011966677811584155 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | level_seedavg | 0.20298817559164403 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | ci_lo | 0.19676993183335478 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | ci_hi | 0.21041816014112258 |
| T2.36 | MSRS · msrs · E2c-R2 · dists | n_units | 98 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | n_seeds | 10 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | mean | 0.24682902955279057 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | sd | 0.0011231996979784444 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | level_seedavg | 0.2468290295527906 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | ci_lo | 0.23601895933552666 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | ci_hi | 0.2583614388830503 |
| T2.37 | MSRS · msrs · E2c-R2 · lpips | n_units | 98 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | n_seeds | 10 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | mean | 26.49768682553057 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | sd | 0.03746783795248416 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | level_seedavg | 26.49768682553058 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | ci_lo | 25.814943598012423 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | ci_hi | 27.16324632897112 |
| T2.38 | MSRS · msrs · E2c-R2 · psnr | n_units | 98 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | n_seeds | 10 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | mean | 4.190816326530612 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | sd | 0.15742457887263644 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | level_seedavg | 4.190816326530612 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | ci_lo | 3.718341836734694 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | ci_hi | 4.675586734693877 |
| T2.39 | MSRS · msrs · E2c-R2 · false_hot_per_img | n_units | 98 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | n_seeds | 10 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | mean | 0.6556548718838222 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | sd | 0.010934586066691013 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | level_seedavg | 0.6556548718838223 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | ci_lo | 0.6245051004514899 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | ci_hi | 0.6858623156009604 |
| T2.40 | MSRS · msrs · E2c-R2 · hot_precision | n_units | 98 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 10 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.6524861878453038 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.025577982402160828 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.6524861878453039 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.6 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.7069406707549662 |
| T2.41 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 75 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_seeds | 10 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | mean | 0.7705882352941176 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | sd | 0.030376339970254216 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | level_seedavg | 0.7705882352941176 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_lo | 0.6451260080645161 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_hi | 0.8763364661654135 |
| T2.42 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_units | 28 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 10 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.5986471948248087 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | sd | 0.002202712744948522 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.5986471948248087 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.5694252497381812 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.6264241680355044 |
| T2.43 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · pearson | n_units | 98 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 10 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | mean | 0.2042828555009803 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | sd | 0.0012649523066674453 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.20428285550098027 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.19779732746129133 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.21180946052378535 |
| T2.44 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · dists | n_units | 98 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 10 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.24378838212210305 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.0012061920157709616 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.24378838212210305 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.23275192054748842 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.25539544546520526 |
| T2.45 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · lpips | n_units | 98 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 10 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | mean | 26.65815818342628 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.0386104300184491 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 26.658158183426274 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 25.969774166478867 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 27.33807644045252 |
| T2.46 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · psnr | n_units | 98 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 10 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 3.510204081632653 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.11504445255297789 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 3.510204081632653 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 3.099948979591837 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 3.9530612244897965 |
| T2.47 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 98 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 10 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.6782924542654751 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.013116230124974704 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.6782924542654751 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.6468999132215717 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.7091665271993045 |
| T2.48 | MSRS · msrs · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 98 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | n_seeds | 10 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | mean | 0.6563535911602211 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | sd | 0.024264705844568118 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.6563535911602209 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.6033466904559945 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.710062351200795 |
| T2.49 | MSRS · msrs · E8 κ=3 (khám phá) · recall_person | n_units | 75 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | n_seeds | 10 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | mean | 0.7676470588235295 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | sd | 0.04030353880606754 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | level_seedavg | 0.7676470588235293 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | ci_lo | 0.6387096774193549 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | ci_hi | 0.875032894736842 |
| T2.50 | MSRS · msrs · E8 κ=3 (khám phá) · recall_vehicle | n_units | 28 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | n_seeds | 10 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | mean | 0.5972158836362182 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | sd | 0.002302270977744001 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.5972158836362181 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | ci_lo | 0.568322570307278 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | ci_hi | 0.6250378405459124 |
| T2.51 | MSRS · msrs · E8 κ=3 (khám phá) · pearson | n_units | 98 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | n_seeds | 10 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | mean | 0.20419634130536296 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | sd | 0.0012609447287037774 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | level_seedavg | 0.20419634130536293 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | ci_lo | 0.19771933617640514 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | ci_hi | 0.21171863503754135 |
| T2.52 | MSRS · msrs · E8 κ=3 (khám phá) · dists | n_units | 98 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | n_seeds | 10 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | mean | 0.24468240991842993 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | sd | 0.0013260023952654577 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.2446824099184299 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | ci_lo | 0.23370398007675397 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | ci_hi | 0.2563233715698731 |
| T2.53 | MSRS · msrs · E8 κ=3 (khám phá) · lpips | n_units | 98 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | n_seeds | 10 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | mean | 26.63694834811808 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | sd | 0.041112425972517436 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | level_seedavg | 26.63694834811807 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | ci_lo | 25.948561619623256 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | ci_hi | 27.318222705195012 |
| T2.54 | MSRS · msrs · E8 κ=3 (khám phá) · psnr | n_units | 98 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 10 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | mean | 3.602040816326531 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.11157292154324305 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 3.6020408163265305 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 3.191811224489796 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 4.041862244897959 |
| T2.55 | MSRS · msrs · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 98 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | n_seeds | 10 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | mean | 0.6755101913129729 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | sd | 0.010308984660578363 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.675510191312973 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.6445637828937155 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.7064104135469583 |
| T2.56 | MSRS · msrs · E8 κ=3 (khám phá) · hot_precision | n_units | 98 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | n_seeds | 7 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | mean | 0.29549902152641877 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | sd | 0.022939511885023585 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | level_seedavg | 0.2954990215264188 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | ci_lo | 0.24303803339517627 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | ci_hi | 0.3480938009006419 |
| T2.57 | FMB-ALL · TG10 · fmb · TG · recall_person | n_units | 105 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | n_seeds | 7 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | mean | 0.16071428571428573 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | sd | 0.031071162813756693 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | level_seedavg | 0.1607142857142857 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | ci_lo | 0.11001326259946949 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | ci_hi | 0.21284291685693196 |
| T2.58 | FMB-ALL · TG10 · fmb · TG · recall_vehicle | n_units | 55 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | n_seeds | 7 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | mean | 0.34808262384317423 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | sd | 0.0021224684225308594 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | level_seedavg | 0.34808262384317423 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | ci_lo | 0.3111412717128881 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | ci_hi | 0.38553577219863555 |
| T2.59 | FMB-ALL · TG10 · fmb · TG · pearson | n_units | 175 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | n_seeds | 7 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | mean | 0.3591950911405135 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | sd | 0.00031533155737182797 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | level_seedavg | 0.35919509114051346 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | ci_lo | 0.3543861009466405 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | ci_hi | 0.3639259317322653 |
| T2.60 | FMB-ALL · TG10 · fmb · TG · dists | n_units | 175 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | n_seeds | 7 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | mean | 0.4934678082806723 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | sd | 0.0003953569310654695 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | level_seedavg | 0.4934678082806723 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | ci_lo | 0.4826695834556404 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | ci_hi | 0.5046844530069099 |
| T2.61 | FMB-ALL · TG10 · fmb · TG · lpips | n_units | 175 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | n_seeds | 7 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | mean | 11.324566855313615 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | sd | 0.013112116539078907 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | level_seedavg | 11.324566855313613 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | ci_lo | 11.08022958160469 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | ci_hi | 11.605792536235855 |
| T2.62 | FMB-ALL · TG10 · fmb · TG · psnr | n_units | 175 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | n_seeds | 7 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | mean | 5.260044642857143 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | sd | 0.20879088519990407 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | level_seedavg | 5.260044642857142 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | ci_lo | 4.795703125 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | ci_hi | 5.752232142857142 |
| T2.63 | FMB-ALL · TG10 · fmb · TG · false_hot_per_img | n_units | 128 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | n_seeds | 7 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | mean | 0.34433547315540836 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | sd | 0.018374277775888077 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | level_seedavg | 0.34090946700721164 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | ci_lo | 0.30962394924603454 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | ci_hi | 0.3708189405468673 |
| T2.64 | FMB-ALL · TG10 · fmb · TG · hot_precision | n_units | 126 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | n_seeds | 7 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | mean | 0.48467058056099155 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | sd | 0.01737332842395146 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | level_seedavg | 0.4846705805609915 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | ci_lo | 0.4042034396000495 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | ci_hi | 0.5568419837636105 |
| T2.65 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_person | n_units | 105 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | n_seeds | 7 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | mean | 0.375 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | sd | 0.018556740475630138 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | level_seedavg | 0.375 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | ci_lo | 0.2699793233082707 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | ci_hi | 0.4877106559502202 |
| T2.66 | FMB-ALL · TG10 · fmb · B (TherA-B) · recall_vehicle | n_units | 55 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | n_seeds | 7 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | mean | 0.6870989562474937 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | sd | 0.004392310243646562 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | level_seedavg | 0.6870989562474938 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | ci_lo | 0.6559048144438487 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | ci_hi | 0.7147395546843359 |
| T2.67 | FMB-ALL · TG10 · fmb · B (TherA-B) · pearson | n_units | 175 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | n_seeds | 7 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | mean | 0.2543659820362013 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | sd | 0.0009582103908235079 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | level_seedavg | 0.2543659820362013 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | ci_lo | 0.24855274715350598 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | ci_hi | 0.26044034030607766 |
| T2.68 | FMB-ALL · TG10 · fmb · B (TherA-B) · dists | n_units | 175 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | n_seeds | 7 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | mean | 0.33309716435111303 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | sd | 0.000996854297144679 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | level_seedavg | 0.333097164351113 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | ci_lo | 0.3243927874200198 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | ci_hi | 0.3419916539849068 |
| T2.69 | FMB-ALL · TG10 · fmb · B (TherA-B) · lpips | n_units | 175 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | n_seeds | 7 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | mean | 17.65183549455523 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | sd | 0.05132270932568557 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | level_seedavg | 17.65183549455523 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | ci_lo | 17.30386935744364 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | ci_hi | 18.021148537667337 |
| T2.70 | FMB-ALL · TG10 · fmb · B (TherA-B) · psnr | n_units | 175 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | n_seeds | 7 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | mean | 2.7857142857142856 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | sd | 0.10739058662302807 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | level_seedavg | 2.7857142857142856 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | ci_lo | 2.3972098214285715 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | ci_hi | 3.1852957589285715 |
| T2.71 | FMB-ALL · TG10 · fmb · B (TherA-B) · false_hot_per_img | n_units | 128 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | n_seeds | 7 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | mean | 0.5064478590887626 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | sd | 0.023893231123749536 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | level_seedavg | 0.5096814886644121 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | ci_lo | 0.46580563384064944 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | ci_hi | 0.5543449583619723 |
| T2.72 | FMB-ALL · TG10 · fmb · B (TherA-B) · hot_precision | n_units | 109 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | n_seeds | 7 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | mean | 0.48336594911937375 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | sd | 0.020996056020131888 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | level_seedavg | 0.4833659491193738 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | ci_lo | 0.41070328993666433 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | ci_hi | 0.5516870450027803 |
| T2.73 | FMB-ALL · TG10 · fmb · R2 · recall_person | n_units | 105 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | n_seeds | 7 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | mean | 0.3116883116883117 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | sd | 0.02849014411490948 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | level_seedavg | 0.3116883116883117 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | ci_lo | 0.2175910545096591 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | ci_hi | 0.4020331627146864 |
| T2.74 | FMB-ALL · TG10 · fmb · R2 · recall_vehicle | n_units | 55 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | n_seeds | 7 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | mean | 0.5908383438128899 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | sd | 0.003717509569177018 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | level_seedavg | 0.5908383438128898 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | ci_lo | 0.5629219103319784 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | ci_hi | 0.6176352132075335 |
| T2.75 | FMB-ALL · TG10 · fmb · R2 · pearson | n_units | 175 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | n_seeds | 7 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | mean | 0.342458091609332 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | sd | 0.0004856748348242027 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | level_seedavg | 0.34245809160933205 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | ci_lo | 0.33648676063941446 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | ci_hi | 0.3482167340261596 |
| T2.76 | FMB-ALL · TG10 · fmb · R2 · dists | n_units | 175 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | n_seeds | 7 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | mean | 0.46624520403998243 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | sd | 0.0009276794792431527 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | level_seedavg | 0.4662452040399823 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | ci_lo | 0.4543416075779467 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | ci_hi | 0.4782944284282169 |
| T2.77 | FMB-ALL · TG10 · fmb · R2 · lpips | n_units | 175 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | n_seeds | 7 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | mean | 11.560895569143572 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | sd | 0.015472365796324473 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | level_seedavg | 11.560895569143572 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | ci_lo | 11.309279640969091 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | ci_hi | 11.838327354858386 |
| T2.78 | FMB-ALL · TG10 · fmb · R2 · psnr | n_units | 175 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | n_seeds | 7 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | mean | 3.291294642857143 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | sd | 0.05592249233367128 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | level_seedavg | 3.2912946428571432 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | ci_lo | 2.9720982142857144 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | ci_hi | 3.6350446428571432 |
| T2.79 | FMB-ALL · TG10 · fmb · R2 · false_hot_per_img | n_units | 128 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | n_seeds | 7 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | mean | 0.41042878725877696 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | sd | 0.009559354956407072 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | level_seedavg | 0.4047380033827891 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | ci_lo | 0.3653449448534429 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | ci_hi | 0.44254764579223876 |
| T2.80 | FMB-ALL · TG10 · fmb · R2 · hot_precision | n_units | 122 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | n_seeds | 7 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | mean | 0.4846705805609915 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | sd | 0.019803629178627935 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | level_seedavg | 0.48467058056099155 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | ci_lo | 0.4111176116016027 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | ci_hi | 0.5534971692482903 |
| T2.81 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_person | n_units | 105 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | mean | 0.3116883116883117 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | sd | 0.02849014411490948 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | level_seedavg | 0.3116883116883117 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | ci_lo | 0.2175910545096591 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | ci_hi | 0.4020331627146864 |
| T2.82 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · recall_vehicle | n_units | 55 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | n_seeds | 7 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | mean | 0.594083608430701 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | sd | 0.003663621665055184 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | level_seedavg | 0.594083608430701 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | ci_lo | 0.5657003392016168 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | ci_hi | 0.6211552981732955 |
| T2.83 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · pearson | n_units | 175 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | n_seeds | 7 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | mean | 0.26206257353023604 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | sd | 0.00045997114169436153 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | level_seedavg | 0.26206257353023604 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | ci_lo | 0.25760918004415473 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | ci_hi | 0.26675585013141434 |
| T2.84 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · dists | n_units | 175 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | n_seeds | 7 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | mean | 0.36391257233765667 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | sd | 0.0008086192518479058 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | level_seedavg | 0.3639125723376566 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | ci_lo | 0.3544040553922556 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | ci_hi | 0.37347679595497185 |
| T2.85 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · lpips | n_units | 175 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | n_seeds | 7 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | mean | 14.818284984680973 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | sd | 0.030465436965882584 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | level_seedavg | 14.818284984680977 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | ci_lo | 14.52143530128787 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | ci_hi | 15.147127930667665 |
| T2.86 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · psnr | n_units | 175 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | mean | 3.236607142857143 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | sd | 0.09350165519288695 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 3.236607142857143 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | ci_lo | 2.924051339285714 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | ci_hi | 3.5825892857142856 |
| T2.87 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · false_hot_per_img | n_units | 128 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | n_seeds | 7 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | mean | 0.4076312226457116 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | sd | 0.006294831346362161 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | level_seedavg | 0.4013292759708733 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | ci_lo | 0.3613118057691117 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | ci_hi | 0.43926261905709263 |
| T2.88 | FMB-ALL · TG10 · fmb · R2-sym (khám phá) · hot_precision | n_units | 122 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | n_seeds | 7 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | mean | 0.48336594911937375 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | sd | 0.0218079074046325 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | level_seedavg | 0.4833659491193738 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | ci_lo | 0.4086890158647303 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | ci_hi | 0.5525054112554112 |
| T2.89 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_person | n_units | 105 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | n_seeds | 7 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | mean | 0.31980519480519476 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | sd | 0.024921166536081077 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | level_seedavg | 0.31980519480519476 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | ci_lo | 0.2222174411933448 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | ci_hi | 0.41115679442508707 |
| T2.90 | FMB-ALL · TG10 · fmb · E2c-R2 · recall_vehicle | n_units | 55 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | n_seeds | 7 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | mean | 0.5932400707377342 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | sd | 0.0035102404342987584 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | level_seedavg | 0.5932400707377341 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | ci_lo | 0.5653042555378264 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | ci_hi | 0.6201782234265009 |
| T2.91 | FMB-ALL · TG10 · fmb · E2c-R2 · pearson | n_units | 175 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | n_seeds | 7 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | mean | 0.34177834729759055 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | sd | 0.0004364518119245449 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | level_seedavg | 0.3417783472975906 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | ci_lo | 0.33582551378011705 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | ci_hi | 0.34749603394099643 |
| T2.92 | FMB-ALL · TG10 · fmb · E2c-R2 · dists | n_units | 175 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | n_seeds | 7 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | mean | 0.46517699791460626 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | sd | 0.0009489086968963558 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | level_seedavg | 0.4651769979146062 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | ci_lo | 0.45322698983793364 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | ci_hi | 0.4772733911537394 |
| T2.93 | FMB-ALL · TG10 · fmb · E2c-R2 · lpips | n_units | 175 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | n_seeds | 7 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | mean | 11.565411252188884 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | sd | 0.01567021858478046 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | level_seedavg | 11.565411252188886 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | ci_lo | 11.31366036196309 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | ci_hi | 11.84269937867768 |
| T2.94 | FMB-ALL · TG10 · fmb · E2c-R2 · psnr | n_units | 175 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | n_seeds | 7 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | mean | 3.857142857142857 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | sd | 0.0621268623367503 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | level_seedavg | 3.857142857142857 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | ci_lo | 3.5133649553571424 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | ci_hi | 4.207589285714286 |
| T2.95 | FMB-ALL · TG10 · fmb · E2c-R2 · false_hot_per_img | n_units | 128 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | n_seeds | 7 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | mean | 0.41548297258854383 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | sd | 0.01381956427160791 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | level_seedavg | 0.411440781784435 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | ci_lo | 0.37663667836610787 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | ci_hi | 0.4449824194590117 |
| T2.96 | FMB-ALL · TG10 · fmb · E2c-R2 · hot_precision | n_units | 125 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 7 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.48336594911937375 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.020996056020131888 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.4833659491193738 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.41070328993666433 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.5516870450027803 |
| T2.97 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 105 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_seeds | 7 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | mean | 0.3116883116883117 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | sd | 0.02849014411490948 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | level_seedavg | 0.3116883116883117 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_lo | 0.2175910545096591 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_hi | 0.4020331627146864 |
| T2.98 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_units | 55 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 7 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.5908383438128899 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | sd | 0.003717509569177018 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.5908383438128898 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.5629219103319784 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.6176352132075335 |
| T2.99 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · pearson | n_units | 175 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 7 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | mean | 0.342458091609332 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | sd | 0.0004856748348242027 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.34245809160933205 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.33648676063941446 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.3482167340261596 |
| T2.100 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · dists | n_units | 175 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 7 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.46624520403998243 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.0009276794792431527 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.4662452040399823 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.4543416075779467 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.4782944284282169 |
| T2.101 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · lpips | n_units | 175 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 7 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | mean | 11.560895569143572 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.015472365796324473 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 11.560895569143572 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 11.309279640969091 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 11.838327354858386 |
| T2.102 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · psnr | n_units | 175 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 7 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 3.291294642857143 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.05592249233367128 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 3.2912946428571432 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 2.9720982142857144 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 3.6350446428571432 |
| T2.103 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 128 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 7 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.41042878725877696 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.009559354956407072 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.4047380033827891 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.3653449448534429 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.44254764579223876 |
| T2.104 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 122 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | n_seeds | 7 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | mean | 0.4840182648401826 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | sd | 0.022678332459286667 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.4840182648401826 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.4108698448083683 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.5529121863799284 |
| T2.105 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_person | n_units | 105 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | mean | 0.3116883116883117 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | sd | 0.02849014411490948 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | level_seedavg | 0.3116883116883117 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | ci_lo | 0.2175910545096591 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | ci_hi | 0.4020331627146864 |
| T2.106 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · recall_vehicle | n_units | 55 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | n_seeds | 7 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | mean | 0.590094511150644 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | sd | 0.003689560604968232 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.5900945111506442 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | ci_lo | 0.562333127044512 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | ci_hi | 0.6168440007091963 |
| T2.107 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · pearson | n_units | 175 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | n_seeds | 7 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | mean | 0.3423714070904012 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | sd | 0.000487835352773155 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | level_seedavg | 0.34237140709040115 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | ci_lo | 0.33638287362517144 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | ci_hi | 0.34813730421479866 |
| T2.108 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · dists | n_units | 175 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | n_seeds | 7 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | mean | 0.4657121304346591 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | sd | 0.0009027459968127885 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.46571213043465903 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | ci_lo | 0.45373920015899494 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | ci_hi | 0.47772204402393226 |
| T2.109 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · lpips | n_units | 175 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | n_seeds | 7 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | mean | 11.56108392989469 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | sd | 0.015448847952903402 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | level_seedavg | 11.56108392989469 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | ci_lo | 11.309568575906189 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | ci_hi | 11.838437217919209 |
| T2.110 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · psnr | n_units | 175 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | mean | 3.4464285714285716 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.08111825399349015 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 3.4464285714285716 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 3.129213169642857 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 3.792410714285714 |
| T2.111 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 128 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | n_seeds | 7 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | mean | 0.4110749182283359 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | sd | 0.00948752598783539 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.4069830395719544 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.36925319712753235 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.4430863214431959 |
| T2.112 | FMB-ALL · TG10 · fmb · E8 κ=3 (khám phá) · hot_precision | n_units | 123 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | n_seeds | 7 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | mean | 0.2416988416988417 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | sd | 0.025490424297033815 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | level_seedavg | 0.24169884169884168 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | ci_lo | 0.19701020408163264 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | ci_hi | 0.2864548698005397 |
| T2.113 | FMB-ZS · TG10 · fmb_ZS · TG · recall_person | n_units | 87 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | n_seeds | 7 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | mean | 0.13406593406593406 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | sd | 0.039438150428409584 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | level_seedavg | 0.13406593406593403 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | ci_lo | 0.0906840513983371 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | ci_hi | 0.18310446009389666 |
| T2.114 | FMB-ZS · TG10 · fmb_ZS · TG · recall_vehicle | n_units | 44 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | n_seeds | 7 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | mean | 0.296143995053447 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | sd | 0.0028331466796236385 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | level_seedavg | 0.296143995053447 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | ci_lo | 0.2580288025701494 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | ci_hi | 0.3325043473177568 |
| T2.115 | FMB-ZS · TG10 · fmb_ZS · TG · pearson | n_units | 146 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | n_seeds | 7 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | mean | 0.36430099740653593 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | sd | 0.000573881276641209 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | level_seedavg | 0.3643009974065359 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | ci_lo | 0.35928239520573574 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | ci_hi | 0.3690186368873791 |
| T2.116 | FMB-ZS · TG10 · fmb_ZS · TG · dists | n_units | 146 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | n_seeds | 7 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | mean | 0.5020103936617623 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | sd | 0.000456857944830305 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | level_seedavg | 0.5020103936617621 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | ci_lo | 0.4898000591064561 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | ci_hi | 0.5136555381046349 |
| T2.117 | FMB-ZS · TG10 · fmb_ZS · TG · lpips | n_units | 146 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | n_seeds | 7 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | mean | 11.260208576043265 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | sd | 0.010018540209908283 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | level_seedavg | 11.260208576043263 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | ci_lo | 10.971942746984501 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | ci_hi | 11.578498710179513 |
| T2.118 | FMB-ZS · TG10 · fmb_ZS · TG · psnr | n_units | 146 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | n_seeds | 7 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | mean | 5.664780763790665 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | sd | 0.20518621124192127 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | level_seedavg | 5.664780763790663 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | ci_lo | 5.1640381895332395 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | ci_hi | 6.183910891089108 |
| T2.119 | FMB-ZS · TG10 · fmb_ZS · TG · false_hot_per_img | n_units | 101 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | n_seeds | 7 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | mean | 0.2974259676042859 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | sd | 0.017094086304588668 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | level_seedavg | 0.2973566930612798 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | ci_lo | 0.2708543920130021 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | ci_hi | 0.32762305052765267 |
| T2.120 | FMB-ZS · TG10 · fmb_ZS · TG · hot_precision | n_units | 100 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | n_seeds | 7 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | mean | 0.4471042471042472 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | sd | 0.020156264556449827 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | level_seedavg | 0.44710424710424707 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | ci_lo | 0.3695490068937274 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | ci_hi | 0.528805562927755 |
| T2.121 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_person | n_units | 87 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | n_seeds | 7 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | mean | 0.4043956043956044 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | sd | 0.02467026848422379 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | level_seedavg | 0.4043956043956044 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | ci_lo | 0.2610501567398119 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | ci_hi | 0.5377125850340135 |
| T2.122 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · recall_vehicle | n_units | 44 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | n_seeds | 7 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | mean | 0.6563610112375502 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | sd | 0.00541847020894975 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | level_seedavg | 0.6563610112375503 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | ci_lo | 0.6233434549620047 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | ci_hi | 0.6874534907951403 |
| T2.123 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · pearson | n_units | 146 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | n_seeds | 7 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | mean | 0.26240709447347493 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | sd | 0.0011916876614191732 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | level_seedavg | 0.2624070944734749 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | ci_lo | 0.2564933704930392 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | ci_hi | 0.26851316036368533 |
| T2.124 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · dists | n_units | 146 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | n_seeds | 7 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | mean | 0.34444497944149255 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | sd | 0.0010609014325440504 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | level_seedavg | 0.34444497944149255 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | ci_lo | 0.33634631931526615 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | ci_hi | 0.3527566713665533 |
| T2.125 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · lpips | n_units | 146 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | n_seeds | 7 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | mean | 17.041943322172152 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | sd | 0.0659319162000282 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | level_seedavg | 17.041943322172152 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | ci_lo | 16.74089014772765 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | ci_hi | 17.325237465391773 |
| T2.126 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · psnr | n_units | 146 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | n_seeds | 7 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | mean | 3.0113154172560113 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | sd | 0.15846003626812175 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | level_seedavg | 3.0113154172560117 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | ci_lo | 2.5728076379066476 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | ci_hi | 3.4739391796322487 |
| T2.127 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · false_hot_per_img | n_units | 101 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | n_seeds | 7 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | mean | 0.48229712920608125 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | sd | 0.0231032653967122 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | level_seedavg | 0.4863265106466881 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | ci_lo | 0.44077275216154915 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | ci_hi | 0.533763461305006 |
| T2.128 | FMB-ZS · TG10 · fmb_ZS · B (TherA-B) · hot_precision | n_units | 89 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | n_seeds | 7 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | mean | 0.4416988416988417 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | sd | 0.02549042429703382 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | level_seedavg | 0.44169884169884166 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | ci_lo | 0.3684972677595629 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | ci_hi | 0.5161945500378524 |
| T2.129 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_person | n_units | 87 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | n_seeds | 7 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | mean | 0.3186813186813187 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | sd | 0.04139032056212611 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | level_seedavg | 0.3186813186813187 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | ci_lo | 0.2015146683673469 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | ci_hi | 0.42861445783132507 |
| T2.130 | FMB-ZS · TG10 · fmb_ZS · R2 · recall_vehicle | n_units | 44 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | n_seeds | 7 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | mean | 0.5491842459358678 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | sd | 0.004357084024262966 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | level_seedavg | 0.5491842459358677 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | ci_lo | 0.5215936991642174 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | ci_hi | 0.5761434760440238 |
| T2.131 | FMB-ZS · TG10 · fmb_ZS · R2 · pearson | n_units | 146 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | n_seeds | 7 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | mean | 0.3493732201143253 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | sd | 0.0004650213349417117 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | level_seedavg | 0.34937322011432537 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | ci_lo | 0.3433084293164736 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | ci_hi | 0.35518603933913134 |
| T2.132 | FMB-ZS · TG10 · fmb_ZS · R2 · dists | n_units | 146 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | n_seeds | 7 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | mean | 0.47463354538331526 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | sd | 0.0009519591874204222 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | level_seedavg | 0.4746335453833152 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | ci_lo | 0.4606486795123835 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | ci_hi | 0.48745155369830107 |
| T2.133 | FMB-ZS · TG10 · fmb_ZS · R2 · lpips | n_units | 146 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | n_seeds | 7 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | mean | 11.490846676934703 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | sd | 0.012675476287490354 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | level_seedavg | 11.490846676934702 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | ci_lo | 11.19745499274654 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | ci_hi | 11.805202174335511 |
| T2.134 | FMB-ZS · TG10 · fmb_ZS · R2 · psnr | n_units | 146 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | n_seeds | 7 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | mean | 3.558698727015559 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | sd | 0.08020354926485306 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | level_seedavg | 3.558698727015558 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | ci_lo | 3.1894978783592647 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | ci_hi | 3.947736916548797 |
| T2.135 | FMB-ZS · TG10 · fmb_ZS · R2 · false_hot_per_img | n_units | 101 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | n_seeds | 7 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | mean | 0.3572811976356585 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | sd | 0.021664040840109464 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | level_seedavg | 0.3542940959743395 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | ci_lo | 0.3173250606614845 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | ci_hi | 0.3936097356084815 |
| T2.136 | FMB-ZS · TG10 · fmb_ZS · R2 · hot_precision | n_units | 98 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | n_seeds | 7 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | mean | 0.4432432432432432 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | sd | 0.024173707864862594 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | level_seedavg | 0.44324324324324327 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | ci_lo | 0.3699347527472528 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | ci_hi | 0.5189603073372206 |
| T2.137 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_person | n_units | 87 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | mean | 0.3186813186813187 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | sd | 0.04139032056212611 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | level_seedavg | 0.3186813186813187 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | ci_lo | 0.2015146683673469 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | ci_hi | 0.42861445783132507 |
| T2.138 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · recall_vehicle | n_units | 44 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | n_seeds | 7 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | mean | 0.5516181503577389 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | sd | 0.004360291344537929 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | level_seedavg | 0.5516181503577389 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | ci_lo | 0.5238475953315735 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | ci_hi | 0.5786494473943136 |
| T2.139 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · pearson | n_units | 146 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | n_seeds | 7 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | mean | 0.26832494215489366 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | sd | 0.00063690942629411 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | level_seedavg | 0.2683249421548937 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | ci_lo | 0.26380519275125225 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | ci_hi | 0.2728583050786049 |
| T2.140 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · dists | n_units | 146 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | n_seeds | 7 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | mean | 0.374908446522025 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | sd | 0.0008500573106006284 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | level_seedavg | 0.374908446522025 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | ci_lo | 0.3649346279738555 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | ci_hi | 0.3842995040140565 |
| T2.141 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · lpips | n_units | 146 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | n_seeds | 7 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | mean | 14.58922675952397 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | sd | 0.030421164433997137 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | level_seedavg | 14.589226759523969 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | ci_lo | 14.26372653418994 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | ci_hi | 14.941696551810661 |
| T2.142 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · psnr | n_units | 146 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | mean | 3.500707213578501 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | sd | 0.11037970588473374 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 3.5007072135785005 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | ci_lo | 3.1343352192362093 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | ci_hi | 3.8883309759547378 |
| T2.143 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · false_hot_per_img | n_units | 101 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | n_seeds | 7 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | mean | 0.35361695012012684 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | sd | 0.01654010931349803 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | level_seedavg | 0.3503917053026735 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | ci_lo | 0.31247019184743563 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | ci_hi | 0.39201531963048364 |
| T2.144 | FMB-ZS · TG10 · fmb_ZS · R2-sym (khám phá) · hot_precision | n_units | 98 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | n_seeds | 7 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | mean | 0.43938223938223936 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | sd | 0.023913301262088064 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | level_seedavg | 0.4393822393822394 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | ci_lo | 0.36551887590993737 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | ci_hi | 0.516378917638484 |
| T2.145 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_person | n_units | 87 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | n_seeds | 7 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | mean | 0.32967032967032966 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | sd | 0.039580784349421534 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | level_seedavg | 0.32967032967032966 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | ci_lo | 0.2099533279220779 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | ci_hi | 0.4444444444444444 |
| T2.146 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · recall_vehicle | n_units | 44 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | n_seeds | 7 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | mean | 0.5515830043144142 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | sd | 0.004229302740227611 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | level_seedavg | 0.5515830043144142 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | ci_lo | 0.5247290897143488 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | ci_hi | 0.5783275450327843 |
| T2.147 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · pearson | n_units | 146 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | n_seeds | 7 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | mean | 0.3486425192505413 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | sd | 0.00044673977728899476 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | level_seedavg | 0.3486425192505413 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | ci_lo | 0.3426399595496005 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | ci_hi | 0.3544405550683198 |
| T2.148 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · dists | n_units | 146 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | n_seeds | 7 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | mean | 0.4736578373818015 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | sd | 0.0009788900712879578 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | level_seedavg | 0.47365783738180145 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | ci_lo | 0.4596566719697413 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | ci_hi | 0.48640324533743867 |
| T2.149 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · lpips | n_units | 146 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | n_seeds | 7 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | mean | 11.496039681204424 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | sd | 0.012952614649146254 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | level_seedavg | 11.496039681204424 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | ci_lo | 11.202083063209406 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | ci_hi | 11.810432044557956 |
| T2.150 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · psnr | n_units | 146 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | n_seeds | 7 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | mean | 4.178217821782178 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | sd | 0.06467299650912688 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | level_seedavg | 4.1782178217821775 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | ci_lo | 3.8047383309759546 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | ci_hi | 4.5869872701555865 |
| T2.151 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · false_hot_per_img | n_units | 101 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | n_seeds | 7 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | mean | 0.36751143759728855 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | sd | 0.019632713745376736 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | level_seedavg | 0.36751143759728844 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | ci_lo | 0.33375407660549783 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | ci_hi | 0.40282674157411424 |
| T2.152 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 · hot_precision | n_units | 101 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 7 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.4416988416988417 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.02549042429703382 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.44169884169884166 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.3684972677595629 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.5161945500378524 |
| T2.153 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 87 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_seeds | 7 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | mean | 0.3186813186813187 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | sd | 0.04139032056212611 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | level_seedavg | 0.3186813186813187 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_lo | 0.2015146683673469 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_hi | 0.42861445783132507 |
| T2.154 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_units | 44 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 7 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.5491842459358678 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | sd | 0.004357084024262966 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.5491842459358677 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.5215936991642174 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.5761434760440238 |
| T2.155 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · pearson | n_units | 146 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 7 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | mean | 0.3493732201143253 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | sd | 0.0004650213349417117 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.34937322011432537 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.3433084293164736 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.35518603933913134 |
| T2.156 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · dists | n_units | 146 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 7 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.47463354538331526 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.0009519591874204222 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.4746335453833152 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.4606486795123835 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.48745155369830107 |
| T2.157 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · lpips | n_units | 146 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 7 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | mean | 11.490846676934703 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.012675476287490354 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 11.490846676934702 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 11.19745499274654 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 11.805202174335511 |
| T2.158 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · psnr | n_units | 146 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 7 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 3.558698727015559 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.08020354926485306 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 3.558698727015558 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 3.1894978783592647 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 3.947736916548797 |
| T2.159 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 101 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 7 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.3572811976356585 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.021664040840109464 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.3542940959743395 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.3173250606614845 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.3936097356084815 |
| T2.160 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 98 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | n_seeds | 7 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | mean | 0.4416988416988417 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | sd | 0.02451661446546339 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.4416988416988417 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.3684972677595629 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.5171516034985422 |
| T2.161 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_person | n_units | 87 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | mean | 0.3186813186813187 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | sd | 0.04139032056212611 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | level_seedavg | 0.3186813186813187 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | ci_lo | 0.2015146683673469 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | ci_hi | 0.42861445783132507 |
| T2.162 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · recall_vehicle | n_units | 44 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | n_seeds | 7 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | mean | 0.5485151491635075 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | sd | 0.004329810380389364 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.5485151491635075 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | ci_lo | 0.5209580635862993 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | ci_hi | 0.5755225831892606 |
| T2.163 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · pearson | n_units | 146 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | n_seeds | 7 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | mean | 0.3492661554169515 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | sd | 0.00044947821530166344 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | level_seedavg | 0.3492661554169515 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | ci_lo | 0.3432293444288687 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | ci_hi | 0.35505227158593333 |
| T2.164 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · dists | n_units | 146 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | n_seeds | 7 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | mean | 0.4740236243506467 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | sd | 0.0009274865801853404 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.47402362435064666 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | ci_lo | 0.4598957473131484 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | ci_hi | 0.48685465313552534 |
| T2.165 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · lpips | n_units | 146 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | n_seeds | 7 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | mean | 11.491087403402434 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | sd | 0.012637075466143547 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | level_seedavg | 11.491087403402434 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | ci_lo | 11.197682737619811 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | ci_hi | 11.805510436310287 |
| T2.166 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · psnr | n_units | 146 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | mean | 3.71004243281471 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.09543278842532502 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 3.710042432814709 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 3.336633663366336 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 4.106188118811881 |
| T2.167 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 101 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | n_seeds | 7 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | mean | 0.3626988200850489 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | sd | 0.017689610420832072 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.36139877861314557 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.325497500383294 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.3990134249839635 |
| T2.168 | FMB-ZS · TG10 · fmb_ZS · E8 κ=3 (khám phá) · hot_precision | n_units | 98 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | n_seeds | 10 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | mean | 0.3684931506849315 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | sd | 0.01507541006321386 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | level_seedavg | 0.36849315068493144 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | ci_lo | 0.30699087677725123 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | ci_hi | 0.4301332848131974 |
| T2.169 | FMB-ALL · TG7 · fmb7 · TG · recall_person | n_units | 105 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | n_seeds | 10 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | mean | 0.5295454545454545 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | sd | 0.03438425975124308 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | level_seedavg | 0.5295454545454544 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | ci_lo | 0.4314457622416424 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | ci_hi | 0.617662871600253 |
| T2.170 | FMB-ALL · TG7 · fmb7 · TG · recall_vehicle | n_units | 55 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | n_seeds | 10 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | mean | 0.6689150688090229 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | sd | 0.0030118207576440613 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | level_seedavg | 0.668915068809023 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | ci_lo | 0.6293128749025647 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | ci_hi | 0.7065644388218091 |
| T2.171 | FMB-ALL · TG7 · fmb7 · TG · pearson | n_units | 175 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | n_seeds | 10 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | mean | 0.2209446531363896 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | sd | 0.0008457131146451119 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | level_seedavg | 0.22094465313638958 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | ci_lo | 0.2137139891053949 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | ci_hi | 0.22810068025674138 |
| T2.172 | FMB-ALL · TG7 · fmb7 · TG · dists | n_units | 175 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | n_seeds | 10 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | mean | 0.32133433912481574 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | sd | 0.0008227425439331417 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | level_seedavg | 0.32133433912481574 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | ci_lo | 0.3057162091412714 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | ci_hi | 0.336057615243537 |
| T2.173 | FMB-ALL · TG7 · fmb7 · TG · lpips | n_units | 175 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | n_seeds | 10 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | mean | 19.01936056313746 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | sd | 0.06370688273994014 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | level_seedavg | 19.01936056313746 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | ci_lo | 18.38586061773575 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | ci_hi | 19.725965902188886 |
| T2.174 | FMB-ALL · TG7 · fmb7 · TG · psnr | n_units | 175 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | n_seeds | 10 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | mean | 3.2984375 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | sd | 0.1382810047863488 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | level_seedavg | 3.2984375000000004 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | ci_lo | 2.94052734375 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | ci_hi | 3.6649414062499996 |
| T2.175 | FMB-ALL · TG7 · fmb7 · TG · false_hot_per_img | n_units | 128 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | n_seeds | 10 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | mean | 0.3955604276150587 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | sd | 0.013671317601864349 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | level_seedavg | 0.3718651284801727 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | ci_lo | 0.3230322860521976 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | ci_hi | 0.42216736514468806 |
| T2.176 | FMB-ALL · TG7 · fmb7 · TG · hot_precision | n_units | 113 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | n_seeds | 7 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | mean | 0.48467058056099155 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | sd | 0.01737332842395146 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | level_seedavg | 0.4846705805609915 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | ci_lo | 0.4042034396000495 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | ci_hi | 0.5568419837636105 |
| T2.177 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_person | n_units | 105 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | n_seeds | 7 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | mean | 0.375 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | sd | 0.018556740475630138 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | level_seedavg | 0.375 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | ci_lo | 0.2699793233082707 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | ci_hi | 0.4877106559502202 |
| T2.178 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · recall_vehicle | n_units | 55 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | n_seeds | 7 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | mean | 0.6870989562474937 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | sd | 0.0043923102436465595 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | level_seedavg | 0.6870989562474938 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | ci_lo | 0.6559048144438487 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | ci_hi | 0.7147395546843359 |
| T2.179 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · pearson | n_units | 175 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | n_seeds | 7 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | mean | 0.2543659820362013 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | sd | 0.0009582103908235079 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | level_seedavg | 0.2543659820362013 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | ci_lo | 0.24855274715350598 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | ci_hi | 0.26044034030607766 |
| T2.180 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · dists | n_units | 175 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | n_seeds | 7 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | mean | 0.33309716435111303 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | sd | 0.000996854297144679 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | level_seedavg | 0.333097164351113 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | ci_lo | 0.3243927874200198 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | ci_hi | 0.3419916539849068 |
| T2.181 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · lpips | n_units | 175 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | n_seeds | 7 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | mean | 17.65183549455523 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | sd | 0.05132270932568613 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | level_seedavg | 17.65183549455523 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | ci_lo | 17.30386935744364 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | ci_hi | 18.021148537667337 |
| T2.182 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · psnr | n_units | 175 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | n_seeds | 7 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | mean | 2.7857142857142856 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | sd | 0.10739058662302807 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | level_seedavg | 2.7857142857142856 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | ci_lo | 2.3972098214285715 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | ci_hi | 3.1852957589285715 |
| T2.183 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · false_hot_per_img | n_units | 128 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | n_seeds | 7 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | mean | 0.5064478590887626 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | sd | 0.023893231123749536 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | level_seedavg | 0.5096814886644121 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | ci_lo | 0.46580563384064944 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | ci_hi | 0.5543449583619723 |
| T2.184 | FMB-ALL · TG7 · fmb7 · B (TherA-B) · hot_precision | n_units | 109 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | n_seeds | 7 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | mean | 0.5055446836268754 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | sd | 0.025384498403869818 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | level_seedavg | 0.5055446836268754 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | ci_lo | 0.4361969851814001 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | ci_hi | 0.5753252914068852 |
| T2.185 | FMB-ALL · TG7 · fmb7 · R2 · recall_person | n_units | 105 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | n_seeds | 7 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | mean | 0.5211038961038961 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | sd | 0.01904731158744375 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | level_seedavg | 0.5211038961038961 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | ci_lo | 0.40418003851091144 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | ci_hi | 0.6239944784279757 |
| T2.186 | FMB-ALL · TG7 · fmb7 · R2 · recall_vehicle | n_units | 55 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | n_seeds | 7 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | mean | 0.720423876908643 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | sd | 0.0027815797068822096 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | level_seedavg | 0.7204238769086431 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | ci_lo | 0.6898727311743679 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | ci_hi | 0.7494791750447665 |
| T2.187 | FMB-ALL · TG7 · fmb7 · R2 · pearson | n_units | 175 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | n_seeds | 7 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | mean | 0.21487896476473128 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | sd | 0.0005901083857546807 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | level_seedavg | 0.21487896476473128 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | ci_lo | 0.2100062105765148 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | ci_hi | 0.2195662932043173 |
| T2.188 | FMB-ALL · TG7 · fmb7 · R2 · dists | n_units | 175 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | n_seeds | 7 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | mean | 0.27789308532160156 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | sd | 0.0006535592052945744 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | level_seedavg | 0.27789308532160156 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | ci_lo | 0.26882085898579383 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | ci_hi | 0.28676850892420935 |
| T2.189 | FMB-ALL · TG7 · fmb7 · R2 · lpips | n_units | 175 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | n_seeds | 7 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | mean | 19.210877619008617 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | sd | 0.03501713771989628 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | level_seedavg | 19.210877619008617 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | ci_lo | 18.6789342549136 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | ci_hi | 19.794564683964158 |
| T2.190 | FMB-ALL · TG7 · fmb7 · R2 · psnr | n_units | 175 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | n_seeds | 7 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | mean | 1.6595982142857142 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | sd | 0.12788477407020782 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | level_seedavg | 1.6595982142857142 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | ci_lo | 1.4140625 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | ci_hi | 1.9151785714285712 |
| T2.191 | FMB-ALL · TG7 · fmb7 · R2 · false_hot_per_img | n_units | 128 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | n_seeds | 7 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | mean | 0.4812142381618247 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | sd | 0.024452516658545583 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | level_seedavg | 0.49664301497880287 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | ci_lo | 0.43754539622544036 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | ci_hi | 0.5582750158735063 |
| T2.192 | FMB-ALL · TG7 · fmb7 · R2 · hot_precision | n_units | 97 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | n_seeds | 7 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | mean | 0.5061969993476844 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | sd | 0.026419457790944238 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | level_seedavg | 0.5061969993476843 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | ci_lo | 0.4368924299088567 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | ci_hi | 0.5763351371524538 |
| T2.193 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_person | n_units | 105 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | mean | 0.5227272727272727 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | sd | 0.020747066572165362 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | level_seedavg | 0.5227272727272727 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | ci_lo | 0.40418003851091144 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | ci_hi | 0.6257158385093167 |
| T2.194 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · recall_vehicle | n_units | 55 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | n_seeds | 7 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | mean | 0.7204191224615227 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | sd | 0.0027951545721499288 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | level_seedavg | 0.7204191224615228 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | ci_lo | 0.6898710419722769 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | ci_hi | 0.7494779125238594 |
| T2.195 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · pearson | n_units | 175 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | n_seeds | 7 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | mean | 0.20947987381292849 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | sd | 0.00031287308268688633 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | level_seedavg | 0.2094798738129285 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | ci_lo | 0.2051083816022289 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | ci_hi | 0.21395900020915629 |
| T2.196 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · dists | n_units | 175 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | n_seeds | 7 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | mean | 0.2852045456548126 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | sd | 0.0005655026276304434 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | level_seedavg | 0.28520454565481257 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | ci_lo | 0.2762174713462591 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | ci_hi | 0.29446566891183656 |
| T2.197 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · lpips | n_units | 175 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | n_seeds | 7 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | mean | 19.036297627785554 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | sd | 0.0246533823693967 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | level_seedavg | 19.03629762778555 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | ci_lo | 18.54233834813131 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | ci_hi | 19.560910975016203 |
| T2.198 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · psnr | n_units | 175 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | mean | 1.6517857142857142 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | sd | 0.13180200318339158 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 1.6517857142857144 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | ci_lo | 1.4039899553571429 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | ci_hi | 1.9095982142857144 |
| T2.199 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · false_hot_per_img | n_units | 128 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | n_seeds | 7 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | mean | 0.4827428168425455 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | sd | 0.025712027917878407 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | level_seedavg | 0.49818717528584977 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | ci_lo | 0.4400156018298506 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | ci_hi | 0.5589464110386423 |
| T2.200 | FMB-ALL · TG7 · fmb7 · R2-sym (khám phá) · hot_precision | n_units | 97 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | n_seeds | 7 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | mean | 0.5055446836268754 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | sd | 0.021371015221231783 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | level_seedavg | 0.5055446836268754 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | ci_lo | 0.4351829202000434 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | ci_hi | 0.5751881109483593 |
| T2.201 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_person | n_units | 105 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | n_seeds | 7 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | mean | 0.5211038961038961 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | sd | 0.01904731158744375 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | level_seedavg | 0.5211038961038961 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | ci_lo | 0.40645139634801297 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | ci_hi | 0.6241543839758125 |
| T2.202 | FMB-ALL · TG7 · fmb7 · E2c-R2 · recall_vehicle | n_units | 55 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | n_seeds | 7 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | mean | 0.7193960256750104 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | sd | 0.0027500352503005455 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | level_seedavg | 0.7193960256750104 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | ci_lo | 0.6888789072158218 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | ci_hi | 0.7485101423408289 |
| T2.203 | FMB-ALL · TG7 · fmb7 · E2c-R2 · pearson | n_units | 175 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | n_seeds | 7 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | mean | 0.2147184939287147 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | sd | 0.0005414089431193847 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | level_seedavg | 0.21471849392871467 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | ci_lo | 0.20990666352364476 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | ci_hi | 0.21933251016602226 |
| T2.204 | FMB-ALL · TG7 · fmb7 · E2c-R2 · dists | n_units | 175 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | n_seeds | 7 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | mean | 0.2785304537293862 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | sd | 0.000734986374980342 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | level_seedavg | 0.2785304537293862 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | ci_lo | 0.2696113335578417 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | ci_hi | 0.28726987615987964 |
| T2.205 | FMB-ALL · TG7 · fmb7 · E2c-R2 · lpips | n_units | 175 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | n_seeds | 7 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | mean | 19.15821949877058 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | sd | 0.03472884106084279 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | level_seedavg | 19.158219498770585 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | ci_lo | 18.628126033115166 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | ci_hi | 19.73540837778664 |
| T2.206 | FMB-ALL · TG7 · fmb7 · E2c-R2 · psnr | n_units | 175 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | n_seeds | 7 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | mean | 2.1417410714285716 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | sd | 0.12840643089633677 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | level_seedavg | 2.141741071428571 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | ci_lo | 1.8716238839285713 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | ci_hi | 2.4431361607142854 |
| T2.207 | FMB-ALL · TG7 · fmb7 · E2c-R2 · false_hot_per_img | n_units | 128 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | n_seeds | 7 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | mean | 0.4747344069145872 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | sd | 0.018219915856275106 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | level_seedavg | 0.4762009624990395 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | ci_lo | 0.4257934266588113 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | ci_hi | 0.5274853824441736 |
| T2.208 | FMB-ALL · TG7 · fmb7 · E2c-R2 · hot_precision | n_units | 104 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 7 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.5055446836268754 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.025384498403869818 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.5055446836268754 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.4361969851814001 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.5753252914068852 |
| T2.209 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 105 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_seeds | 7 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | mean | 0.5211038961038961 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | sd | 0.01904731158744375 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | level_seedavg | 0.5211038961038961 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_lo | 0.40418003851091144 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_hi | 0.6239944784279757 |
| T2.210 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_units | 55 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 7 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.720423876908643 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | sd | 0.0027815797068822096 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.7204238769086431 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.6898727311743679 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.7494791750447665 |
| T2.211 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · pearson | n_units | 175 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 7 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | mean | 0.21487896476473128 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | sd | 0.0005901083857546807 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.21487896476473128 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.2100062105765148 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.2195662932043173 |
| T2.212 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · dists | n_units | 175 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 7 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.27789308532160156 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.0006535592052945744 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.27789308532160156 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.26882085898579383 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.28676850892420935 |
| T2.213 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · lpips | n_units | 175 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 7 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | mean | 19.210877619008617 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.03501713771989628 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 19.210877619008617 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 18.6789342549136 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 19.794564683964158 |
| T2.214 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · psnr | n_units | 175 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 7 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 1.6595982142857142 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.12788477407020782 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 1.6595982142857142 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 1.4140625 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 1.9151785714285712 |
| T2.215 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 128 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 7 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.4812142381618247 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.024452516658545583 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.49664301497880287 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.43754539622544036 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.5582750158735063 |
| T2.216 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 97 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | n_seeds | 7 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | mean | 0.5042400521852576 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | sd | 0.026866645394352635 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.5042400521852577 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.434937579306334 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.5739310085508174 |
| T2.217 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_person | n_units | 105 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | mean | 0.5194805194805194 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | sd | 0.01936745689196241 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | level_seedavg | 0.5194805194805195 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | ci_lo | 0.40102672595142475 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | ci_hi | 0.6222249589490968 |
| T2.218 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · recall_vehicle | n_units | 55 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | n_seeds | 7 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | mean | 0.7199071554419609 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | sd | 0.002836742156634676 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.7199071554419609 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | ci_lo | 0.6893974188360655 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | ci_hi | 0.7489209280606752 |
| T2.219 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · pearson | n_units | 175 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | n_seeds | 7 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | mean | 0.21472932980985054 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | sd | 0.0005707100074397519 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | level_seedavg | 0.2147293298098506 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | ci_lo | 0.20989899150814328 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | ci_hi | 0.21940921409519354 |
| T2.220 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · dists | n_units | 175 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | n_seeds | 7 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | mean | 0.27800074081031645 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | sd | 0.0006939688620338394 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.27800074081031645 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | ci_lo | 0.2689515936253022 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | ci_hi | 0.28692845100863856 |
| T2.221 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · lpips | n_units | 175 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | n_seeds | 7 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | mean | 19.203786007401465 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | sd | 0.03513846181942072 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | level_seedavg | 19.20378600740147 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | ci_lo | 18.671044630041536 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | ci_hi | 19.787434919831025 |
| T2.222 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · psnr | n_units | 175 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | mean | 1.8895089285714286 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.13898263825067883 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 1.8895089285714284 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 1.6338448660714284 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 2.157366071428571 |
| T2.223 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 128 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | n_seeds | 7 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | mean | 0.4861094038672143 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | sd | 0.02883700678424945 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.4895892302142301 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.4386418479833658 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.5441956096978418 |
| T2.224 | FMB-ALL · TG7 · fmb7 · E8 κ=3 (khám phá) · hot_precision | n_units | 104 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | n_seeds | 10 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | mean | 0.28972972972972977 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | sd | 0.01823295227484471 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | level_seedavg | 0.2897297297297297 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | ci_lo | 0.2458546815934865 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | ci_hi | 0.3358830841728957 |
| T2.225 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_person | n_units | 87 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | n_seeds | 10 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | mean | 0.41076923076923083 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | sd | 0.05027210639242039 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | level_seedavg | 0.41076923076923083 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | ci_lo | 0.33385752688172043 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | ci_hi | 0.48852459016393435 |
| T2.226 | FMB-ZS · TG7 · fmb7_ZS · TG · recall_vehicle | n_units | 44 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | n_seeds | 10 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | mean | 0.6152915777415463 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | sd | 0.0036062043262194278 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | level_seedavg | 0.6152915777415462 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | ci_lo | 0.575046690474827 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | ci_hi | 0.6540074412037802 |
| T2.227 | FMB-ZS · TG7 · fmb7_ZS · TG · pearson | n_units | 146 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | n_seeds | 10 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | mean | 0.2370374898796212 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | sd | 0.0008650275993312905 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | level_seedavg | 0.23703748987962123 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | ci_lo | 0.23209035624482044 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | ci_hi | 0.24216094319746917 |
| T2.228 | FMB-ZS · TG7 · fmb7_ZS · TG · dists | n_units | 146 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | n_seeds | 10 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | mean | 0.35726658599833916 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | sd | 0.0009490953791118619 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | level_seedavg | 0.35726658599833916 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | ci_lo | 0.3473794218272685 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | ci_hi | 0.3662749700625873 |
| T2.229 | FMB-ZS · TG7 · fmb7_ZS · TG · lpips | n_units | 146 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | n_seeds | 10 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | mean | 17.41853069220691 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | sd | 0.0489601126098634 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | level_seedavg | 17.41853069220691 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | ci_lo | 17.04779152250831 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | ci_hi | 17.786990956737164 |
| T2.230 | FMB-ZS · TG7 · fmb7_ZS · TG · psnr | n_units | 146 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | n_seeds | 10 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | mean | 4.04950495049505 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | sd | 0.16593802098978938 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | level_seedavg | 4.04950495049505 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | ci_lo | 3.6989851485148506 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | ci_hi | 4.398019801980198 |
| T2.231 | FMB-ZS · TG7 · fmb7_ZS · TG · false_hot_per_img | n_units | 101 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | n_seeds | 10 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | mean | 0.28176584490283857 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | sd | 0.013978372277636654 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | level_seedavg | 0.2716133866133866 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | ci_lo | 0.2427368094145438 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | ci_hi | 0.30403509439056314 |
| T2.232 | FMB-ZS · TG7 · fmb7_ZS · TG · hot_precision | n_units | 96 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | n_seeds | 7 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | mean | 0.4471042471042472 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | sd | 0.020156264556449827 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | level_seedavg | 0.4471042471042471 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | ci_lo | 0.3695490068937274 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | ci_hi | 0.528805562927755 |
| T2.233 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_person | n_units | 87 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | n_seeds | 7 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | mean | 0.4043956043956044 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | sd | 0.02467026848422379 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | level_seedavg | 0.4043956043956044 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | ci_lo | 0.2610501567398119 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | ci_hi | 0.5377125850340135 |
| T2.234 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · recall_vehicle | n_units | 44 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | n_seeds | 7 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | mean | 0.6563610112375502 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | sd | 0.00541847020894975 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | level_seedavg | 0.6563610112375503 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | ci_lo | 0.6233434549620047 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | ci_hi | 0.6874534907951403 |
| T2.235 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · pearson | n_units | 146 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | n_seeds | 7 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | mean | 0.26240709447347493 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | sd | 0.0011916876614191732 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | level_seedavg | 0.2624070944734749 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | ci_lo | 0.2564933704930392 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | ci_hi | 0.26851316036368533 |
| T2.236 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · dists | n_units | 146 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | n_seeds | 7 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | mean | 0.34444497944149255 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | sd | 0.0010609014325440504 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | level_seedavg | 0.34444497944149255 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | ci_lo | 0.33634631931526615 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | ci_hi | 0.3527566713665533 |
| T2.237 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · lpips | n_units | 146 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | n_seeds | 7 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | mean | 17.041943322172152 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | sd | 0.0659319162000282 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | level_seedavg | 17.041943322172152 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | ci_lo | 16.74089014772765 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | ci_hi | 17.325237465391773 |
| T2.238 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · psnr | n_units | 146 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | n_seeds | 7 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | mean | 3.0113154172560113 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | sd | 0.15846003626812175 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | level_seedavg | 3.0113154172560117 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | ci_lo | 2.5728076379066476 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | ci_hi | 3.4739391796322487 |
| T2.239 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · false_hot_per_img | n_units | 101 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | n_seeds | 7 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | mean | 0.48229712920608125 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | sd | 0.02310326539671222 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | level_seedavg | 0.4863265106466881 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | ci_lo | 0.44077275216154915 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | ci_hi | 0.533763461305006 |
| T2.240 | FMB-ZS · TG7 · fmb7_ZS · B (TherA-B) · hot_precision | n_units | 89 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | n_seeds | 7 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | mean | 0.4532818532818533 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | sd | 0.028844911858715194 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | level_seedavg | 0.45328185328185333 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | ci_lo | 0.38729166666666665 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | ci_hi | 0.5259806520010601 |
| T2.241 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_person | n_units | 87 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | n_seeds | 7 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | mean | 0.4483516483516484 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | sd | 0.02069516028106306 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | level_seedavg | 0.44835164835164837 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | ci_lo | 0.3236519031954887 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | ci_hi | 0.5645380346595703 |
| T2.242 | FMB-ZS · TG7 · fmb7_ZS · R2 · recall_vehicle | n_units | 44 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | n_seeds | 7 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | mean | 0.6796928979846878 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | sd | 0.003449917866312663 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | level_seedavg | 0.6796928979846879 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | ci_lo | 0.6477974837470956 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | ci_hi | 0.7101115787563489 |
| T2.243 | FMB-ZS · TG7 · fmb7_ZS · R2 · pearson | n_units | 146 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | n_seeds | 7 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | mean | 0.22375337170061532 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | sd | 0.00040078701125595173 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | level_seedavg | 0.22375337170061532 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | ci_lo | 0.21941449457739431 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | ci_hi | 0.2280905260323545 |
| T2.244 | FMB-ZS · TG7 · fmb7_ZS · R2 · dists | n_units | 146 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | n_seeds | 7 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | mean | 0.29671380967776606 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | sd | 0.000621102120147968 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | level_seedavg | 0.296713809677766 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | ci_lo | 0.28962950404850063 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | ci_hi | 0.30352152954721406 |
| T2.245 | FMB-ZS · TG7 · fmb7_ZS · R2 · lpips | n_units | 146 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | n_seeds | 7 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | mean | 17.893770623318773 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | sd | 0.027879619643816928 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | level_seedavg | 17.893770623318773 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | ci_lo | 17.564029777270825 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | ci_hi | 18.227578909302323 |
| T2.246 | FMB-ZS · TG7 · fmb7_ZS · R2 · psnr | n_units | 146 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | n_seeds | 7 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | mean | 2.048090523338048 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | sd | 0.16922957446013778 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | level_seedavg | 2.0480905233380478 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | ci_lo | 1.763755304101839 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | ci_hi | 2.3309759547383306 |
| T2.247 | FMB-ZS · TG7 · fmb7_ZS · R2 · false_hot_per_img | n_units | 101 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | n_seeds | 7 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | mean | 0.3887534418328162 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | sd | 0.031542783421853765 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | level_seedavg | 0.3966423620582752 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | ci_lo | 0.34128391412184356 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | ci_hi | 0.44778465268406503 |
| T2.248 | FMB-ZS · TG7 · fmb7_ZS · R2 · hot_precision | n_units | 79 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | n_seeds | 7 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | mean | 0.454054054054054 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | sd | 0.029933779686191264 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | level_seedavg | 0.4540540540540541 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | ci_lo | 0.38742236024844723 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | ci_hi | 0.5263320929875709 |
| T2.249 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_person | n_units | 87 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | mean | 0.4483516483516484 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | sd | 0.02069516028106306 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | level_seedavg | 0.44835164835164837 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | ci_lo | 0.3236519031954887 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | ci_hi | 0.5645380346595703 |
| T2.250 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · recall_vehicle | n_units | 44 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | n_seeds | 7 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | mean | 0.6796820319388333 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | sd | 0.0034722362463216797 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | level_seedavg | 0.6796820319388331 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | ci_lo | 0.6477199541658365 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | ci_hi | 0.7101000703122949 |
| T2.251 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · pearson | n_units | 146 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | n_seeds | 7 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | mean | 0.21733985511757387 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | sd | 0.0003513395190561287 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | level_seedavg | 0.21733985511757387 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | ci_lo | 0.21341053486132808 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | ci_hi | 0.22149524396383835 |
| T2.252 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · dists | n_units | 146 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | n_seeds | 7 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | mean | 0.30475635192340594 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | sd | 0.0005822932350412759 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | level_seedavg | 0.30475635192340594 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | ci_lo | 0.2976660642521401 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | ci_hi | 0.3112569310449049 |
| T2.253 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · lpips | n_units | 146 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | n_seeds | 7 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | mean | 17.87399737478301 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | sd | 0.02797724556869249 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | level_seedavg | 17.873997374783013 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | ci_lo | 17.558260440514164 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | ci_hi | 18.192635485974254 |
| T2.254 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · psnr | n_units | 146 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | mean | 2.036775106082037 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | sd | 0.1752330069609186 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 2.0367751060820365 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | ci_lo | 1.7496110325318242 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | ci_hi | 2.318246110325318 |
| T2.255 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · false_hot_per_img | n_units | 101 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | n_seeds | 7 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | mean | 0.38978385217218303 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | sd | 0.03306825158079258 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | level_seedavg | 0.3986524526307528 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | ci_lo | 0.3426540046250715 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | ci_hi | 0.4498623310083526 |
| T2.256 | FMB-ZS · TG7 · fmb7_ZS · R2-sym (khám phá) · hot_precision | n_units | 79 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | n_seeds | 7 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | mean | 0.454054054054054 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | sd | 0.027913393486179584 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | level_seedavg | 0.4540540540540541 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | ci_lo | 0.38659685523694015 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | ci_hi | 0.5284310256193574 |
| T2.257 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_person | n_units | 87 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | n_seeds | 7 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | mean | 0.4505494505494506 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | sd | 0.017118419700436517 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | level_seedavg | 0.45054945054945056 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | ci_lo | 0.32744136460554374 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | ci_hi | 0.5672920979986196 |
| T2.258 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · recall_vehicle | n_units | 44 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | n_seeds | 7 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | mean | 0.6793420812276446 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | sd | 0.003427369131412747 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | level_seedavg | 0.6793420812276446 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | ci_lo | 0.6473057827605582 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | ci_hi | 0.709720085092932 |
| T2.259 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · pearson | n_units | 146 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | n_seeds | 7 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | mean | 0.22345124316308831 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | sd | 0.0003814373570044466 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | level_seedavg | 0.22345124316308826 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | ci_lo | 0.21922677430067278 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | ci_hi | 0.22772510584349037 |
| T2.260 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · dists | n_units | 146 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | n_seeds | 7 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | mean | 0.2968547679556792 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | sd | 0.0006715693690595018 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | level_seedavg | 0.2968547679556792 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | ci_lo | 0.2897807697935026 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | ci_hi | 0.3036368336051032 |
| T2.261 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · lpips | n_units | 146 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | n_seeds | 7 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | mean | 17.883091110950456 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | sd | 0.028076727734633638 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | level_seedavg | 17.883091110950453 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | ci_lo | 17.557253228350504 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | ci_hi | 18.215912113772127 |
| T2.262 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · psnr | n_units | 146 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | n_seeds | 7 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | mean | 2.5403111739745405 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | sd | 0.17866254951516747 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | level_seedavg | 2.54031117397454 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | ci_lo | 2.209299858557284 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | ci_hi | 2.8811881188118806 |
| T2.263 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · false_hot_per_img | n_units | 101 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | n_seeds | 7 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | mean | 0.4042057858418246 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | sd | 0.023877826456472823 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | level_seedavg | 0.40362391392291724 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | ci_lo | 0.3559237705354816 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | ci_hi | 0.4501241640880344 |
| T2.264 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 · hot_precision | n_units | 86 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 7 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.4532818532818533 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.028844911858715194 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.45328185328185333 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.38729166666666665 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.5259806520010601 |
| T2.265 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 87 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_seeds | 7 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | mean | 0.4483516483516484 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | sd | 0.02069516028106306 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | level_seedavg | 0.44835164835164837 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_lo | 0.3236519031954887 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_hi | 0.5645380346595703 |
| T2.266 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_units | 44 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 7 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.6796928979846878 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | sd | 0.003449917866312663 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.6796928979846879 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.6477974837470956 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.7101115787563489 |
| T2.267 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · pearson | n_units | 146 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 7 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | mean | 0.22375337170061532 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | sd | 0.00040078701125595173 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.22375337170061532 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.21941449457739431 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.2280905260323545 |
| T2.268 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · dists | n_units | 146 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 7 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.29671380967776606 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.000621102120147968 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.296713809677766 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.28962950404850063 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.30352152954721406 |
| T2.269 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · lpips | n_units | 146 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 7 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | mean | 17.893770623318773 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.027879619643816928 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 17.893770623318773 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 17.564029777270825 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 18.227578909302323 |
| T2.270 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · psnr | n_units | 146 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 7 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 2.048090523338048 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.16922957446013778 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 2.0480905233380478 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 1.763755304101839 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 2.3309759547383306 |
| T2.271 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 101 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 7 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.3887534418328162 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.031542783421853765 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.3966423620582752 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.34128391412184356 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.44778465268406503 |
| T2.272 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 79 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | n_seeds | 7 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | mean | 0.450965250965251 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | sd | 0.03241097531302616 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.450965250965251 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.385335675253708 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.5242860824742268 |
| T2.273 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_person | n_units | 87 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | n_seeds | 7 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | mean | 0.44615384615384623 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | sd | 0.019861453057473936 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | level_seedavg | 0.4461538461538462 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | ci_lo | 0.32142857142857145 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | ci_hi | 0.562393707482993 |
| T2.274 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · recall_vehicle | n_units | 44 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | n_seeds | 7 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | mean | 0.6791195752445764 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | sd | 0.0035124978854659253 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.6791195752445766 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | ci_lo | 0.6473727626263994 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | ci_hi | 0.7095360115830985 |
| T2.275 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · pearson | n_units | 146 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | n_seeds | 7 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | mean | 0.2235662261217308 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | sd | 0.00040194417802691526 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | level_seedavg | 0.22356622612173077 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | ci_lo | 0.21926440287476184 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | ci_hi | 0.22792991902934362 |
| T2.276 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · dists | n_units | 146 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | n_seeds | 7 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | mean | 0.2968312609802254 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | sd | 0.000681104937774855 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.2968312609802254 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | ci_lo | 0.28976145092864497 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | ci_hi | 0.303659349087983 |
| T2.277 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · lpips | n_units | 146 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | n_seeds | 7 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | mean | 17.8885711709041 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | sd | 0.028419181480649026 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | level_seedavg | 17.888571170904104 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | ci_lo | 17.560637139384948 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | ci_hi | 18.22240122227685 |
| T2.278 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · psnr | n_units | 146 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 7 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | mean | 2.3182461103253185 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.1814366968239048 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 2.318246110325318 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 2.0352899575671852 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 2.5955091937765205 |
| T2.279 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 101 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | n_seeds | 7 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | mean | 0.39928367948940297 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | sd | 0.035729377680234486 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.3998509058309724 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.35619410316980915 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.4468252634915841 |
| T2.280 | FMB-ZS · TG7 · fmb7_ZS · E8 κ=3 (khám phá) · hot_precision | n_units | 86 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | n_seeds | 3 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | mean | 0.8656462585034013 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | sd | 0.01283985448175296 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | level_seedavg | 0.8656462585034015 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | ci_lo | 0.8249978956228956 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | ci_hi | 0.9049661238559372 |
| T2.281 | M3FD-N · m3fdN · TG · recall_person | n_units | 29 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | n_seeds | 3 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | mean | 0.8266666666666667 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | sd | 0.023094010767584987 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | level_seedavg | 0.8266666666666667 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | ci_lo | 0.7344591828379595 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | ci_hi | 0.9027821729957803 |
| T2.282 | M3FD-N · m3fdN · TG · recall_vehicle | n_units | 18 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | n_seeds | 3 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | mean | 0.9671188379256063 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | sd | 3.0669772334156625e-05 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | level_seedavg | 0.9671188379256063 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | ci_lo | 0.9608909009620129 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | ci_hi | 0.9730916258732544 |
| T2.283 | M3FD-N · m3fdN · TG · pearson | n_units | 34 |
| T2.284 | M3FD-N · m3fdN · TG · dists | n_seeds | 3 |
| T2.284 | M3FD-N · m3fdN · TG · dists | mean | 0.12119835198170854 |
| T2.284 | M3FD-N · m3fdN · TG · dists | sd | 0.0008443954409017341 |
| T2.284 | M3FD-N · m3fdN · TG · dists | level_seedavg | 0.12119835198170854 |
| T2.284 | M3FD-N · m3fdN · TG · dists | ci_lo | 0.11274716919214618 |
| T2.284 | M3FD-N · m3fdN · TG · dists | ci_hi | 0.12953118661981683 |
| T2.284 | M3FD-N · m3fdN · TG · dists | n_units | 34 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | n_seeds | 3 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | mean | 0.12445750141156063 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | sd | 0.0007907482451708062 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | level_seedavg | 0.12445750141156064 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | ci_lo | 0.1110449433964345 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | ci_hi | 0.1388073575856871 |
| T2.285 | M3FD-N · m3fdN · TG · lpips | n_units | 34 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | n_seeds | 3 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | mean | 27.2581257946732 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | sd | 0.027956945082786778 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | level_seedavg | 27.2581257946732 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | ci_lo | 26.556172165556916 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | ci_hi | 27.957390427817657 |
| T2.286 | M3FD-N · m3fdN · TG · psnr | n_units | 34 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | n_seeds | 3 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | mean | 0.3666666666666667 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | sd | 0.023094010767585018 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | level_seedavg | 0.36666666666666664 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | ci_lo | 0.2063323201621074 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | ci_hi | 0.5347470238095237 |
| T2.287 | M3FD-N · m3fdN · TG · false_hot_per_img | n_units | 24 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | n_seeds | 3 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | mean | 0.9386030497568753 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | sd | 0.009884980794486539 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | level_seedavg | 0.9391430060034711 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | ci_lo | 0.9073098867141485 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | ci_hi | 0.9670396993863176 |
| T2.288 | M3FD-N · m3fdN · TG · hot_precision | n_units | 21 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | n_seeds | 2 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | mean | 0.5306122448979591 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | sd | 0.021646125954690256 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | level_seedavg | 0.5306122448979592 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | ci_lo | 0.40792201274330103 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | ci_hi | 0.6496755927804647 |
| T2.289 | M3FD-N · m3fdN · B (TherA-B) · recall_person | n_units | 29 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | n_seeds | 2 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | mean | 0.31333333333333335 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | sd | 0.009428090415820656 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | level_seedavg | 0.31333333333333335 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | ci_lo | 0.23911808300395257 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | ci_hi | 0.42982894736842103 |
| T2.290 | M3FD-N · m3fdN · B (TherA-B) · recall_vehicle | n_units | 18 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | n_seeds | 2 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | mean | 0.8406051822992844 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | sd | 0.0005192906059146307 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | level_seedavg | 0.8406051822992844 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | ci_lo | 0.8115820878101637 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | ci_hi | 0.8653924195502504 |
| T2.291 | M3FD-N · m3fdN · B (TherA-B) · pearson | n_units | 34 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | n_seeds | 2 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | mean | 0.1865401698483361 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | sd | 0.0004232194004822572 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | level_seedavg | 0.1865401698483361 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | ci_lo | 0.17784972628414192 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | ci_hi | 0.19555356016428005 |
| T2.292 | M3FD-N · m3fdN · B (TherA-B) · dists | n_units | 34 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | n_seeds | 2 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | mean | 0.26963014247608774 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | sd | 0.0012476927989807172 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | level_seedavg | 0.26963014247608774 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | ci_lo | 0.24333347362637173 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | ci_hi | 0.29697276619041246 |
| T2.293 | M3FD-N · m3fdN · B (TherA-B) · lpips | n_units | 34 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | n_seeds | 2 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | mean | 19.379536132608557 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | sd | 0.05805504113199292 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | level_seedavg | 19.379536132608553 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | ci_lo | 18.404078973824333 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | ci_hi | 20.358185030012788 |
| T2.294 | M3FD-N · m3fdN · B (TherA-B) · psnr | n_units | 34 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | n_seeds | 2 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | mean | 3.39 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | sd | 0.268700576850888 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | level_seedavg | 3.39 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | ci_lo | 2.50975 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | ci_hi | 4.305608974358974 |
| T2.295 | M3FD-N · m3fdN · B (TherA-B) · false_hot_per_img | n_units | 24 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | n_seeds | 2 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | mean | 0.6571902539446222 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | sd | 0.007571501337739753 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | level_seedavg | 0.6535635497155069 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | ci_lo | 0.5830533238285608 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | ci_hi | 0.7228506550555333 |
| T2.296 | M3FD-N · m3fdN · B (TherA-B) · hot_precision | n_units | 23 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | n_seeds | 2 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | mean | 0.8112244897959183 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | sd | 0.01443075063646017 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | level_seedavg | 0.8112244897959183 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | ci_lo | 0.7717291887592789 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | ci_hi | 0.8502723774301564 |
| T2.297 | M3FD-N · m3fdN · R2 · recall_person | n_units | 29 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | n_seeds | 2 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | mean | 0.6333333333333333 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | sd | 0.028284271247461926 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | level_seedavg | 0.6333333333333333 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | ci_lo | 0.519987012987013 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | ci_hi | 0.7441925064599483 |
| T2.298 | M3FD-N · m3fdN · R2 · recall_vehicle | n_units | 18 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | n_seeds | 2 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | mean | 0.9425058790466979 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | sd | 2.6957278122994415e-05 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | level_seedavg | 0.9425058790466978 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | ci_lo | 0.9327946932640764 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | ci_hi | 0.9506666483936831 |
| T2.299 | M3FD-N · m3fdN · R2 · pearson | n_units | 34 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | n_seeds | 2 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | mean | 0.1523208769015324 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | sd | 0.0006809021102890811 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | level_seedavg | 0.1523208769015324 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | ci_lo | 0.1453996705547685 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | ci_hi | 0.15933855415639897 |
| T2.300 | M3FD-N · m3fdN · R2 · dists | n_units | 34 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | n_seeds | 2 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | mean | 0.17991988926574037 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | sd | 0.0010771356251421769 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | level_seedavg | 0.17991988926574035 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | ci_lo | 0.1636739573136486 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | ci_hi | 0.19695511468105598 |
| T2.301 | M3FD-N · m3fdN · R2 · lpips | n_units | 34 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | n_seeds | 2 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | mean | 24.853474788168576 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | sd | 0.002233794430591885 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | level_seedavg | 24.853474788168576 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | ci_lo | 24.079846662976124 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | ci_hi | 25.652191949125694 |
| T2.302 | M3FD-N · m3fdN · R2 · psnr | n_units | 34 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | n_seeds | 2 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | mean | 0.31000000000000005 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | sd | 0.042426406871192854 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | level_seedavg | 0.31 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | ci_lo | 0.18364894034536894 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | ci_hi | 0.4574468085106383 |
| T2.303 | M3FD-N · m3fdN · R2 · false_hot_per_img | n_units | 24 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | n_seeds | 2 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | mean | 0.9199798616238835 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | sd | 0.016030649692514228 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | level_seedavg | 0.9179938720699591 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | ci_lo | 0.8724225333906456 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | ci_hi | 0.954938742602095 |
| T2.304 | M3FD-N · m3fdN · R2 · hot_precision | n_units | 23 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | n_seeds | 2 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | mean | 0.8086734693877551 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | sd | 0.010823062977345166 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | level_seedavg | 0.8086734693877551 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | ci_lo | 0.7696953831508805 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | ci_hi | 0.8468237584050962 |
| T2.305 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_person | n_units | 29 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | n_seeds | 2 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | mean | 0.6333333333333333 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | sd | 0.028284271247461926 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | level_seedavg | 0.6333333333333333 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | ci_lo | 0.519987012987013 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | ci_hi | 0.7441925064599483 |
| T2.306 | M3FD-N · m3fdN · R2-sym (khám phá) · recall_vehicle | n_units | 18 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | n_seeds | 2 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | mean | 0.9423174330989846 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | sd | 4.699107466941169e-05 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | level_seedavg | 0.9423174330989845 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | ci_lo | 0.9325793655518654 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | ci_hi | 0.9505522218165509 |
| T2.307 | M3FD-N · m3fdN · R2-sym (khám phá) · pearson | n_units | 34 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | n_seeds | 2 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | mean | 0.15308907812024342 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | sd | 0.0004549632620514588 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | level_seedavg | 0.15308907812024342 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | ci_lo | 0.14611326124770452 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | ci_hi | 0.16029529033016554 |
| T2.308 | M3FD-N · m3fdN · R2-sym (khám phá) · dists | n_units | 34 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | n_seeds | 2 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | mean | 0.18254473883612657 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | sd | 0.0011912279245583478 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | level_seedavg | 0.18254473883612657 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | ci_lo | 0.16633122200627182 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | ci_hi | 0.20002148652836593 |
| T2.309 | M3FD-N · m3fdN · R2-sym (khám phá) · lpips | n_units | 34 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | n_seeds | 2 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | mean | 23.88174274089312 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | sd | 0.03353835366288145 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | level_seedavg | 23.88174274089312 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | ci_lo | 23.00203549571871 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | ci_hi | 24.76704509846684 |
| T2.310 | M3FD-N · m3fdN · R2-sym (khám phá) · psnr | n_units | 34 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | n_seeds | 2 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | mean | 0.31 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | sd | 0.07071067811865474 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 0.31 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | ci_lo | 0.18085106382978725 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | ci_hi | 0.4636931818181815 |
| T2.311 | M3FD-N · m3fdN · R2-sym (khám phá) · false_hot_per_img | n_units | 24 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | n_seeds | 2 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | mean | 0.9200210342194037 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | sd | 0.018767311312719033 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | level_seedavg | 0.9179938720699589 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | ci_lo | 0.8717308567036828 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | ci_hi | 0.954326482406155 |
| T2.312 | M3FD-N · m3fdN · R2-sym (khám phá) · hot_precision | n_units | 23 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | n_seeds | 2 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | mean | 0.8010204081632653 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | sd | 0.01443075063646009 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | level_seedavg | 0.8010204081632653 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | ci_lo | 0.757655565293602 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | ci_hi | 0.842543890400202 |
| T2.313 | M3FD-N · m3fdN · E2c-R2 · recall_person | n_units | 29 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | n_seeds | 2 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | mean | 0.6266666666666667 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | sd | 0.03771236166328254 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | level_seedavg | 0.6266666666666667 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | ci_lo | 0.5166598360655739 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | ci_hi | 0.7386563700384122 |
| T2.314 | M3FD-N · m3fdN · E2c-R2 · recall_vehicle | n_units | 18 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | n_seeds | 2 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | mean | 0.9363993456125347 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | sd | 3.2616871311489485e-05 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | level_seedavg | 0.9363993456125347 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | ci_lo | 0.9251565020338959 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | ci_hi | 0.9462129524555563 |
| T2.315 | M3FD-N · m3fdN · E2c-R2 · pearson | n_units | 34 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | n_seeds | 2 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | mean | 0.15315796968377665 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | sd | 0.0007117577660507717 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | level_seedavg | 0.15315796968377668 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | ci_lo | 0.14619505265559185 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | ci_hi | 0.16009860711431578 |
| T2.316 | M3FD-N · m3fdN · E2c-R2 · dists | n_units | 34 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | n_seeds | 2 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | mean | 0.1837186821632915 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | sd | 0.0008270068923922968 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | level_seedavg | 0.1837186821632915 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | ci_lo | 0.1668208685429657 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | ci_hi | 0.2014167269098417 |
| T2.317 | M3FD-N · m3fdN · E2c-R2 · lpips | n_units | 34 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | n_seeds | 2 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | mean | 24.468150285345097 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | sd | 0.004821620026364409 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | level_seedavg | 24.468150285345093 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | ci_lo | 23.655460295212468 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | ci_hi | 25.2838158288399 |
| T2.318 | M3FD-N · m3fdN · E2c-R2 · psnr | n_units | 34 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | n_seeds | 2 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | mean | 1.0 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | sd | 0.11313708498984763 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | level_seedavg | 1.0 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | ci_lo | 0.7037037037037037 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | ci_hi | 1.3077127659574468 |
| T2.319 | M3FD-N · m3fdN · E2c-R2 · false_hot_per_img | n_units | 24 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | n_seeds | 2 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | mean | 0.840973782301371 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | sd | 0.011305563367773748 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | level_seedavg | 0.837342902774825 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | ci_lo | 0.7870693787208678 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | ci_hi | 0.8850875500476831 |
| T2.320 | M3FD-N · m3fdN · E2c-R2 · hot_precision | n_units | 23 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 2 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.8112244897959183 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.01443075063646017 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.8112244897959183 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.7717291887592789 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.8502723774301564 |
| T2.321 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 29 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_seeds | 2 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | mean | 0.6333333333333333 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | sd | 0.028284271247461926 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | level_seedavg | 0.6333333333333333 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_lo | 0.519987012987013 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | ci_hi | 0.7441925064599483 |
| T2.322 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · recall_vehicle | n_units | 18 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 2 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.9425058790466979 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | sd | 2.6957278122994415e-05 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.9425058790466978 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.9327946932640764 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.9506666483936831 |
| T2.323 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · pearson | n_units | 34 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 2 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | mean | 0.1523208769015324 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | sd | 0.0006809021102890811 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.1523208769015324 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.1453996705547685 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.15933855415639897 |
| T2.324 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · dists | n_units | 34 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 2 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.17991988926574037 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.0010771356251421769 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.17991988926574035 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.1636739573136486 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.19695511468105598 |
| T2.325 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · lpips | n_units | 34 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 2 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | mean | 24.853474788168576 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.002233794430591885 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 24.853474788168576 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 24.079846662976124 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 25.652191949125694 |
| T2.326 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · psnr | n_units | 34 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 2 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 0.31000000000000005 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.042426406871192854 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 0.31 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 0.18364894034536894 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 0.4574468085106383 |
| T2.327 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 24 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 2 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.9199798616238835 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.016030649692514228 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.9179938720699591 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.8724225333906456 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.954938742602095 |
| T2.328 | M3FD-N · m3fdN · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 23 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | n_seeds | 2 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | mean | 0.8112244897959183 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | sd | 0.01443075063646017 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.8112244897959183 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.7717291887592789 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.8502723774301564 |
| T2.329 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_person | n_units | 29 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | n_seeds | 2 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | mean | 0.6266666666666667 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | sd | 0.01885618083164131 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | level_seedavg | 0.6266666666666667 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | ci_lo | 0.5178493107769424 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | ci_hi | 0.7391380894060011 |
| T2.330 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · recall_vehicle | n_units | 18 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | n_seeds | 2 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | mean | 0.9423751622419472 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | sd | 9.421732352770007e-05 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.942375162241947 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | ci_lo | 0.9326439457001942 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | ci_hi | 0.9505322534253527 |
| T2.331 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · pearson | n_units | 34 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | n_seeds | 2 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | mean | 0.15231436049496686 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | sd | 0.0007112223449752393 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | level_seedavg | 0.15231436049496686 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | ci_lo | 0.14539748517860393 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | ci_hi | 0.15936427575492754 |
| T2.332 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · dists | n_units | 34 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | n_seeds | 2 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | mean | 0.18011697519708564 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | sd | 0.0008524551335065974 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.18011697519708564 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | ci_lo | 0.16378169158884687 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | ci_hi | 0.19721220069468115 |
| T2.333 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · lpips | n_units | 34 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | n_seeds | 2 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | mean | 24.84197889408263 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | sd | 0.007012152302195548 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | level_seedavg | 24.841978894082633 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | ci_lo | 24.07216472418185 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | ci_hi | 25.640082203255886 |
| T2.334 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · psnr | n_units | 34 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 2 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | mean | 0.35 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.042426406871192854 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 0.35 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 0.20452441077441078 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 0.5227272727272727 |
| T2.335 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 24 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | n_seeds | 2 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | mean | 0.9224934485804052 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | sd | 0.012219702819271492 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.9206206836641619 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.881598253423725 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.954540971664476 |
| T2.336 | M3FD-N · m3fdN · E8 κ=3 (khám phá) · hot_precision | n_units | 23 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | n_seeds | 10 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | mean | 0.19653465346534654 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | sd | 0.02139494786582567 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | level_seedavg | 0.19653465346534654 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | ci_lo | 0.1529195852836241 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | ci_hi | 0.2482670275383645 |
| T2.337 | KAIST-N · kaistN · TG · recall_person | n_units | 54 |
| T2.338 | KAIST-N · kaistN · TG · pearson | n_seeds | 10 |
| T2.338 | KAIST-N · kaistN · TG · pearson | mean | 0.23680749255796965 |
| T2.338 | KAIST-N · kaistN · TG · pearson | sd | 0.0018300091119808092 |
| T2.338 | KAIST-N · kaistN · TG · pearson | level_seedavg | 0.23680749255796965 |
| T2.338 | KAIST-N · kaistN · TG · pearson | ci_lo | 0.19516911755690933 |
| T2.338 | KAIST-N · kaistN · TG · pearson | ci_hi | 0.2755385142900691 |
| T2.338 | KAIST-N · kaistN · TG · pearson | n_units | 82 |
| T2.339 | KAIST-N · kaistN · TG · dists | n_seeds | 10 |
| T2.339 | KAIST-N · kaistN · TG · dists | mean | 0.30703279631833236 |
| T2.339 | KAIST-N · kaistN · TG · dists | sd | 0.00028400331138530975 |
| T2.339 | KAIST-N · kaistN · TG · dists | level_seedavg | 0.30703279631833236 |
| T2.339 | KAIST-N · kaistN · TG · dists | ci_lo | 0.30181861185726566 |
| T2.339 | KAIST-N · kaistN · TG · dists | ci_hi | 0.31212217628946404 |
| T2.339 | KAIST-N · kaistN · TG · dists | n_units | 82 |
| T2.340 | KAIST-N · kaistN · TG · lpips | n_seeds | 10 |
| T2.340 | KAIST-N · kaistN · TG · lpips | mean | 0.4601112478598952 |
| T2.340 | KAIST-N · kaistN · TG · lpips | sd | 0.0006850788902492005 |
| T2.340 | KAIST-N · kaistN · TG · lpips | level_seedavg | 0.46011124785989527 |
| T2.340 | KAIST-N · kaistN · TG · lpips | ci_lo | 0.4504186351831402 |
| T2.340 | KAIST-N · kaistN · TG · lpips | ci_hi | 0.4696785838984872 |
| T2.340 | KAIST-N · kaistN · TG · lpips | n_units | 82 |
| T2.341 | KAIST-N · kaistN · TG · psnr | n_seeds | 10 |
| T2.341 | KAIST-N · kaistN · TG · psnr | mean | 14.760211509911944 |
| T2.341 | KAIST-N · kaistN · TG · psnr | sd | 0.02694146978985681 |
| T2.341 | KAIST-N · kaistN · TG · psnr | level_seedavg | 14.760211509911942 |
| T2.341 | KAIST-N · kaistN · TG · psnr | ci_lo | 14.38828450082627 |
| T2.341 | KAIST-N · kaistN · TG · psnr | ci_hi | 15.16263327234373 |
| T2.341 | KAIST-N · kaistN · TG · psnr | n_units | 82 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | n_seeds | 10 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | mean | 0.6296116504854369 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | sd | 0.039902400803023146 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | level_seedavg | 0.6296116504854369 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | ci_lo | 0.461464211528475 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | ci_hi | 0.8226838738368909 |
| T2.342 | KAIST-N · kaistN · TG · false_hot_per_img | n_units | 76 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | n_seeds | 10 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | mean | 0.23875501368899799 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | sd | 0.03488932649209229 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | level_seedavg | 0.14517857142857143 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | ci_lo | 0.10950516502897456 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | ci_hi | 0.18801858813700917 |
| T2.343 | KAIST-N · kaistN · TG · hot_precision | n_units | 12 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | n_seeds | 4 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | mean | 0.36138613861386143 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | sd | 0.018076652062876765 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | level_seedavg | 0.3613861386138614 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | ci_lo | 0.28994800615693017 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | ci_hi | 0.43182115659209896 |
| T2.344 | KAIST-N · kaistN · B (TherA-B) · recall_person | n_units | 54 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | n_seeds | 4 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | mean | 0.7276004220463378 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | sd | 0.00419449457352363 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | level_seedavg | 0.7276004220463379 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | ci_lo | 0.702270374501963 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | ci_hi | 0.7514889320868166 |
| T2.345 | KAIST-N · kaistN · B (TherA-B) · pearson | n_units | 82 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | n_seeds | 4 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | mean | 0.19343277929971614 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | sd | 0.000590231123930467 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | level_seedavg | 0.19343277929971617 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | ci_lo | 0.18957598290600683 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | ci_hi | 0.1972571251413711 |
| T2.346 | KAIST-N · kaistN · B (TherA-B) · dists | n_units | 82 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | n_seeds | 4 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | mean | 0.22794953018116457 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | sd | 0.0014448270177555558 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | level_seedavg | 0.22794953018116454 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | ci_lo | 0.2212196537729619 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | ci_hi | 0.23487269449325385 |
| T2.347 | KAIST-N · kaistN · B (TherA-B) · lpips | n_units | 82 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | n_seeds | 4 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | mean | 27.34947549475553 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | sd | 0.03820632286463596 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | level_seedavg | 27.349475494755534 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | ci_lo | 26.94006074006987 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | ci_hi | 27.72659276558668 |
| T2.348 | KAIST-N · kaistN · B (TherA-B) · psnr | n_units | 82 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | n_seeds | 4 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | mean | 3.12621359223301 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | sd | 0.07145437594116377 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | level_seedavg | 3.1262135922330097 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | ci_lo | 2.7130186740964737 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | ci_hi | 3.51845557582074 |
| T2.349 | KAIST-N · kaistN · B (TherA-B) · false_hot_per_img | n_units | 76 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | n_seeds | 4 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | mean | 0.5847355918288573 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | sd | 0.008408197258326585 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | level_seedavg | 0.5826538560768438 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | ci_lo | 0.5444475910163507 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | ci_hi | 0.6228066594350052 |
| T2.350 | KAIST-N · kaistN · B (TherA-B) · hot_precision | n_units | 72 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | n_seeds | 4 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | mean | 0.3341584158415842 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | sd | 0.029287523678710972 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | level_seedavg | 0.3341584158415842 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | ci_lo | 0.2655352098466505 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | ci_hi | 0.40430801159790974 |
| T2.351 | KAIST-N · kaistN · R2 · recall_person | n_units | 54 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | n_seeds | 4 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | mean | 0.5994435838933039 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | sd | 0.002863066919578573 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | level_seedavg | 0.5994435838933039 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | ci_lo | 0.572006926203312 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | ci_hi | 0.625699926856448 |
| T2.352 | KAIST-N · kaistN · R2 · pearson | n_units | 82 |
| T2.353 | KAIST-N · kaistN · R2 · dists | n_seeds | 4 |
| T2.353 | KAIST-N · kaistN · R2 · dists | mean | 0.2629817013939222 |
| T2.353 | KAIST-N · kaistN · R2 · dists | sd | 0.00028750069167488967 |
| T2.353 | KAIST-N · kaistN · R2 · dists | level_seedavg | 0.2629817013939222 |
| T2.353 | KAIST-N · kaistN · R2 · dists | ci_lo | 0.25805819449761025 |
| T2.353 | KAIST-N · kaistN · R2 · dists | ci_hi | 0.2677655787057995 |
| T2.353 | KAIST-N · kaistN · R2 · dists | n_units | 82 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | n_seeds | 4 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | mean | 0.3696267750424644 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | sd | 0.0012185428789654985 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | level_seedavg | 0.36962677504246433 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | ci_lo | 0.3590435319501362 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | ci_hi | 0.38104996855299533 |
| T2.354 | KAIST-N · kaistN · R2 · lpips | n_units | 82 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | n_seeds | 4 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | mean | 15.406262652856224 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | sd | 0.035959493034501445 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | level_seedavg | 15.406262652856222 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | ci_lo | 15.00998396489895 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | ci_hi | 15.82185247853056 |
| T2.355 | KAIST-N · kaistN · R2 · psnr | n_units | 82 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | n_seeds | 4 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | mean | 1.2512135922330097 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | sd | 0.05843754297651901 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | level_seedavg | 1.2512135922330097 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | ci_lo | 1.003588089542037 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | ci_hi | 1.502405024509804 |
| T2.356 | KAIST-N · kaistN · R2 · false_hot_per_img | n_units | 76 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | n_seeds | 4 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | mean | 0.5834532705832703 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | sd | 0.0183580159871998 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | level_seedavg | 0.5764826238576238 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | ci_lo | 0.5259319884657486 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | ci_hi | 0.6267994553671635 |
| T2.357 | KAIST-N · kaistN · R2 · hot_precision | n_units | 68 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | n_seeds | 4 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | mean | 0.3341584158415842 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | sd | 0.029287523678710972 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | level_seedavg | 0.3341584158415842 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | ci_lo | 0.2655352098466505 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | ci_hi | 0.40430801159790974 |
| T2.358 | KAIST-N · kaistN · R2-sym (khám phá) · recall_person | n_units | 54 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | n_seeds | 4 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | mean | 0.5993476576094368 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | sd | 0.0028648261827040147 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | level_seedavg | 0.5993476576094366 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | ci_lo | 0.5718662714317906 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | ci_hi | 0.6256190914498411 |
| T2.359 | KAIST-N · kaistN · R2-sym (khám phá) · pearson | n_units | 82 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | n_seeds | 4 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | mean | 0.23170399491985638 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | sd | 0.00031965507450559485 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | level_seedavg | 0.23170399491985638 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | ci_lo | 0.22679082469129172 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | ci_hi | 0.23693197313513534 |
| T2.360 | KAIST-N · kaistN · R2-sym (khám phá) · dists | n_units | 82 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | n_seeds | 4 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | mean | 0.29578252445595954 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | sd | 0.0013118805585081816 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | level_seedavg | 0.2957825244559596 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | ci_lo | 0.28805481975809494 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | ci_hi | 0.30374948246575983 |
| T2.361 | KAIST-N · kaistN · R2-sym (khám phá) · lpips | n_units | 82 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | n_seeds | 4 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | mean | 20.30103714504899 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | sd | 0.04412773819808955 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | level_seedavg | 20.30103714504899 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | ci_lo | 19.937107252798125 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | ci_hi | 20.66976514723904 |
| T2.362 | KAIST-N · kaistN · R2-sym (khám phá) · psnr | n_units | 82 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | n_seeds | 4 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | mean | 1.245145631067961 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | sd | 0.07690766756191686 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | level_seedavg | 1.2451456310679612 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | ci_lo | 0.9987663480885313 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | ci_hi | 1.4953482063253714 |
| T2.363 | KAIST-N · kaistN · R2-sym (khám phá) · false_hot_per_img | n_units | 76 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | n_seeds | 4 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | mean | 0.5850483030014972 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | sd | 0.016821870957165266 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | level_seedavg | 0.5795183982683982 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | ci_lo | 0.5304520694334447 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | ci_hi | 0.6294844201026265 |
| T2.364 | KAIST-N · kaistN · R2-sym (khám phá) · hot_precision | n_units | 68 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | n_seeds | 4 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | mean | 0.3353960396039604 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | sd | 0.030349132273514063 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | level_seedavg | 0.3353960396039604 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | ci_lo | 0.2662481617647059 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | ci_hi | 0.4040162790697674 |
| T2.365 | KAIST-N · kaistN · E2c-R2 · recall_person | n_units | 54 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | n_seeds | 4 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | mean | 0.5992695584049308 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | sd | 0.0029345841101211124 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | level_seedavg | 0.5992695584049306 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | ci_lo | 0.5718583765740604 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | ci_hi | 0.625579354509401 |
| T2.366 | KAIST-N · kaistN · E2c-R2 · pearson | n_units | 82 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | n_seeds | 4 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | mean | 0.26294457719971737 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | sd | 0.00025617304791667345 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | level_seedavg | 0.26294457719971737 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | ci_lo | 0.2580524955209742 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | ci_hi | 0.2677729618632219 |
| T2.367 | KAIST-N · kaistN · E2c-R2 · dists | n_units | 82 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | n_seeds | 4 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | mean | 0.37050036564469335 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | sd | 0.001207681693618746 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | level_seedavg | 0.37050036564469335 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | ci_lo | 0.3599061485502958 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | ci_hi | 0.3819595832192681 |
| T2.368 | KAIST-N · kaistN · E2c-R2 · lpips | n_units | 82 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | n_seeds | 4 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | mean | 15.39904618693353 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | sd | 0.03594774472576696 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | level_seedavg | 15.39904618693353 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | ci_lo | 15.002640324527167 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | ci_hi | 15.81505684739371 |
| T2.369 | KAIST-N · kaistN · E2c-R2 · psnr | n_units | 82 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | n_seeds | 4 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | mean | 1.387135922330097 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | sd | 0.09365913292026568 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | level_seedavg | 1.3871359223300972 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | ci_lo | 1.1408376252540118 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | ci_hi | 1.6345614495798317 |
| T2.370 | KAIST-N · kaistN · E2c-R2 · false_hot_per_img | n_units | 76 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | n_seeds | 4 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | mean | 0.5753162358753152 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | sd | 0.01854357645055713 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | level_seedavg | 0.5804530593445687 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | ci_lo | 0.5354654540255358 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | ci_hi | 0.6250545405143333 |
| T2.371 | KAIST-N · kaistN · E2c-R2 · hot_precision | n_units | 68 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | n_seeds | 4 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | mean | 0.3341584158415842 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | sd | 0.029287523678710972 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | level_seedavg | 0.3341584158415842 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | ci_lo | 0.2655352098466505 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | ci_hi | 0.40430801159790974 |
| T2.372 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · recall_person | n_units | 54 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | n_seeds | 4 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | mean | 0.5994435838933039 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | sd | 0.002863066919578573 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | level_seedavg | 0.5994435838933039 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | ci_lo | 0.572006926203312 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | ci_hi | 0.625699926856448 |
| T2.373 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · pearson | n_units | 82 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | n_seeds | 4 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | mean | 0.2629817013939222 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | sd | 0.00028750069167488967 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | level_seedavg | 0.2629817013939222 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | ci_lo | 0.25805819449761025 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | ci_hi | 0.2677655787057995 |
| T2.374 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · dists | n_units | 82 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | n_seeds | 4 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | mean | 0.3696267750424644 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | sd | 0.0012185428789654985 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | level_seedavg | 0.36962677504246433 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | ci_lo | 0.3590435319501362 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | ci_hi | 0.38104996855299533 |
| T2.375 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · lpips | n_units | 82 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | n_seeds | 4 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | mean | 15.406262652856224 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | sd | 0.035959493034501445 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | level_seedavg | 15.406262652856222 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | ci_lo | 15.00998396489895 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | ci_hi | 15.82185247853056 |
| T2.376 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · psnr | n_units | 82 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_seeds | 4 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | mean | 1.2512135922330097 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | sd | 0.05843754297651901 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | level_seedavg | 1.2512135922330097 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_lo | 1.003588089542037 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | ci_hi | 1.502405024509804 |
| T2.377 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · false_hot_per_img | n_units | 76 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | n_seeds | 4 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | mean | 0.5834532705832703 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | sd | 0.0183580159871998 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | level_seedavg | 0.5764826238576238 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | ci_lo | 0.5259319884657486 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | ci_hi | 0.6267994553671635 |
| T2.378 | KAIST-N · kaistN · E8 (κ*=∞) ≡ R2 · hot_precision | n_units | 68 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | n_seeds | 4 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | mean | 0.33663366336633666 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | sd | 0.031569515626582494 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | level_seedavg | 0.33663366336633666 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | ci_lo | 0.267757492962411 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | ci_hi | 0.40625384852216745 |
| T2.379 | KAIST-N · kaistN · E8 κ=3 (khám phá) · recall_person | n_units | 54 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | n_seeds | 4 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | mean | 0.5990530525829454 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | sd | 0.002848609722764434 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | level_seedavg | 0.5990530525829454 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | ci_lo | 0.57166559618455 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | ci_hi | 0.6252973166604925 |
| T2.380 | KAIST-N · kaistN · E8 κ=3 (khám phá) · pearson | n_units | 82 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | n_seeds | 4 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | mean | 0.26284587997943165 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | sd | 0.0002840376333735874 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | level_seedavg | 0.26284587997943165 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | ci_lo | 0.2580178345439833 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | ci_hi | 0.26762342523682286 |
| T2.381 | KAIST-N · kaistN · E8 κ=3 (khám phá) · dists | n_units | 82 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | n_seeds | 4 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | mean | 0.3708048103377223 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | sd | 0.0012592207094204084 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | level_seedavg | 0.3708048103377223 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | ci_lo | 0.36029271250198375 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | ci_hi | 0.3821619966328115 |
| T2.382 | KAIST-N · kaistN · E8 κ=3 (khám phá) · lpips | n_units | 82 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | n_seeds | 4 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | mean | 15.401505411683022 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | sd | 0.03596741034117994 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | level_seedavg | 15.401505411683024 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | ci_lo | 15.005586013425585 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | ci_hi | 15.817157844397208 |
| T2.383 | KAIST-N · kaistN · E8 κ=3 (khám phá) · psnr | n_units | 82 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | n_seeds | 4 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | mean | 1.5109223300970873 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | sd | 0.0635872919842348 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | level_seedavg | 1.5109223300970873 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | ci_lo | 1.2388393707159178 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | ci_hi | 1.7881795571245185 |
| T2.384 | KAIST-N · kaistN · E8 κ=3 (khám phá) · false_hot_per_img | n_units | 76 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | n_seeds | 4 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | mean | 0.5867499012434352 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | sd | 0.019656603397012203 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | level_seedavg | 0.5776583607155897 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | ci_lo | 0.5322806027402436 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | ci_hi | 0.6227787469159718 |
| T2.385 | KAIST-N · kaistN · E8 κ=3 (khám phá) · hot_precision | n_units | 69 |

## T3_rules_vs_R2.csv (158 dòng)

Nguồn: P4/P7/stats_cp3/<tag>/deltas.csv (ref = R2: delta, ci_lo, ci_hi) + criteria.csv + holm.csv (p_holm)

| # | khóa | trường | giá trị |
|---|---|---|---|
| T3.1 | MSRS · msrs · B | d_recall_person | -0.041988950276243095 |
| T3.1 | MSRS · msrs · B | d_recall_person_lo | -0.0815811403508772 |
| T3.1 | MSRS · msrs · B | d_recall_person_hi | -0.0034308155080213943 |
| T3.1 | MSRS · msrs · B | d_recall_vehicle | -0.09117647058823529 |
| T3.1 | MSRS · msrs · B | d_recall_vehicle_lo | -0.1900294117647059 |
| T3.1 | MSRS · msrs · B | d_recall_vehicle_hi | 0.018750000000000003 |
| T3.1 | MSRS · msrs · B | d_pearson | -0.13225912828957959 |
| T3.1 | MSRS · msrs · B | d_pearson_lo | -0.14984451270025861 |
| T3.1 | MSRS · msrs · B | d_pearson_hi | -0.115839493025009 |
| T3.1 | MSRS · msrs · B | d_dists | 0.019689331431778107 |
| T3.1 | MSRS · msrs · B | d_dists_lo | 0.013629218627299584 |
| T3.1 | MSRS · msrs · B | d_dists_hi | 0.025812824520529524 |
| T3.1 | MSRS · msrs · B | d_false_hot_per_img | 1.8459183673469386 |
| T3.1 | MSRS · msrs · B | d_false_hot_per_img_lo | 1.4224489795918371 |
| T3.1 | MSRS · msrs · B | d_false_hot_per_img_hi | 2.2948979591836736 |
| T3.1 | MSRS · msrs · B | d_psnr | -2.8411801132272734 |
| T3.1 | MSRS · msrs · B | d_psnr_lo | -3.205280578868444 |
| T3.1 | MSRS · msrs · B | d_psnr_hi | -2.503093786108715 |
| T3.1 | MSRS · msrs · B | c1_4_vs_TG | False |
| T3.1 | MSRS · msrs · B | c5_i | False |
| T3.1 | MSRS · msrs · B | c5_ii | False |
| T3.1 | MSRS · msrs · B | c5_better_than_R2 | False |
| T3.1 | MSRS · msrs · B | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.2 | MSRS · msrs · Bp | d_recall_person | -0.04143646408839779 |
| T3.2 | MSRS · msrs · Bp | d_recall_person_lo | -0.08057468671679198 |
| T3.2 | MSRS · msrs · Bp | d_recall_person_hi | -0.003198964497041454 |
| T3.2 | MSRS · msrs · Bp | d_recall_vehicle | -0.07647058823529411 |
| T3.2 | MSRS · msrs · Bp | d_recall_vehicle_lo | -0.16766640866873067 |
| T3.2 | MSRS · msrs · Bp | d_recall_vehicle_hi | 0.024261363636363532 |
| T3.2 | MSRS · msrs · Bp | d_pearson | -0.13173413444777232 |
| T3.2 | MSRS · msrs · Bp | d_pearson_lo | -0.14877920613917925 |
| T3.2 | MSRS · msrs · Bp | d_pearson_hi | -0.11558885045549877 |
| T3.2 | MSRS · msrs · Bp | d_dists | 0.012135792548964625 |
| T3.2 | MSRS · msrs · Bp | d_dists_lo | 0.00808052695831474 |
| T3.2 | MSRS · msrs · Bp | d_dists_hi | 0.0161878672282712 |
| T3.2 | MSRS · msrs · Bp | d_false_hot_per_img | 1.883673469387755 |
| T3.2 | MSRS · msrs · Bp | d_false_hot_per_img_lo | 1.460204081632653 |
| T3.2 | MSRS · msrs · Bp | d_false_hot_per_img_hi | 2.3346938775510204 |
| T3.2 | MSRS · msrs · Bp | d_psnr | -1.5195102888140675 |
| T3.2 | MSRS · msrs · Bp | d_psnr_lo | -1.687047914298123 |
| T3.2 | MSRS · msrs · Bp | d_psnr_hi | -1.3588320359114168 |
| T3.2 | MSRS · msrs · Bp | c1_4_vs_TG | False |
| T3.2 | MSRS · msrs · Bp | c5_i | False |
| T3.2 | MSRS · msrs · Bp | c5_ii | False |
| T3.2 | MSRS · msrs · Bp | c5_better_than_R2 | False |
| T3.2 | MSRS · msrs · Bp | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_recall_person | -0.10939226519337016 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_recall_person_lo | -0.1505683450888192 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_recall_person_hi | -0.06949562883435584 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_recall_vehicle | -0.09705882352941175 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_recall_vehicle_lo | -0.19312434691745037 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_recall_vehicle_hi | -0.002941176470588236 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_pearson | -0.028699457467990803 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_pearson_lo | -0.04038128788066036 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_pearson_hi | -0.0168254632545402 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_dists | -0.0026547511418660488 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_dists_lo | -0.0057437335704865105 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_dists_hi | 0.000473034625150713 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_false_hot_per_img | -0.4989795918367347 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_false_hot_per_img_lo | -0.8183928571428568 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_false_hot_per_img_hi | -0.19183673469387752 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_psnr | -0.45341584627773457 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_psnr_lo | -0.5774930318896364 |
| T3.3 | MSRS · msrs · E1_a0.1 | d_psnr_hi | -0.32835711295756526 |
| T3.3 | MSRS · msrs · E1_a0.1 | c1_4_vs_TG | True |
| T3.3 | MSRS · msrs · E1_a0.1 | c5_i | True |
| T3.3 | MSRS · msrs · E1_a0.1 | c5_ii | False |
| T3.3 | MSRS · msrs · E1_a0.1 | c5_better_than_R2 | False |
| T3.3 | MSRS · msrs · E1_a0.1 | holm_family | D24 registered |
| T3.3 | MSRS · msrs · E1_a0.1 | p_holm_recall_person | 0.0 |
| T3.3 | MSRS · msrs · E1_a0.1 | p_holm_false_hot | 0.0 |
| T3.3 | MSRS · msrs · E1_a0.1 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_recall_person | -0.06187845303867403 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_recall_person_lo | -0.0928247967160823 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_recall_person_hi | -0.031248319892473127 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_recall_vehicle | -0.029411764705882346 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_recall_vehicle_lo | -0.1029434046345811 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_recall_vehicle_hi | 0.0382471537001897 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_pearson | -0.011067801337694354 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_pearson_lo | -0.02039970472679479 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_pearson_hi | -0.001513838721228197 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_dists | -0.0013611085560857024 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_dists_lo | -0.0037569025949555977 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_dists_hi | 0.001170969546652165 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_false_hot_per_img | -0.6285714285714287 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_false_hot_per_img_lo | -0.9112500000000001 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_false_hot_per_img_hi | -0.3642602040816328 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_psnr | -0.18348036090863293 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_psnr_lo | -0.27951211392762576 |
| T3.4 | MSRS · msrs · E1_a0.2 | d_psnr_hi | -0.08250226228840521 |
| T3.4 | MSRS · msrs · E1_a0.2 | c1_4_vs_TG | True |
| T3.4 | MSRS · msrs · E1_a0.2 | c5_i | True |
| T3.4 | MSRS · msrs · E1_a0.2 | c5_ii | False |
| T3.4 | MSRS · msrs · E1_a0.2 | c5_better_than_R2 | False |
| T3.4 | MSRS · msrs · E1_a0.2 | holm_family | D24 registered |
| T3.4 | MSRS · msrs · E1_a0.2 | p_holm_recall_person | 0.0 |
| T3.4 | MSRS · msrs · E1_a0.2 | p_holm_false_hot | 0.0 |
| T3.4 | MSRS · msrs · E1_a0.2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_recall_person | -0.030939226519337015 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_recall_person_lo | -0.05166761363636364 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_recall_person_hi | -0.010937286543715844 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_recall_vehicle | -0.0088235294117647 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_recall_vehicle_lo | -0.0606060606060606 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_recall_vehicle_hi | 0.04119544592030352 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_pearson | 0.0008776488226601589 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_pearson_lo | -0.005775820581651307 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_pearson_hi | 0.007647618199154037 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_dists | -0.000848870090886849 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_dists_lo | -0.002553355754638206 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_dists_hi | 0.0010309105320852612 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_false_hot_per_img | -0.6040816326530613 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_false_hot_per_img_lo | -0.8408418367346937 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_false_hot_per_img_hi | -0.38875000000000026 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_psnr | -0.012886638512762253 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_psnr_lo | -0.08099069795108821 |
| T3.5 | MSRS · msrs · E1_a0.3 | d_psnr_hi | 0.05850250434122008 |
| T3.5 | MSRS · msrs · E1_a0.3 | c1_4_vs_TG | True |
| T3.5 | MSRS · msrs · E1_a0.3 | c5_i | True |
| T3.5 | MSRS · msrs · E1_a0.3 | c5_ii | False |
| T3.5 | MSRS · msrs · E1_a0.3 | c5_better_than_R2 | False |
| T3.5 | MSRS · msrs · E1_a0.3 | holm_family | D24 registered |
| T3.5 | MSRS · msrs · E1_a0.3 | p_holm_recall_person | 0.024 |
| T3.5 | MSRS · msrs · E1_a0.3 | p_holm_false_hot | 0.0 |
| T3.5 | MSRS · msrs · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.6 | MSRS · msrs · E1_a0.4 | label | exploratory (D27) |
| T3.6 | MSRS · msrs · E1_a0.4 | d_recall_person | -0.00718232044198895 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_recall_person_lo | -0.017647058823529405 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_recall_person_hi | 0.0033721332922887395 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_recall_vehicle | -0.0058823529411764705 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_recall_vehicle_lo | -0.04242424242424242 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_recall_vehicle_hi | 0.028125000000000004 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_pearson | 0.005069904291706524 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_pearson_lo | 0.0015824041325997024 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_pearson_hi | 0.008621632202521635 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_dists | -0.0006221936268060384 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_dists_lo | -0.0014847251884385852 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_dists_hi | 0.00032404467058019505 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_false_hot_per_img | -0.37244897959183665 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_false_hot_per_img_lo | -0.5102551020408163 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_false_hot_per_img_hi | -0.23364795918367356 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_psnr | 0.04957847561148273 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_psnr_lo | 0.014086867495880971 |
| T3.6 | MSRS · msrs · E1_a0.4 | d_psnr_hi | 0.08562193072948585 |
| T3.6 | MSRS · msrs · E1_a0.4 | c1_4_vs_TG | True |
| T3.6 | MSRS · msrs · E1_a0.4 | c5_i | True |
| T3.6 | MSRS · msrs · E1_a0.4 | c5_ii | True |
| T3.6 | MSRS · msrs · E1_a0.4 | c5_better_than_R2 | True |
| T3.6 | MSRS · msrs · E1_a0.4 | holm_family | D27 exploratory |
| T3.6 | MSRS · msrs · E1_a0.4 | p_holm_recall_person | 0.202 |
| T3.6 | MSRS · msrs · E1_a0.4 | p_holm_false_hot | 0.0 |
| T3.6 | MSRS · msrs · E1_a0.4 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_recall_person | 0.0 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_recall_person_lo | -0.013954113528382096 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_recall_person_hi | 0.015980449393404334 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_recall_vehicle | 0.026470588235294117 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_recall_vehicle_lo | -0.006065340909090911 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_recall_vehicle_hi | 0.07143973214285709 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_pearson | -0.014482624408001655 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_pearson_lo | -0.018172483449862425 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_pearson_hi | -0.01089234562564643 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_dists | 0.0006807655298790968 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_dists_lo | -0.0003076922275176672 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_dists_hi | 0.0016724506405746027 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_false_hot_per_img | 0.363265306122449 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_false_hot_per_img_lo | 0.23874999999999996 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_false_hot_per_img_hi | 0.496938775510204 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_psnr | -0.15409945205542294 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_psnr_lo | -0.19047436982650642 |
| T3.7 | MSRS · msrs · E1_a0.6 | d_psnr_hi | -0.11806926662040519 |
| T3.7 | MSRS · msrs · E1_a0.6 | c1_4_vs_TG | True |
| T3.7 | MSRS · msrs · E1_a0.6 | c5_i | False |
| T3.7 | MSRS · msrs · E1_a0.6 | c5_ii | False |
| T3.7 | MSRS · msrs · E1_a0.6 | c5_better_than_R2 | False |
| T3.7 | MSRS · msrs · E1_a0.6 | holm_family | D24 registered |
| T3.7 | MSRS · msrs · E1_a0.6 | p_holm_recall_person | 1.0 |
| T3.7 | MSRS · msrs · E1_a0.6 | p_holm_false_hot | 0.0 |
| T3.7 | MSRS · msrs · E1_a0.6 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_recall_person | 0.004419889502762429 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_recall_person_lo | -0.015874279648165002 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_recall_person_hi | 0.026805449189985266 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_recall_vehicle | 0.01470588235294118 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_recall_vehicle_lo | -0.03611111111111112 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_recall_vehicle_hi | 0.07743699596774185 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_pearson | -0.037183475940926275 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_pearson_lo | -0.04461662407071654 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_pearson_hi | -0.030027811973731812 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_dists | 0.002566964853377571 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_dists_lo | 0.0007039366784144427 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_dists_hi | 0.004437359113271547 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_false_hot_per_img | 0.7346938775510204 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_false_hot_per_img_lo | 0.5040561224489796 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_false_hot_per_img_hi | 0.9714795918367344 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_psnr | -0.40125875467862826 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_psnr_lo | -0.47301052452511394 |
| T3.8 | MSRS · msrs · E1_a0.7 | d_psnr_hi | -0.33095004251590965 |
| T3.8 | MSRS · msrs · E1_a0.7 | c1_4_vs_TG | True |
| T3.8 | MSRS · msrs · E1_a0.7 | c5_i | False |
| T3.8 | MSRS · msrs · E1_a0.7 | c5_ii | False |
| T3.8 | MSRS · msrs · E1_a0.7 | c5_better_than_R2 | False |
| T3.8 | MSRS · msrs · E1_a0.7 | holm_family | D24 registered |
| T3.8 | MSRS · msrs · E1_a0.7 | p_holm_recall_person | 1.0 |
| T3.8 | MSRS · msrs · E1_a0.7 | p_holm_false_hot | 0.0 |
| T3.8 | MSRS · msrs · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_recall_person | -0.0055248618784530384 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_recall_person_lo | -0.03022853441894893 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_recall_person_hi | 0.023304466031280495 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_recall_vehicle | -0.020588235294117636 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_recall_vehicle_lo | -0.09349844720496896 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_recall_vehicle_hi | 0.0613021821631878 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_pearson | -0.0659300020957607 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_pearson_lo | -0.07692399670502972 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_pearson_hi | -0.05545168041868581 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_dists | 0.004854485899412712 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_dists_lo | 0.0021434069338704454 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_dists_hi | 0.007511431759312033 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_false_hot_per_img | 1.126530612244898 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_false_hot_per_img_lo | 0.8173214285714285 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_false_hot_per_img_hi | 1.4643112244897958 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_psnr | -0.7237528038267623 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_psnr_lo | -0.8300676176330579 |
| T3.9 | MSRS · msrs · E1_a0.8 | d_psnr_hi | -0.6177662845983087 |
| T3.9 | MSRS · msrs · E1_a0.8 | c1_4_vs_TG | False |
| T3.9 | MSRS · msrs · E1_a0.8 | c5_i | False |
| T3.9 | MSRS · msrs · E1_a0.8 | c5_ii | False |
| T3.9 | MSRS · msrs · E1_a0.8 | c5_better_than_R2 | False |
| T3.9 | MSRS · msrs · E1_a0.8 | holm_family | D24 registered |
| T3.9 | MSRS · msrs · E1_a0.8 | p_holm_recall_person | 1.0 |
| T3.9 | MSRS · msrs · E1_a0.8 | p_holm_false_hot | 0.0 |
| T3.9 | MSRS · msrs · E1_a0.8 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_recall_person | -0.01988950276243094 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_recall_person_lo | -0.051852852852852856 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_recall_person_hi | 0.014285714285714285 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_recall_vehicle | -0.04705882352941177 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_recall_vehicle_lo | -0.1323529411764706 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_recall_vehicle_hi | 0.04691002155172395 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_pearson | -0.09816911053065899 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_pearson_lo | -0.11236584234067268 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_pearson_hi | -0.0847351421672352 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_dists | 0.008278906750841204 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_dists_lo | 0.004913820670980982 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_dists_hi | 0.011663179814207307 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_false_hot_per_img | 1.5510204081632653 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_false_hot_per_img_lo | 1.172423469387755 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_false_hot_per_img_hi | 1.96125 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_psnr | -1.1022873366644061 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_psnr_lo | -1.241354896083483 |
| T3.10 | MSRS · msrs · E1_a0.9 | d_psnr_hi | -0.9672807547706943 |
| T3.10 | MSRS · msrs · E1_a0.9 | c1_4_vs_TG | False |
| T3.10 | MSRS · msrs · E1_a0.9 | c5_i | False |
| T3.10 | MSRS · msrs · E1_a0.9 | c5_ii | False |
| T3.10 | MSRS · msrs · E1_a0.9 | c5_better_than_R2 | False |
| T3.10 | MSRS · msrs · E1_a0.9 | holm_family | D24 registered |
| T3.10 | MSRS · msrs · E1_a0.9 | p_holm_recall_person | 1.0 |
| T3.10 | MSRS · msrs · E1_a0.9 | p_holm_false_hot | 0.0 |
| T3.10 | MSRS · msrs · E1_a0.9 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.11 | MSRS · msrs · E2a-R2 | d_recall_person | -0.01988950276243094 |
| T3.11 | MSRS · msrs · E2a-R2 | d_recall_person_lo | -0.03491211745244003 |
| T3.11 | MSRS · msrs · E2a-R2 | d_recall_person_hi | -0.0074285714285714285 |
| T3.11 | MSRS · msrs · E2a-R2 | d_recall_vehicle | -0.011764705882352944 |
| T3.11 | MSRS · msrs · E2a-R2 | d_recall_vehicle_lo | -0.04411764705882353 |
| T3.11 | MSRS · msrs · E2a-R2 | d_recall_vehicle_hi | 0.02285714285714285 |
| T3.11 | MSRS · msrs · E2a-R2 | d_pearson | -0.02101136954151238 |
| T3.11 | MSRS · msrs · E2a-R2 | d_pearson_lo | -0.024703384432263376 |
| T3.11 | MSRS · msrs · E2a-R2 | d_pearson_hi | -0.017275152062171492 |
| T3.11 | MSRS · msrs · E2a-R2 | d_dists | -0.0011669326396215533 |
| T3.11 | MSRS · msrs · E2a-R2 | d_dists_lo | -0.0019647807896542705 |
| T3.11 | MSRS · msrs · E2a-R2 | d_dists_hi | -0.0004072085428400105 |
| T3.11 | MSRS · msrs · E2a-R2 | d_false_hot_per_img | 0.8683673469387755 |
| T3.11 | MSRS · msrs · E2a-R2 | d_false_hot_per_img_lo | 0.6509693877551019 |
| T3.11 | MSRS · msrs · E2a-R2 | d_false_hot_per_img_hi | 1.0928826530612243 |
| T3.11 | MSRS · msrs · E2a-R2 | d_psnr | -0.27862258943519314 |
| T3.11 | MSRS · msrs · E2a-R2 | d_psnr_lo | -0.3304498306271208 |
| T3.11 | MSRS · msrs · E2a-R2 | d_psnr_hi | -0.2297946145472807 |
| T3.11 | MSRS · msrs · E2a-R2 | c1_4_vs_TG | True |
| T3.11 | MSRS · msrs · E2a-R2 | c5_i | False |
| T3.11 | MSRS · msrs · E2a-R2 | c5_ii | False |
| T3.11 | MSRS · msrs · E2a-R2 | c5_better_than_R2 | False |
| T3.11 | MSRS · msrs · E2a-R2 | holm_family | D24 registered |
| T3.11 | MSRS · msrs · E2a-R2 | p_holm_recall_person | 0.013000000000000001 |
| T3.11 | MSRS · msrs · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.11 | MSRS · msrs · E2a-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.12 | MSRS · msrs · E2a-TG | d_recall_person | -0.1132596685082873 |
| T3.12 | MSRS · msrs · E2a-TG | d_recall_person_lo | -0.15223185703442133 |
| T3.12 | MSRS · msrs · E2a-TG | d_recall_person_hi | -0.0758060271646859 |
| T3.12 | MSRS · msrs · E2a-TG | d_recall_vehicle | -0.13823529411764707 |
| T3.12 | MSRS · msrs · E2a-TG | d_recall_vehicle_lo | -0.2555555555555556 |
| T3.12 | MSRS · msrs · E2a-TG | d_recall_vehicle_hi | -0.01611643145161298 |
| T3.12 | MSRS · msrs · E2a-TG | d_pearson | -0.04220467085200438 |
| T3.12 | MSRS · msrs · E2a-TG | d_pearson_lo | -0.05255116625962933 |
| T3.12 | MSRS · msrs · E2a-TG | d_pearson_hi | -0.031518884009287124 |
| T3.12 | MSRS · msrs · E2a-TG | d_dists | -0.0062605112182850765 |
| T3.12 | MSRS · msrs · E2a-TG | d_dists_lo | -0.009442728474026637 |
| T3.12 | MSRS · msrs · E2a-TG | d_dists_hi | -0.0030385779128188203 |
| T3.12 | MSRS · msrs · E2a-TG | d_false_hot_per_img | 0.85 |
| T3.12 | MSRS · msrs · E2a-TG | d_false_hot_per_img_lo | 0.6030357142857145 |
| T3.12 | MSRS · msrs · E2a-TG | d_false_hot_per_img_hi | 1.0877806122448979 |
| T3.12 | MSRS · msrs · E2a-TG | d_psnr | -0.7510704572782881 |
| T3.12 | MSRS · msrs · E2a-TG | d_psnr_lo | -0.8681362324791689 |
| T3.12 | MSRS · msrs · E2a-TG | d_psnr_hi | -0.6331963724042065 |
| T3.12 | MSRS · msrs · E2a-TG | c1_4_vs_TG | True |
| T3.12 | MSRS · msrs · E2a-TG | c5_i | False |
| T3.12 | MSRS · msrs · E2a-TG | c5_ii | False |
| T3.12 | MSRS · msrs · E2a-TG | c5_better_than_R2 | False |
| T3.12 | MSRS · msrs · E2a-TG | holm_family | D24 registered |
| T3.12 | MSRS · msrs · E2a-TG | p_holm_recall_person | 0.0 |
| T3.12 | MSRS · msrs · E2a-TG | p_holm_false_hot | 0.0 |
| T3.12 | MSRS · msrs · E2a-TG | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.13 | MSRS · msrs · E2b-R2 | d_recall_person | -0.006629834254143645 |
| T3.13 | MSRS · msrs · E2b-R2 | d_recall_person_lo | -0.025429846823166864 |
| T3.13 | MSRS · msrs · E2b-R2 | d_recall_person_hi | 0.012048495489495673 |
| T3.13 | MSRS · msrs · E2b-R2 | d_recall_vehicle | -0.005882352941176471 |
| T3.13 | MSRS · msrs · E2b-R2 | d_recall_vehicle_lo | -0.024999999999999998 |
| T3.13 | MSRS · msrs · E2b-R2 | d_recall_vehicle_hi | 0.012903225806451613 |
| T3.13 | MSRS · msrs · E2b-R2 | d_pearson | -0.02393216914902568 |
| T3.13 | MSRS · msrs · E2b-R2 | d_pearson_lo | -0.029225541130585203 |
| T3.13 | MSRS · msrs · E2b-R2 | d_pearson_hi | -0.01896190896765704 |
| T3.13 | MSRS · msrs · E2b-R2 | d_dists | -0.0017527581072178027 |
| T3.13 | MSRS · msrs · E2b-R2 | d_dists_lo | -0.0028644504291670653 |
| T3.13 | MSRS · msrs · E2b-R2 | d_dists_hi | -0.0007117256015336428 |
| T3.13 | MSRS · msrs · E2b-R2 | d_false_hot_per_img | 1.9234693877551021 |
| T3.13 | MSRS · msrs · E2b-R2 | d_false_hot_per_img_lo | 1.5652806122448981 |
| T3.13 | MSRS · msrs · E2b-R2 | d_false_hot_per_img_hi | 2.3071683673469385 |
| T3.13 | MSRS · msrs · E2b-R2 | d_psnr | -0.38846539960713267 |
| T3.13 | MSRS · msrs · E2b-R2 | d_psnr_lo | -0.45707483904220003 |
| T3.13 | MSRS · msrs · E2b-R2 | d_psnr_hi | -0.32107993921390265 |
| T3.13 | MSRS · msrs · E2b-R2 | c1_4_vs_TG | False |
| T3.13 | MSRS · msrs · E2b-R2 | c5_i | False |
| T3.13 | MSRS · msrs · E2b-R2 | c5_ii | False |
| T3.13 | MSRS · msrs · E2b-R2 | c5_better_than_R2 | False |
| T3.13 | MSRS · msrs · E2b-R2 | holm_family | D24 registered |
| T3.13 | MSRS · msrs · E2b-R2 | p_holm_recall_person | 1.0 |
| T3.13 | MSRS · msrs · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.13 | MSRS · msrs · E2b-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.14 | MSRS · msrs · E2b-TG | d_recall_person | -0.036464088397790057 |
| T3.14 | MSRS · msrs · E2b-TG | d_recall_person_lo | -0.06587456235070842 |
| T3.14 | MSRS · msrs · E2b-TG | d_recall_person_hi | -0.009676125582197694 |
| T3.14 | MSRS · msrs · E2b-TG | d_recall_vehicle | -0.12647058823529414 |
| T3.14 | MSRS · msrs · E2b-TG | d_recall_vehicle_lo | -0.23428383458646618 |
| T3.14 | MSRS · msrs · E2b-TG | d_recall_vehicle_hi | -0.006890804597701173 |
| T3.14 | MSRS · msrs · E2b-TG | d_pearson | -0.03506907724099312 |
| T3.14 | MSRS · msrs · E2b-TG | d_pearson_lo | -0.044611812771362926 |
| T3.14 | MSRS · msrs · E2b-TG | d_pearson_hi | -0.025486418312383286 |
| T3.14 | MSRS · msrs · E2b-TG | d_dists | -0.007323864568658427 |
| T3.14 | MSRS · msrs · E2b-TG | d_dists_lo | -0.010748985090426037 |
| T3.14 | MSRS · msrs · E2b-TG | d_dists_hi | -0.0038141155425383162 |
| T3.14 | MSRS · msrs · E2b-TG | d_false_hot_per_img | 2.075510204081633 |
| T3.14 | MSRS · msrs · E2b-TG | d_false_hot_per_img_lo | 1.7540816326530613 |
| T3.14 | MSRS · msrs · E2b-TG | d_false_hot_per_img_hi | 2.412270408163265 |
| T3.14 | MSRS · msrs · E2b-TG | d_psnr | -0.8557854490749768 |
| T3.14 | MSRS · msrs · E2b-TG | d_psnr_lo | -0.9926412250051555 |
| T3.14 | MSRS · msrs · E2b-TG | d_psnr_hi | -0.7202255078980861 |
| T3.14 | MSRS · msrs · E2b-TG | c1_4_vs_TG | False |
| T3.14 | MSRS · msrs · E2b-TG | c5_i | False |
| T3.14 | MSRS · msrs · E2b-TG | c5_ii | False |
| T3.14 | MSRS · msrs · E2b-TG | c5_better_than_R2 | False |
| T3.14 | MSRS · msrs · E2b-TG | holm_family | D24 registered |
| T3.14 | MSRS · msrs · E2b-TG | p_holm_recall_person | 0.024 |
| T3.14 | MSRS · msrs · E2b-TG | p_holm_false_hot | 0.0 |
| T3.14 | MSRS · msrs · E2b-TG | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.15 | MSRS · msrs · E2c-R2 | d_recall_person | -0.013812154696132596 |
| T3.15 | MSRS · msrs · E2c-R2 | d_recall_person_lo | -0.026775956284153007 |
| T3.15 | MSRS · msrs · E2c-R2 | d_recall_person_hi | -0.0034282229965156806 |
| T3.15 | MSRS · msrs · E2c-R2 | d_recall_vehicle | -0.002941176470588236 |
| T3.15 | MSRS · msrs · E2c-R2 | d_recall_vehicle_lo | -0.015625000000000003 |
| T3.15 | MSRS · msrs · E2c-R2 | d_recall_vehicle_hi | 0.009375 |
| T3.15 | MSRS · msrs · E2c-R2 | d_pearson | -0.011086764961195691 |
| T3.15 | MSRS · msrs · E2c-R2 | d_pearson_lo | -0.013563330694384706 |
| T3.15 | MSRS · msrs · E2c-R2 | d_pearson_hi | -0.008618359269363494 |
| T3.15 | MSRS · msrs · E2c-R2 | d_dists | -0.0012946799093363226 |
| T3.15 | MSRS · msrs · E2c-R2 | d_dists_lo | -0.001863488428750815 |
| T3.15 | MSRS · msrs · E2c-R2 | d_dists_hi | -0.000743959830427657 |
| T3.15 | MSRS · msrs · E2c-R2 | d_false_hot_per_img | 0.6806122448979592 |
| T3.15 | MSRS · msrs · E2c-R2 | d_false_hot_per_img_lo | 0.49387755102040815 |
| T3.15 | MSRS · msrs · E2c-R2 | d_false_hot_per_img_hi | 0.8918367346938774 |
| T3.15 | MSRS · msrs · E2c-R2 | d_psnr | -0.16047135789570316 |
| T3.15 | MSRS · msrs · E2c-R2 | d_psnr_lo | -0.19471173577592607 |
| T3.15 | MSRS · msrs · E2c-R2 | d_psnr_hi | -0.1256139355512321 |
| T3.15 | MSRS · msrs · E2c-R2 | c1_4_vs_TG | True |
| T3.15 | MSRS · msrs · E2c-R2 | c5_i | False |
| T3.15 | MSRS · msrs · E2c-R2 | c5_ii | False |
| T3.15 | MSRS · msrs · E2c-R2 | c5_better_than_R2 | False |
| T3.15 | MSRS · msrs · E2c-R2 | holm_family | D24 registered |
| T3.15 | MSRS · msrs · E2c-R2 | p_holm_recall_person | 0.05 |
| T3.15 | MSRS · msrs · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.15 | MSRS · msrs · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.16 | MSRS · msrs · E2c-TG | d_recall_person | -0.11823204419889502 |
| T3.16 | MSRS · msrs · E2c-TG | d_recall_person_lo | -0.1592829176811213 |
| T3.16 | MSRS · msrs · E2c-TG | d_recall_person_hi | -0.07842325095718765 |
| T3.16 | MSRS · msrs · E2c-TG | d_recall_vehicle | -0.1411764705882353 |
| T3.16 | MSRS · msrs · E2c-TG | d_recall_vehicle_lo | -0.25947297297297295 |
| T3.16 | MSRS · msrs · E2c-TG | d_recall_vehicle_hi | -0.017647058823529408 |
| T3.16 | MSRS · msrs · E2c-TG | d_pearson | -0.038582716380452936 |
| T3.16 | MSRS · msrs · E2c-TG | d_pearson_lo | -0.0499609890083131 |
| T3.16 | MSRS · msrs · E2c-TG | d_pearson_hi | -0.026881334022223317 |
| T3.16 | MSRS · msrs · E2c-TG | d_dists | -0.005896043007065649 |
| T3.16 | MSRS · msrs · E2c-TG | d_dists_lo | -0.009270912915670953 |
| T3.16 | MSRS · msrs · E2c-TG | d_dists_hi | -0.002645041671942691 |
| T3.16 | MSRS · msrs · E2c-TG | d_false_hot_per_img | 0.610204081632653 |
| T3.16 | MSRS · msrs · E2c-TG | d_false_hot_per_img_lo | 0.33979591836734696 |
| T3.16 | MSRS · msrs · E2c-TG | d_false_hot_per_img_hi | 0.8857397959183673 |
| T3.16 | MSRS · msrs · E2c-TG | d_psnr | -0.7040673822683109 |
| T3.16 | MSRS · msrs · E2c-TG | d_psnr_lo | -0.8363640938020475 |
| T3.16 | MSRS · msrs · E2c-TG | d_psnr_hi | -0.576075105417941 |
| T3.16 | MSRS · msrs · E2c-TG | c1_4_vs_TG | False |
| T3.16 | MSRS · msrs · E2c-TG | c5_i | False |
| T3.16 | MSRS · msrs · E2c-TG | c5_ii | False |
| T3.16 | MSRS · msrs · E2c-TG | c5_better_than_R2 | False |
| T3.16 | MSRS · msrs · E2c-TG | holm_family | D24 registered |
| T3.16 | MSRS · msrs · E2c-TG | p_holm_recall_person | 0.0 |
| T3.16 | MSRS · msrs · E2c-TG | p_holm_false_hot | 0.0 |
| T3.16 | MSRS · msrs · E2c-TG | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.17 | MSRS · msrs · E3_p1 | d_recall_person | 0.0005524861878453055 |
| T3.17 | MSRS · msrs · E3_p1 | d_recall_person_lo | -0.021167707520166536 |
| T3.17 | MSRS · msrs · E3_p1 | d_recall_person_hi | 0.022461979536954023 |
| T3.17 | MSRS · msrs · E3_p1 | d_recall_vehicle | -0.08823529411764708 |
| T3.17 | MSRS · msrs · E3_p1 | d_recall_vehicle_lo | -0.19142857142857142 |
| T3.17 | MSRS · msrs · E3_p1 | d_recall_vehicle_hi | 0.017660427807486567 |
| T3.17 | MSRS · msrs · E3_p1 | d_pearson | -0.02205652487071956 |
| T3.17 | MSRS · msrs · E3_p1 | d_pearson_lo | -0.027299844760231576 |
| T3.17 | MSRS · msrs · E3_p1 | d_pearson_hi | -0.01637682081357029 |
| T3.17 | MSRS · msrs · E3_p1 | d_dists | -0.002221292581687978 |
| T3.17 | MSRS · msrs · E3_p1 | d_dists_lo | -0.004774975994614515 |
| T3.17 | MSRS · msrs · E3_p1 | d_dists_hi | 0.0003117859566292786 |
| T3.17 | MSRS · msrs · E3_p1 | d_false_hot_per_img | 0.5663265306122449 |
| T3.17 | MSRS · msrs · E3_p1 | d_false_hot_per_img_lo | 0.36221938775510204 |
| T3.17 | MSRS · msrs · E3_p1 | d_false_hot_per_img_hi | 0.7693877551020408 |
| T3.17 | MSRS · msrs · E3_p1 | d_psnr | -0.543675051095395 |
| T3.17 | MSRS · msrs · E3_p1 | d_psnr_lo | -0.666049852613084 |
| T3.17 | MSRS · msrs · E3_p1 | d_psnr_hi | -0.42020174923394066 |
| T3.17 | MSRS · msrs · E3_p1 | c1_4_vs_TG | True |
| T3.17 | MSRS · msrs · E3_p1 | c5_i | False |
| T3.17 | MSRS · msrs · E3_p1 | c5_ii | False |
| T3.17 | MSRS · msrs · E3_p1 | c5_better_than_R2 | False |
| T3.17 | MSRS · msrs · E3_p1 | holm_family | D24 registered |
| T3.17 | MSRS · msrs · E3_p1 | p_holm_recall_person | 1.0 |
| T3.17 | MSRS · msrs · E3_p1 | p_holm_false_hot | 0.0 |
| T3.17 | MSRS · msrs · E3_p1 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.18 | MSRS · msrs · E3_pinf | d_recall_person | -0.0022099447513812148 |
| T3.18 | MSRS · msrs · E3_pinf | d_recall_person_lo | -0.024195646093604323 |
| T3.18 | MSRS · msrs · E3_pinf | d_recall_person_hi | 0.019760972560373753 |
| T3.18 | MSRS · msrs · E3_pinf | d_recall_vehicle | -0.08823529411764708 |
| T3.18 | MSRS · msrs · E3_pinf | d_recall_vehicle_lo | -0.19142857142857142 |
| T3.18 | MSRS · msrs · E3_pinf | d_recall_vehicle_hi | 0.017660427807486567 |
| T3.18 | MSRS · msrs · E3_pinf | d_pearson | -0.02546261691419961 |
| T3.18 | MSRS · msrs · E3_pinf | d_pearson_lo | -0.030625621812818863 |
| T3.18 | MSRS · msrs · E3_pinf | d_pearson_hi | -0.01984738430232063 |
| T3.18 | MSRS · msrs · E3_pinf | d_dists | -0.0005986005270562194 |
| T3.18 | MSRS · msrs · E3_pinf | d_dists_lo | -0.0033703239900725176 |
| T3.18 | MSRS · msrs · E3_pinf | d_dists_hi | 0.0020695114014100055 |
| T3.18 | MSRS · msrs · E3_pinf | d_false_hot_per_img | 0.706122448979592 |
| T3.18 | MSRS · msrs · E3_pinf | d_false_hot_per_img_lo | 0.4958928571428571 |
| T3.18 | MSRS · msrs · E3_pinf | d_false_hot_per_img_hi | 0.9153316326530611 |
| T3.18 | MSRS · msrs · E3_pinf | d_psnr | -0.649207973865132 |
| T3.18 | MSRS · msrs · E3_pinf | d_psnr_lo | -0.784128535544113 |
| T3.18 | MSRS · msrs · E3_pinf | d_psnr_hi | -0.5163129466725034 |
| T3.18 | MSRS · msrs · E3_pinf | c1_4_vs_TG | True |
| T3.18 | MSRS · msrs · E3_pinf | c5_i | False |
| T3.18 | MSRS · msrs · E3_pinf | c5_ii | False |
| T3.18 | MSRS · msrs · E3_pinf | c5_better_than_R2 | False |
| T3.18 | MSRS · msrs · E3_pinf | holm_family | D24 registered |
| T3.18 | MSRS · msrs · E3_pinf | p_holm_recall_person | 1.0 |
| T3.18 | MSRS · msrs · E3_pinf | p_holm_false_hot | 0.0 |
| T3.18 | MSRS · msrs · E3_pinf | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.19 | MSRS · msrs · E4-R2 | d_recall_person | -0.012154696132596687 |
| T3.19 | MSRS · msrs · E4-R2 | d_recall_person_lo | -0.025258009089901338 |
| T3.19 | MSRS · msrs · E4-R2 | d_recall_person_hi | -0.0019096411757724497 |
| T3.19 | MSRS · msrs · E4-R2 | d_recall_vehicle | -0.0058823529411764705 |
| T3.19 | MSRS · msrs · E4-R2 | d_recall_vehicle_lo | -0.017647058823529415 |
| T3.19 | MSRS · msrs · E4-R2 | d_recall_vehicle_hi | 0.0047710622710622225 |
| T3.19 | MSRS · msrs · E4-R2 | d_pearson | -0.009656852558839225 |
| T3.19 | MSRS · msrs · E4-R2 | d_pearson_lo | -0.012007169152263146 |
| T3.19 | MSRS · msrs · E4-R2 | d_pearson_hi | -0.007349948711117569 |
| T3.19 | MSRS · msrs · E4-R2 | d_dists | -0.0014083843652893898 |
| T3.19 | MSRS · msrs · E4-R2 | d_dists_lo | -0.001989824821551641 |
| T3.19 | MSRS · msrs · E4-R2 | d_dists_hi | -0.0008659823309807548 |
| T3.19 | MSRS · msrs · E4-R2 | d_false_hot_per_img | 0.5540816326530612 |
| T3.19 | MSRS · msrs · E4-R2 | d_false_hot_per_img_lo | 0.3928061224489796 |
| T3.19 | MSRS · msrs · E4-R2 | d_false_hot_per_img_hi | 0.7295918367346939 |
| T3.19 | MSRS · msrs · E4-R2 | d_psnr | -0.14439243327531923 |
| T3.19 | MSRS · msrs · E4-R2 | d_psnr_lo | -0.17681146369232786 |
| T3.19 | MSRS · msrs · E4-R2 | d_psnr_hi | -0.11130780247129721 |
| T3.19 | MSRS · msrs · E4-R2 | c1_4_vs_TG | True |
| T3.19 | MSRS · msrs · E4-R2 | c5_i | False |
| T3.19 | MSRS · msrs · E4-R2 | c5_ii | False |
| T3.19 | MSRS · msrs · E4-R2 | c5_better_than_R2 | False |
| T3.19 | MSRS · msrs · E4-R2 | holm_family | D24 registered |
| T3.19 | MSRS · msrs · E4-R2 | p_holm_recall_person | 0.18 |
| T3.19 | MSRS · msrs · E4-R2 | p_holm_false_hot | 0.0 |
| T3.19 | MSRS · msrs · E4-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.20 | MSRS · msrs · E4-TG | d_recall_person | -0.12209944751381216 |
| T3.20 | MSRS · msrs · E4-TG | d_recall_person_lo | -0.16219510183887192 |
| T3.20 | MSRS · msrs · E4-TG | d_recall_person_hi | -0.08373340299975411 |
| T3.20 | MSRS · msrs · E4-TG | d_recall_vehicle | -0.14411764705882354 |
| T3.20 | MSRS · msrs · E4-TG | d_recall_vehicle_lo | -0.26111559139784946 |
| T3.20 | MSRS · msrs · E4-TG | d_recall_vehicle_hi | -0.019999999999999993 |
| T3.20 | MSRS · msrs · E4-TG | d_pearson | -0.03603993976584729 |
| T3.20 | MSRS · msrs · E4-TG | d_pearson_lo | -0.04731286472536152 |
| T3.20 | MSRS · msrs · E4-TG | d_pearson_hi | -0.02418097810308633 |
| T3.20 | MSRS · msrs · E4-TG | d_dists | -0.006305958948978761 |
| T3.20 | MSRS · msrs · E4-TG | d_dists_lo | -0.009649498654263356 |
| T3.20 | MSRS · msrs · E4-TG | d_dists_hi | -0.0029854147409906196 |
| T3.20 | MSRS · msrs · E4-TG | d_false_hot_per_img | 0.27040816326530615 |
| T3.20 | MSRS · msrs · E4-TG | d_false_hot_per_img_lo | 0.011071428571428541 |
| T3.20 | MSRS · msrs · E4-TG | d_false_hot_per_img_hi | 0.5214285714285714 |
| T3.20 | MSRS · msrs · E4-TG | d_psnr | -0.6678487079582671 |
| T3.20 | MSRS · msrs · E4-TG | d_psnr_lo | -0.8012238141287251 |
| T3.20 | MSRS · msrs · E4-TG | d_psnr_hi | -0.5386452747716637 |
| T3.20 | MSRS · msrs · E4-TG | c1_4_vs_TG | False |
| T3.20 | MSRS · msrs · E4-TG | c5_i | False |
| T3.20 | MSRS · msrs · E4-TG | c5_ii | False |
| T3.20 | MSRS · msrs · E4-TG | c5_better_than_R2 | False |
| T3.20 | MSRS · msrs · E4-TG | holm_family | D24 registered |
| T3.20 | MSRS · msrs · E4-TG | p_holm_recall_person | 0.0 |
| T3.20 | MSRS · msrs · E4-TG | p_holm_false_hot | 0.043 |
| T3.20 | MSRS · msrs · E4-TG | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_recall_person | -0.011049723756906077 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_recall_person_lo | -0.058147085472666865 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_recall_person_hi | 0.03529933867037936 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_recall_vehicle | -0.14705882352941177 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_recall_vehicle_lo | -0.26666666666666666 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_recall_vehicle_hi | -0.05714285714285714 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_pearson | -0.10027519131396284 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_pearson_lo | -0.11380504791786235 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_pearson_hi | -0.0866481201607995 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_dists | 0.025983882193662683 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_dists_lo | 0.02184375305565036 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_dists_hi | 0.02996653496306769 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_false_hot_per_img | 1.9795918367346939 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_false_hot_per_img_lo | 1.4795918367346939 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_false_hot_per_img_hi | 2.510204081632653 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_psnr | -2.064203942461773 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_psnr_lo | -2.296945227445405 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | d_psnr_hi | -1.8423303150950454 |
| T3.21 | MSRS · msrs · E6_R2B_t400 | c1_4_vs_TG | False |
| T3.21 | MSRS · msrs · E6_R2B_t400 | c5_i | False |
| T3.21 | MSRS · msrs · E6_R2B_t400 | c5_ii | False |
| T3.21 | MSRS · msrs · E6_R2B_t400 | c5_better_than_R2 | False |
| T3.21 | MSRS · msrs · E6_R2B_t400 | seeds | 42 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_recall_person | -0.0718232044198895 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_recall_person_lo | -0.13872832369942195 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_recall_person_hi | -0.010360037199415452 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_recall_vehicle | -0.11764705882352941 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_recall_vehicle_lo | -0.2894949066213922 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_recall_vehicle_hi | 0.0625 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_pearson | -0.030618484945654573 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_pearson_lo | -0.041397179474547095 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_pearson_hi | -0.020356408919099473 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_dists | 0.02216018584309792 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_dists_lo | 0.01901655869216335 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_dists_hi | 0.025022258183785846 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_false_hot_per_img | -0.061224489795918366 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_false_hot_per_img_lo | -0.5714285714285714 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_false_hot_per_img_hi | 0.46964285714285575 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_psnr | -1.1694594435311323 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_psnr_lo | -1.3495864862625917 |
| T3.22 | MSRS · msrs · E6_TG_t200 | d_psnr_hi | -0.9847252475337347 |
| T3.22 | MSRS · msrs · E6_TG_t200 | c1_4_vs_TG | False |
| T3.22 | MSRS · msrs · E6_TG_t200 | c5_i | False |
| T3.22 | MSRS · msrs · E6_TG_t200 | c5_ii | False |
| T3.22 | MSRS · msrs · E6_TG_t200 | c5_better_than_R2 | False |
| T3.22 | MSRS · msrs · E6_TG_t200 | seeds | 42 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_recall_person | -0.022099447513812154 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_recall_person_lo | -0.06951871657754011 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_recall_person_hi | 0.02381669535283989 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_recall_vehicle | -0.08823529411764706 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_recall_vehicle_lo | -0.25 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_recall_vehicle_hi | 0.058823529411764705 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_pearson | -0.044853211529797876 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_pearson_lo | -0.0545091581054277 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_pearson_hi | -0.03513659105892398 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_dists | 0.02497903607329544 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_dists_lo | 0.02104483430787009 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_dists_hi | 0.02894016295975568 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_false_hot_per_img | 0.1326530612244898 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_false_hot_per_img_lo | -0.3877551020408163 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_false_hot_per_img_hi | 0.6530612244897959 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_psnr | -1.6862333845321784 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_psnr_lo | -1.9387831563241034 |
| T3.23 | MSRS · msrs · E6_TG_t400 | d_psnr_hi | -1.429955169807232 |
| T3.23 | MSRS · msrs · E6_TG_t400 | c1_4_vs_TG | False |
| T3.23 | MSRS · msrs · E6_TG_t400 | c5_i | False |
| T3.23 | MSRS · msrs · E6_TG_t400 | c5_ii | False |
| T3.23 | MSRS · msrs · E6_TG_t400 | c5_better_than_R2 | False |
| T3.23 | MSRS · msrs · E6_TG_t400 | seeds | 42 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_recall_person | -0.022099447513812154 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_recall_person_lo | -0.07407407407407407 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_recall_person_hi | 0.028574846206425135 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_recall_vehicle | -0.08823529411764706 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_recall_vehicle_lo | -0.21212121212121213 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_recall_vehicle_hi | 0.03125 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_pearson | -0.07976484257296354 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_pearson_lo | -0.09320793620053171 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_pearson_hi | -0.06687897442504229 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_dists | 0.022418230772018433 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_dists_lo | 0.017562201223811327 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_dists_hi | 0.027317672481342228 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_false_hot_per_img | 0.8673469387755102 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_false_hot_per_img_lo | 0.3466836734693878 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_false_hot_per_img_hi | 1.3982142857142845 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_psnr | -1.9981445181376651 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_psnr_lo | -2.2525756180021115 |
| T3.24 | MSRS · msrs · E6_TG_t600 | d_psnr_hi | -1.7332316834349317 |
| T3.24 | MSRS · msrs · E6_TG_t600 | c1_4_vs_TG | False |
| T3.24 | MSRS · msrs · E6_TG_t600 | c5_i | False |
| T3.24 | MSRS · msrs · E6_TG_t600 | c5_ii | False |
| T3.24 | MSRS · msrs · E6_TG_t600 | c5_better_than_R2 | False |
| T3.24 | MSRS · msrs · E6_TG_t600 | seeds | 42 |
| T3.25 | MSRS · msrs · E8_k3 | label | exploratory (D29) |
| T3.25 | MSRS · msrs · E8_k3 | d_recall_person | 0.003867403314917127 |
| T3.25 | MSRS · msrs · E8_k3 | d_recall_person_lo | 0.0005779516311208556 |
| T3.25 | MSRS · msrs · E8_k3 | d_recall_person_hi | 0.008092876113107324 |
| T3.25 | MSRS · msrs · E8_k3 | d_recall_vehicle | -0.002941176470588233 |
| T3.25 | MSRS · msrs · E8_k3 | d_recall_vehicle_lo | -0.013333333333333327 |
| T3.25 | MSRS · msrs · E8_k3 | d_recall_vehicle_hi | 0.006666666666666669 |
| T3.25 | MSRS · msrs · E8_k3 | d_pearson | -0.0014313111885904026 |
| T3.25 | MSRS · msrs · E8_k3 | d_pearson_lo | -0.0017845683565163163 |
| T3.25 | MSRS · msrs · E8_k3 | d_pearson_hi | -0.0011007388079905876 |
| T3.25 | MSRS · msrs · E8_k3 | d_dists | -8.651419561736399e-05 |
| T3.25 | MSRS · msrs · E8_k3 | d_dists_lo | -0.00013753101837878307 |
| T3.25 | MSRS · msrs · E8_k3 | d_dists_hi | -3.507542670989581e-05 |
| T3.25 | MSRS · msrs · E8_k3 | d_false_hot_per_img | 0.09183673469387751 |
| T3.25 | MSRS · msrs · E8_k3 | d_false_hot_per_img_lo | 0.06326530612244895 |
| T3.25 | MSRS · msrs · E8_k3 | d_false_hot_per_img_hi | 0.12142857142857137 |
| T3.25 | MSRS · msrs · E8_k3 | d_psnr | -0.021209835308198713 |
| T3.25 | MSRS · msrs · E8_k3 | d_psnr_lo | -0.026999496712351103 |
| T3.25 | MSRS · msrs · E8_k3 | d_psnr_hi | -0.015959667199006433 |
| T3.25 | MSRS · msrs · E8_k3 | c1_4_vs_TG | True |
| T3.25 | MSRS · msrs · E8_k3 | c5_i | False |
| T3.25 | MSRS · msrs · E8_k3 | c5_ii | True |
| T3.25 | MSRS · msrs · E8_k3 | c5_better_than_R2 | False |
| T3.25 | MSRS · msrs · E8_k3 | holm_family | D29 exploratory |
| T3.25 | MSRS · msrs · E8_k3 | p_holm_recall_person | 0.031 |
| T3.25 | MSRS · msrs · E8_k3 | p_holm_false_hot | 0.0 |
| T3.25 | MSRS · msrs · E8_k3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | d_dists | 0.0 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.26 | MSRS · msrs · E8 (κ*=∞) | c5_better_than_R2 | False |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_recall_person | 0.0013046314416177444 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_recall_person_lo | -0.032127000548053175 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_recall_person_hi | 0.03372307780593367 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_recall_vehicle | 0.0633116883116883 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_recall_vehicle_lo | 0.0013265306122449013 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_recall_vehicle_hi | 0.13466020445998192 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_pearson | 0.09626061243460392 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_pearson_lo | 0.07977825926939863 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_pearson_hi | 0.11253981968713395 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_dists | -0.08809210957313071 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_dists_lo | -0.09554252719392584 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_dists_hi | -0.0797725677064487 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_false_hot_per_img | -0.5055803571428572 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_false_hot_per_img_lo | -0.9241908482142858 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_false_hot_per_img_hi | -0.10934709821428576 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_psnr | 6.090939925411656 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_psnr_lo | 5.689393385271342 |
| T3.27 | FMB-ALL · TG10 · fmb · B | d_psnr_hi | 6.479748620925122 |
| T3.27 | FMB-ALL · TG10 · fmb · B | c1_4_vs_TG | True |
| T3.27 | FMB-ALL · TG10 · fmb · B | c5_i | True |
| T3.27 | FMB-ALL · TG10 · fmb · B | c5_ii | False |
| T3.27 | FMB-ALL · TG10 · fmb · B | c5_better_than_R2 | False |
| T3.27 | FMB-ALL · TG10 · fmb · B | seeds | 42 43 44 45 46 47 48 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_recall_person | 0.002609262883235488 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_recall_person_lo | -0.030890584462013027 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_recall_person_hi | 0.03519163956356072 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_recall_vehicle | 0.06493506493506494 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_recall_vehicle_lo | 0.0033549506759225412 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_recall_vehicle_hi | 0.13605642256902759 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_pearson | 0.09201381773169337 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_pearson_lo | 0.07492828208388384 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_pearson_hi | 0.10857701774029876 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_dists | -0.001964529436461782 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_dists_lo | -0.004658116222644338 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_dists_hi | 0.0008729231613022916 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_false_hot_per_img | -0.16629464285714288 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_false_hot_per_img_lo | -0.6106863839285714 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_false_hot_per_img_hi | 0.23660714285714285 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_psnr | 0.1444016003401082 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_psnr_lo | 0.12655644655832293 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | d_psnr_hi | 0.16215965339469215 |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | c1_4_vs_TG | True |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | c5_i | False |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | c5_ii | False |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | c5_better_than_R2 | False |
| T3.28 | FMB-ALL · TG10 · fmb · Bp | seeds | 42 43 44 45 46 47 48 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_recall_person | -0.14285714285714285 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_recall_person_lo | -0.20013172092866416 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_recall_person_hi | -0.08491953232906067 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_recall_vehicle | -0.125 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_recall_vehicle_lo | -0.2068465209359606 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_recall_vehicle_hi | -0.04937967524174422 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_pearson | -0.19577722164183764 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_pearson_lo | -0.21775097395618503 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_pearson_hi | -0.17338697539980658 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_dists | 0.013129064550205152 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_dists_lo | 0.011310331339738805 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_dists_hi | 0.015042021790329292 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_false_hot_per_img | 1.6796875 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_false_hot_per_img_lo | 1.344838169642857 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_false_hot_per_img_hi | 2.0022600446428576 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_psnr | -0.18205329224315356 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_psnr_lo | -0.20002377885265246 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | d_psnr_hi | -0.16365317051039416 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | c1_4_vs_TG | False |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | c5_i | False |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | c5_ii | False |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | c5_better_than_R2 | False |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | holm_family | D24 registered |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | p_holm_recall_person | 0.0 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | p_holm_false_hot | 0.0 |
| T3.29 | FMB-ALL · TG10 · fmb · E1_a0.1 | seeds | 42 43 44 45 46 47 48 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_recall_person | -0.08806262230919765 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_recall_person_lo | -0.13059460751125093 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_recall_person_hi | -0.04487512282399873 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_recall_vehicle | -0.08441558441558442 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_recall_vehicle_lo | -0.14285714285714285 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_recall_vehicle_hi | -0.029258046008920485 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_pearson | -0.1457094225678579 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_pearson_lo | -0.16348782946414198 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_pearson_hi | -0.12775025792520925 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_dists | 0.010060345056105634 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_dists_lo | 0.008639197098965549 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_dists_hi | 0.011554776113860464 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_false_hot_per_img | 1.3080357142857144 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_false_hot_per_img_lo | 1.0144531249999997 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_false_hot_per_img_hi | 1.5837332589285713 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_psnr | -0.13276387401431064 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_psnr_lo | -0.14596576469964112 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | d_psnr_hi | -0.11947998383683645 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | c1_4_vs_TG | True |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | c5_i | False |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | c5_ii | False |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | c5_better_than_R2 | False |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | holm_family | D24 registered |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | p_holm_recall_person | 0.0 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | p_holm_false_hot | 0.0 |
| T3.30 | FMB-ALL · TG10 · fmb · E1_a0.2 | seeds | 42 43 44 45 46 47 48 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_recall_person | -0.04892367906066536 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_recall_person_lo | -0.07431133888532991 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_recall_person_hi | -0.023909026178608933 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_recall_vehicle | -0.0551948051948052 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_recall_vehicle_lo | -0.0968348060873834 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_recall_vehicle_hi | -0.01741777386376692 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_pearson | -0.09513748164284262 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_pearson_lo | -0.10754318189394937 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_pearson_hi | -0.08254073272125266 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_dists | 0.006672559854935626 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_dists_lo | 0.005661091167099618 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_dists_hi | 0.007670020212932511 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_false_hot_per_img | 0.9140625 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_false_hot_per_img_lo | 0.6841517857142858 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_false_hot_per_img_hi | 1.1440011160714285 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_psnr | -0.08514903357555842 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_psnr_lo | -0.0935779364628389 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | d_psnr_hi | -0.07660048885139273 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | c1_4_vs_TG | True |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | c5_i | False |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | c5_ii | False |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | c5_better_than_R2 | False |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | holm_family | D24 registered |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | p_holm_recall_person | 0.0 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | p_holm_false_hot | 0.0 |
| T3.31 | FMB-ALL · TG10 · fmb · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | label | exploratory (D27) |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_recall_person | -0.019569471624266144 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_recall_person_lo | -0.03426112803199882 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_recall_person_hi | -0.0063457556935817986 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_recall_vehicle | -0.0275974025974026 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_recall_vehicle_lo | -0.053968253968253964 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_recall_vehicle_hi | -0.0037070964749536385 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_pearson | -0.04549198245070219 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_pearson_lo | -0.05165685805276846 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_pearson_hi | -0.03910282569213826 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_dists | 0.00322670484075741 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_dists_lo | 0.002676000237464904 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_dists_hi | 0.003775176407123102 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_false_hot_per_img | 0.4787946428571429 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_false_hot_per_img_lo | 0.35153459821428573 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_false_hot_per_img_hi | 0.6138671874999999 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_psnr | -0.04082531992649339 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_psnr_lo | -0.04494403334586251 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | d_psnr_hi | -0.03673101799102065 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | c1_4_vs_TG | True |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | c5_i | False |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | c5_ii | False |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | c5_better_than_R2 | False |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | holm_family | D27 exploratory |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | p_holm_recall_person | 0.006 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | p_holm_false_hot | 0.0 |
| T3.32 | FMB-ALL · TG10 · fmb · E1_a0.4 | seeds | 42 43 44 45 46 47 48 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_recall_person | 0.0091324200913242 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_recall_person_lo | -0.002270908363345338 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_recall_person_hi | 0.0208047867632197 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_recall_vehicle | 0.037337662337662336 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_recall_vehicle_lo | 0.015714285714285715 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_recall_vehicle_hi | 0.061661835311169456 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_pearson | 0.03760176572928576 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_pearson_lo | 0.03193496132040739 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_pearson_hi | 0.042998817975276944 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_dists | -0.0027557743325525397 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_dists_lo | -0.0033206681511840017 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_dists_hi | -0.0021645186336673016 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_false_hot_per_img | -0.2935267857142857 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_false_hot_per_img_lo | -0.43638392857142855 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_false_hot_per_img_hi | -0.15622209821428584 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_psnr | 0.03687896905054004 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_psnr_lo | 0.033011280548660225 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | d_psnr_hi | 0.04067191232802506 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | c1_4_vs_TG | True |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | c5_i | False |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | c5_ii | True |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | c5_better_than_R2 | False |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | holm_family | D24 registered |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | p_holm_recall_person | 1.0 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | p_holm_false_hot | 0.0 |
| T3.33 | FMB-ALL · TG10 · fmb · E1_a0.6 | seeds | 42 43 44 45 46 47 48 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_recall_person | 0.009784735812133072 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_recall_person_lo | -0.006802721088435373 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_recall_person_hi | 0.02603479516202227 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_recall_vehicle | 0.05032467532467533 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_recall_vehicle_lo | 0.01735546385079095 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_recall_vehicle_hi | 0.09059233449477351 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_pearson | 0.06511643705208586 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_pearson_lo | 0.05520733850188888 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_pearson_hi | 0.07461757300866254 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_dists | -0.004264979265174088 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_dists_lo | -0.005392628105319278 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_dists_hi | -0.003063083919943595 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_false_hot_per_img | -0.5066964285714285 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_false_hot_per_img_lo | -0.75 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_false_hot_per_img_hi | -0.26559709821428584 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_psnr | 0.06987889668410596 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_psnr_lo | 0.06247049535099639 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | d_psnr_hi | 0.07729887025165401 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | c1_4_vs_TG | True |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | c5_i | True |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | c5_ii | True |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | c5_better_than_R2 | True |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | holm_family | D24 registered |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | p_holm_recall_person | 1.0 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | p_holm_false_hot | 0.0 |
| T3.34 | FMB-ALL · TG10 · fmb · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_recall_person | 0.003261578604044359 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_recall_person_lo | -0.018027976696200994 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_recall_person_hi | 0.023257869806914234 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_recall_vehicle | 0.05032467532467533 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_recall_vehicle_lo | 0.006141159349987873 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_recall_vehicle_hi | 0.10156134743053842 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_pearson | 0.08238264256167165 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_pearson_lo | 0.06933473066302902 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_pearson_hi | 0.0950185175230837 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_dists | -0.004331806727818081 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_dists_lo | -0.006054009630972027 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_dists_hi | -0.0024723671042189326 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_false_hot_per_img | -0.59375 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_false_hot_per_img_lo | -0.9185825892857143 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_false_hot_per_img_hi | -0.29573102678571433 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_psnr | 0.0987443450593307 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_psnr_lo | 0.08788261939339079 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | d_psnr_hi | 0.10972320674884832 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | c1_4_vs_TG | True |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | c5_i | True |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | c5_ii | True |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | c5_better_than_R2 | True |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | holm_family | D24 registered |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | p_holm_recall_person | 1.0 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | p_holm_false_hot | 0.002 |
| T3.35 | FMB-ALL · TG10 · fmb · E1_a0.8 | seeds | 42 43 44 45 46 47 48 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_recall_person | -0.0013046314416177464 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_recall_person_lo | -0.030708455155397073 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_recall_person_hi | 0.026045379219540952 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_recall_vehicle | 0.05357142857142858 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_recall_vehicle_lo | -0.005165485006868887 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_recall_vehicle_hi | 0.11987015751383567 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_pearson | 0.09069849009134409 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_pearson_lo | 0.07535334068708079 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_pearson_hi | 0.10557010704452226 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_dists | -0.0032445236614772276 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_dists_lo | -0.005501677232129234 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_dists_hi | -0.0007812928022170591 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_false_hot_per_img | -0.421875 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_false_hot_per_img_lo | -0.8058593749999999 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_false_hot_per_img_hi | -0.05912388392857152 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_psnr | 0.1235671425496376 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_psnr_lo | 0.10925314180670116 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | d_psnr_hi | 0.13802125716611377 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | c1_4_vs_TG | True |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | c5_i | True |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | c5_ii | False |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | c5_better_than_R2 | False |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | holm_family | D24 registered |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | p_holm_recall_person | 1.0 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | p_holm_false_hot | 0.024 |
| T3.36 | FMB-ALL · TG10 · fmb · E1_a0.9 | seeds | 42 43 44 45 46 47 48 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_recall_person | 0.0006523157208088715 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_recall_person_lo | -0.004121376811594203 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_recall_person_hi | 0.006238303181534622 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_recall_vehicle | 0.008116883116883118 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_recall_vehicle_lo | -0.0015707406558128911 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_recall_vehicle_hi | 0.0180623973727422 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_pearson | 0.0034763922724134985 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_pearson_lo | 0.0025299112537440533 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_pearson_hi | 0.00453680744611688 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_dists | -0.0007332246644156297 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_dists_lo | -0.0009835264840904526 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_dists_hi | -0.00048242594636216146 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_false_hot_per_img | 0.6997767857142857 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_false_hot_per_img_lo | 0.5769810267857142 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_false_hot_per_img_hi | 0.8314732142857142 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_psnr | 0.005211776417512384 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_psnr_lo | 0.003516149866148724 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | d_psnr_hi | 0.007042121040298889 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | c1_4_vs_TG | True |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | c5_i | False |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | c5_ii | True |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | c5_better_than_R2 | False |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | holm_family | D24 registered |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | p_holm_recall_person | 1.0 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.37 | FMB-ALL · TG10 · fmb · E2a-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_recall_person | -0.14938030006523154 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_recall_person_lo | -0.2139868179031269 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_recall_person_hi | -0.08978316326530618 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_recall_vehicle | -0.11201298701298702 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_recall_vehicle_lo | -0.18849404761904762 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_recall_vehicle_hi | -0.03614363261523331 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_pearson | -0.232871155607606 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_pearson_lo | -0.25909278257180873 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_pearson_hi | -0.20674487280166914 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_dists | 0.015855272546106452 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_dists_lo | 0.013646574867014979 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_dists_hi | 0.018195984299085567 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_false_hot_per_img | 2.454241071428571 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_false_hot_per_img_lo | 2.113699776785714 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_false_hot_per_img_hi | 2.7846261160714287 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_psnr | -0.21977137801591148 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_psnr_lo | -0.24168380235700887 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | d_psnr_hi | -0.19797724750876525 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | c1_4_vs_TG | False |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | c5_i | False |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | c5_ii | False |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | c5_better_than_R2 | False |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | holm_family | D24 registered |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | p_holm_recall_person | 0.0 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | p_holm_false_hot | 0.0 |
| T3.38 | FMB-ALL · TG10 · fmb · E2a-TG | seeds | 42 43 44 45 46 47 48 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_recall_person | 0.0065231572080887154 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_recall_person_lo | -0.0012369928208437523 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_recall_person_hi | 0.015461677810060553 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_recall_vehicle | 0.017857142857142853 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_recall_vehicle_lo | -0.004419412739322533 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_recall_vehicle_hi | 0.03767886464930798 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_pearson | 0.004606643751763473 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_pearson_lo | 0.0030087099760749214 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_pearson_hi | 0.006335750107768383 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_dists | -0.0019950821934914104 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_dists_lo | -0.0024731334812787137 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_dists_hi | -0.0015414408238566657 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_false_hot_per_img | 1.3013392857142858 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_false_hot_per_img_lo | 1.0580078125 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_false_hot_per_img_hi | 1.5546875 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_psnr | 0.017321019245435665 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_psnr_lo | 0.013534521954207557 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | d_psnr_hi | 0.02166513000654504 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | c1_4_vs_TG | True |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | c5_i | False |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | c5_ii | True |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | c5_better_than_R2 | False |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | holm_family | D24 registered |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | p_holm_recall_person | 0.8200000000000001 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.39 | FMB-ALL · TG10 · fmb · E2b-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_recall_person | -0.056751467710371824 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_recall_person_lo | -0.09964373309132264 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_recall_person_hi | -0.015350912327547853 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_recall_vehicle | -0.11038961038961038 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_recall_vehicle_lo | -0.18118956269819525 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_recall_vehicle_hi | -0.04133995703544584 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_pearson | -0.2218996549184031 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_pearson_lo | -0.2476690015966093 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_pearson_hi | -0.19535599777039006 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_dists | 0.01437735834900214 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_dists_lo | 0.012068484117790145 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_dists_hi | 0.01674165047431478 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_false_hot_per_img | 2.9486607142857144 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_false_hot_per_img_lo | 2.6036551339285716 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_false_hot_per_img_hi | 3.3002511160714287 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_psnr | -0.1928563906786424 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_psnr_lo | -0.21543678632907196 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | d_psnr_hi | -0.17052276685079626 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | c1_4_vs_TG | True |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | c5_i | False |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | c5_ii | False |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | c5_better_than_R2 | False |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | holm_family | D24 registered |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | p_holm_recall_person | 0.066 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | p_holm_false_hot | 0.0 |
| T3.40 | FMB-ALL · TG10 · fmb · E2b-TG | seeds | 42 43 44 45 46 47 48 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_recall_person | 0.0 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_recall_person_lo | -0.005034612964128382 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_recall_person_hi | 0.005658490943911074 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_recall_vehicle | 0.008116883116883118 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_recall_vehicle_lo | -0.0015707406558128911 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_recall_vehicle_hi | 0.0180623973727422 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_pearson | 0.0024017269248442765 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_pearson_lo | 0.0016806034112494812 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_pearson_hi | 0.003211341874849591 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_dists | -0.0006797443117414203 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_dists_lo | -0.0008909977844783236 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_dists_hi | -0.0004671100998411377 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_false_hot_per_img | 0.5658482142857142 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_false_hot_per_img_lo | 0.4575892857142858 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_false_hot_per_img_hi | 0.6785714285714286 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_psnr | 0.004515683045314022 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_psnr_lo | 0.0030737717328209115 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | d_psnr_hi | 0.006097003741028538 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | c1_4_vs_TG | True |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | c5_i | False |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | c5_ii | True |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | c5_better_than_R2 | False |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | holm_family | D24 registered |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | p_holm_recall_person | 1.0 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.41 | FMB-ALL · TG10 · fmb · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_recall_person | -0.14807566862361385 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_recall_person_lo | -0.2128997330751315 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_recall_person_hi | -0.08786243852308596 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_recall_vehicle | -0.1266233766233766 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_recall_vehicle_lo | -0.2116474795046224 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_recall_vehicle_hi | -0.045028875008723594 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_pearson | -0.23485418096565203 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_pearson_lo | -0.26066994020184436 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_pearson_hi | -0.20855758272917374 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_dists | 0.01590916273545246 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_dists_lo | 0.01373366336433255 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_dists_hi | 0.018304159682624197 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_false_hot_per_img | 2.297991071428571 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_false_hot_per_img_lo | 1.9541852678571427 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_false_hot_per_img_hi | 2.6372767857142856 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_psnr | -0.22276220454355983 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_psnr_lo | -0.2445782573588683 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | d_psnr_hi | -0.20075663055440024 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | c1_4_vs_TG | False |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | c5_i | False |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | c5_ii | False |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | c5_better_than_R2 | False |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | holm_family | D24 registered |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | p_holm_recall_person | 0.0 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | p_holm_false_hot | 0.0 |
| T3.42 | FMB-ALL · TG10 · fmb · E2c-TG | seeds | 42 43 44 45 46 47 48 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_recall_person | 0.003261578604044356 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_recall_person_lo | -0.014804651590365875 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_recall_person_hi | 0.024902476569648103 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_recall_vehicle | -0.060064935064935064 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_recall_vehicle_lo | -0.10495714636973551 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_recall_vehicle_hi | -0.018827035764801037 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_pearson | -0.08907994205849351 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_pearson_lo | -0.09789588930351086 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_pearson_hi | -0.07942583232960423 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_dists | 0.010881631374359133 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_dists_lo | 0.008864326199706724 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_dists_hi | 0.012955504132776846 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_false_hot_per_img | 1.3883928571428572 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_false_hot_per_img_lo | 1.1830078124999999 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_false_hot_per_img_hi | 1.5815011160714285 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_psnr | 0.06099544051317896 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_psnr_lo | 0.05251922077233237 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | d_psnr_hi | 0.06972297476539838 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | c1_4_vs_TG | True |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | c5_i | False |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | c5_ii | False |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | c5_better_than_R2 | False |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | holm_family | D24 registered |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | p_holm_recall_person | 1.0 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | p_holm_false_hot | 0.0 |
| T3.43 | FMB-ALL · TG10 · fmb · E3_p1 | seeds | 42 43 44 45 46 47 48 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_recall_person | -0.0006523157208088732 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_recall_person_lo | -0.020227823430257055 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_recall_person_hi | 0.022385569587258496 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_recall_vehicle | -0.06168831168831169 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_recall_vehicle_lo | -0.1071533613445378 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_recall_vehicle_hi | -0.017672634905925768 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_pearson | -0.09738023419014084 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_pearson_lo | -0.10700033747726002 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_pearson_hi | -0.08709829900893674 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_dists | 0.012530369174723721 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_dists_lo | 0.010403831508694861 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_dists_hi | 0.014760751720593901 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_false_hot_per_img | 1.6361607142857144 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_false_hot_per_img_lo | 1.4184988839285715 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_false_hot_per_img_hi | 1.8638671874999997 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_psnr | 0.06600029289467772 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_psnr_lo | 0.05729946408507412 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | d_psnr_hi | 0.0750564118072384 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | c1_4_vs_TG | True |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | c5_i | False |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | c5_ii | False |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | c5_better_than_R2 | False |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | holm_family | D24 registered |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | p_holm_recall_person | 1.0 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | p_holm_false_hot | 0.0 |
| T3.44 | FMB-ALL · TG10 · fmb · E3_pinf | seeds | 42 43 44 45 46 47 48 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_recall_person | 0.0032615786040443577 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_recall_person_lo | -0.001310615989515072 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_recall_person_hi | 0.008885926938558518 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_recall_vehicle | 0.012987012987012986 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_recall_vehicle_lo | 0.0015360983102918574 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_recall_vehicle_hi | 0.025210084033613443 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_pearson | 0.002852544753285311 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_pearson_lo | 0.0021176070003288004 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_pearson_hi | 0.003678990535372997 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_dists | -0.0006589469617726849 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_dists_lo | -0.0008592837075797895 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_dists_hi | -0.00045710463669835187 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_false_hot_per_img | 0.40625 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_false_hot_per_img_lo | 0.3147321428571429 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_false_hot_per_img_hi | 0.5022600446428571 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_psnr | 0.0048493743856376425 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_psnr_lo | 0.003427665267731639 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | d_psnr_hi | 0.006392819810011042 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | c1_4_vs_TG | True |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | c5_i | False |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | c5_ii | True |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | c5_better_than_R2 | False |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | holm_family | D24 registered |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | p_holm_recall_person | 1.0 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | p_holm_false_hot | 0.0 |
| T3.45 | FMB-ALL · TG10 · fmb · E4-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_recall_person | -0.14807566862361385 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_recall_person_lo | -0.21330890619144774 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_recall_person_hi | -0.08599824169605594 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_recall_vehicle | -0.12987012987012986 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_recall_vehicle_lo | -0.21597145318075553 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_recall_vehicle_hi | -0.04658204535605953 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_pearson | -0.234356193975754 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_pearson_lo | -0.2603003523686306 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_pearson_hi | -0.20812933794954663 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_dists | 0.015766934764628506 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_dists_lo | 0.013627789386681147 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_dists_hi | 0.018112849832797536 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_false_hot_per_img | 2.114955357142857 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_false_hot_per_img_lo | 1.7666852678571427 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_false_hot_per_img_hi | 2.465485491071428 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_psnr | -0.2220062876542198 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_psnr_lo | -0.2437238335396302 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | d_psnr_hi | -0.2001675180543433 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | c1_4_vs_TG | False |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | c5_i | False |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | c5_ii | False |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | c5_better_than_R2 | False |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | holm_family | D24 registered |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | p_holm_recall_person | 0.0 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | p_holm_false_hot | 0.0 |
| T3.46 | FMB-ALL · TG10 · fmb · E4-TG | seeds | 42 43 44 45 46 47 48 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | label | exploratory (D29) |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_recall_person | 0.0006523157208088709 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_recall_person_lo | -0.00345079476390837 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_recall_person_hi | 0.005495095033721639 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_recall_vehicle | 0.0 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_recall_vehicle_lo | 0.0 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_recall_vehicle_hi | 0.0 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_pearson | -0.0007438326622458431 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_pearson_lo | -0.0010503559506948442 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_pearson_hi | -0.00048578322255256773 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_dists | -8.668451893086372e-05 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_dists_lo | -0.0001271320107031843 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_dists_hi | -4.525299096594104e-05 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_false_hot_per_img | 0.15513392857142858 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_false_hot_per_img_lo | 0.11607142857142856 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_false_hot_per_img_hi | 0.19642857142857145 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_psnr | 0.0001883607511189922 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_psnr_lo | 8.341048583936532e-05 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | d_psnr_hi | 0.0003128065619579377 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | c1_4_vs_TG | True |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | c5_i | False |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | c5_ii | True |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | c5_better_than_R2 | False |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | holm_family | D29 exploratory |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | p_holm_recall_person | 0.966 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | p_holm_false_hot | 0.0 |
| T3.47 | FMB-ALL · TG10 · fmb · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | d_dists | 0.0 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.48 | FMB-ALL · TG10 · fmb · E8 (κ*=∞) | c5_better_than_R2 | False |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_recall_person | 0.005405405405405406 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_recall_person_lo | -0.027733303847854923 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_recall_person_hi | 0.04187325979867208 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_recall_vehicle | 0.08571428571428572 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_recall_vehicle_lo | 0.02304147465437788 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_recall_vehicle_hi | 0.16429112554112552 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_pearson | 0.1071767653016825 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_pearson_lo | 0.08933401880857032 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_pearson_hi | 0.12535853172361028 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_dists | -0.08696612564085048 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_dists_lo | -0.0957880741681488 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_dists_hi | -0.07796322133268163 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_false_hot_per_img | -0.5473833097595474 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_false_hot_per_img_lo | -1.0084865629420083 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_false_hot_per_img_hi | -0.07210042432814734 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_psnr | 5.551096645237449 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_psnr_lo | 5.127455969636454 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | d_psnr_hi | 5.927392111643677 |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | c1_4_vs_TG | True |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | c5_i | True |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | c5_ii | True |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | c5_better_than_R2 | True |
| T3.49 | FMB-ZS · TG10 · fmb_ZS · B | seeds | 42 43 44 45 46 47 48 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_recall_person | 0.006949806949806951 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_recall_person_lo | -0.026053646596760245 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_recall_person_hi | 0.04279369531823946 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_recall_vehicle | 0.08571428571428572 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_recall_vehicle_lo | 0.02304147465437788 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_recall_vehicle_hi | 0.16429112554112552 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_pearson | 0.10456573625237015 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_pearson_lo | 0.08669061043369583 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_pearson_hi | 0.12302404203686526 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_dists | -0.002716771777128755 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_dists_lo | -0.005800321565507212 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_dists_hi | 0.0005633612959818758 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_false_hot_per_img | -0.2065063649222066 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_false_hot_per_img_lo | -0.6648161244695899 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_false_hot_per_img_hi | 0.28150636492220626 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_psnr | 0.1469596051283956 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_psnr_lo | 0.1266341702180657 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | d_psnr_hi | 0.167243631448239 |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | c1_4_vs_TG | True |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | c5_i | False |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | c5_ii | True |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | c5_better_than_R2 | False |
| T3.50 | FMB-ZS · TG10 · fmb_ZS · Bp | seeds | 42 43 44 45 46 47 48 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_recall_person | -0.15675675675675677 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_recall_person_lo | -0.22823523508455015 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_recall_person_hi | -0.09615015360983102 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_recall_vehicle | -0.15164835164835166 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_recall_vehicle_lo | -0.24733475479744133 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_recall_vehicle_hi | -0.05713151927437648 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_pearson | -0.20549473627117146 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_pearson_lo | -0.22895707227559145 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_pearson_hi | -0.18115872922818937 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_dists | 0.011729913098471505 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_dists_lo | 0.009805559129281055 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_dists_hi | 0.013819643887171773 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_false_hot_per_img | 1.789250353606789 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_false_hot_per_img_lo | 1.3945898161244694 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_false_hot_per_img_hi | 2.2037128712871286 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_psnr | -0.17798469352939256 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_psnr_lo | -0.19885935977864114 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | d_psnr_hi | -0.15830396890474382 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | c1_4_vs_TG | False |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | c5_i | False |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | c5_ii | False |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | c5_better_than_R2 | False |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | holm_family | D24 registered |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | p_holm_recall_person | 0.0 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | p_holm_false_hot | 0.0 |
| T3.51 | FMB-ZS · TG10 · fmb_ZS · E1_a0.1 | seeds | 42 43 44 45 46 47 48 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_recall_person | -0.10270270270270271 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_recall_person_lo | -0.155383831654082 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_recall_person_hi | -0.05534658720775931 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_recall_vehicle | -0.0989010989010989 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_recall_vehicle_lo | -0.17142857142857143 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_recall_vehicle_hi | -0.029843393868097968 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_pearson | -0.1538912642687887 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_pearson_lo | -0.17308713777400048 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_pearson_hi | -0.13438443640613396 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_dists | 0.009154636740917797 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_dists_lo | 0.007627272046008918 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_dists_hi | 0.010759489445303753 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_false_hot_per_img | 1.3804809052333804 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_false_hot_per_img_lo | 1.0492927864214991 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_false_hot_per_img_hi | 1.7397454031117399 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_psnr | -0.1303382389063514 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_psnr_lo | -0.14541704660738458 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | d_psnr_hi | -0.11606018446640495 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | c1_4_vs_TG | True |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | c5_i | False |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | c5_ii | False |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | c5_better_than_R2 | False |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | holm_family | D24 registered |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | p_holm_recall_person | 0.0 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | p_holm_false_hot | 0.0 |
| T3.52 | FMB-ZS · TG10 · fmb_ZS · E1_a0.2 | seeds | 42 43 44 45 46 47 48 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_recall_person | -0.055598455598455596 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_recall_person_lo | -0.08613883053221287 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_recall_person_hi | -0.027966331460120283 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_recall_vehicle | -0.06373626373626375 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_recall_vehicle_lo | -0.1164935064935065 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_recall_vehicle_hi | -0.015613162878787947 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_pearson | -0.10112721888828989 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_pearson_lo | -0.11475009637267404 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_pearson_hi | -0.08757060060196453 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_dists | 0.006181469402201254 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_dists_lo | 0.0050917543266734006 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_dists_hi | 0.007294547015440207 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_false_hot_per_img | 0.9462517680339464 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_false_hot_per_img_lo | 0.6902050919377651 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_false_hot_per_img_hi | 1.2206859971711455 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_psnr | -0.08389437744853988 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_psnr_lo | -0.09366334017389599 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | d_psnr_hi | -0.07479748062319269 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | c1_4_vs_TG | True |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | c5_i | False |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | c5_ii | False |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | c5_better_than_R2 | False |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | holm_family | D24 registered |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | p_holm_recall_person | 0.0 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | p_holm_false_hot | 0.0 |
| T3.53 | FMB-ZS · TG10 · fmb_ZS · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | label | exploratory (D27) |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_recall_person | -0.023166023166023165 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_recall_person_lo | -0.040585033621201125 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_recall_person_hi | -0.007063399130143866 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_recall_vehicle | -0.03296703296703297 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_recall_vehicle_lo | -0.06666666666666667 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_recall_vehicle_hi | -0.0022666879251700754 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_pearson | -0.04865759718501912 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_pearson_lo | -0.05558763661228963 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_pearson_hi | -0.041800616973871024 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_dists | 0.003026662449080885 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_dists_lo | 0.0024159902506261915 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_dists_hi | 0.0036373183247861117 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_false_hot_per_img | 0.4992927864214994 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_false_hot_per_img_lo | 0.34794908062234803 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_false_hot_per_img_hi | 0.6507072135785004 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_psnr | -0.04036891947582622 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_psnr_lo | -0.045104145656895765 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | d_psnr_hi | -0.03589632127321675 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | c1_4_vs_TG | True |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | c5_i | False |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | c5_ii | False |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | c5_better_than_R2 | False |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | holm_family | D27 exploratory |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | p_holm_recall_person | 0.002 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | p_holm_false_hot | 0.0 |
| T3.54 | FMB-ZS · TG10 · fmb_ZS · E1_a0.4 | seeds | 42 43 44 45 46 47 48 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_recall_person | 0.008494208494208495 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_recall_person_lo | -0.0038830540577434996 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_recall_person_hi | 0.01982328816694141 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_recall_vehicle | 0.048351648351648346 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_recall_vehicle_lo | 0.02073732718894009 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_recall_vehicle_hi | 0.08102988750827142 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_pearson | 0.04069729340282686 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_pearson_lo | 0.03472262194784698 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_pearson_hi | 0.04678502135119735 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_dists | -0.0026971200907533644 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_dists_lo | -0.0033559639305751113 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_dists_hi | -0.002028529585107665 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_false_hot_per_img | -0.30975954738330974 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_false_hot_per_img_lo | -0.4625530410183874 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_false_hot_per_img_hi | -0.1499292786421499 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_psnr | 0.03675062303431181 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_psnr_lo | 0.03240807170845013 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | d_psnr_hi | 0.04122902754983903 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | c1_4_vs_TG | True |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | c5_i | True |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | c5_ii | True |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | c5_better_than_R2 | True |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | holm_family | D24 registered |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | p_holm_recall_person | 1.0 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | p_holm_false_hot | 0.0 |
| T3.55 | FMB-ZS · TG10 · fmb_ZS · E1_a0.6 | seeds | 42 43 44 45 46 47 48 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_recall_person | 0.010038610038610039 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_recall_person_lo | -0.006803625705601389 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_recall_person_hi | 0.027180602344106356 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_recall_vehicle | 0.06593406593406594 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_recall_vehicle_lo | 0.02484472049689441 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_recall_vehicle_hi | 0.11792165141918833 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_pearson | 0.07099072597847021 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_pearson_lo | 0.060380687706078115 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_pearson_hi | 0.08150161786396266 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_dists | -0.00436593035195905 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_dists_lo | -0.005686325852535008 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_dists_hi | -0.0029335694143333567 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_false_hot_per_img | -0.5445544554455445 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_false_hot_per_img_lo | -0.8232319660537485 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_false_hot_per_img_hi | -0.26163366336633687 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_psnr | 0.06993806181284118 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_psnr_lo | 0.06127000420310441 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | d_psnr_hi | 0.07847369602318637 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | c1_4_vs_TG | True |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | c5_i | True |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | c5_ii | True |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | c5_better_than_R2 | True |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | holm_family | D24 registered |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | p_holm_recall_person | 1.0 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | p_holm_false_hot | 0.0 |
| T3.56 | FMB-ZS · TG10 · fmb_ZS · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_recall_person | 0.0007722007722007734 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_recall_person_lo | -0.0205145986471334 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_recall_person_hi | 0.02186700710082455 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_recall_vehicle | 0.06813186813186814 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_recall_vehicle_lo | 0.017851027397260275 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_recall_vehicle_hi | 0.1283695652173913 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_pearson | 0.09069546113209986 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_pearson_lo | 0.07683519957849497 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_pearson_hi | 0.10449125447932174 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_dists | -0.004751437330899173 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_dists_lo | -0.006757244448780781 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_dists_hi | -0.002570804650302964 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_false_hot_per_img | -0.644978783592645 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_false_hot_per_img_lo | -1.0198373408769446 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_false_hot_per_img_hi | -0.2743635077793495 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_psnr | 0.09931847047453132 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_psnr_lo | 0.08681709216339578 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | d_psnr_hi | 0.11182464034973882 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | c1_4_vs_TG | True |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | c5_i | True |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | c5_ii | True |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | c5_better_than_R2 | True |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | holm_family | D24 registered |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | p_holm_recall_person | 1.0 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | p_holm_false_hot | 0.002 |
| T3.57 | FMB-ZS · TG10 · fmb_ZS · E1_a0.8 | seeds | 42 43 44 45 46 47 48 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_recall_person | -0.003861003861003858 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_recall_person_lo | -0.03512042362697343 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_recall_person_hi | 0.026135908526572924 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_recall_vehicle | 0.07692307692307693 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_recall_vehicle_lo | 0.016386021044298576 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_recall_vehicle_hi | 0.15001447876447868 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_pearson | 0.10120385749828754 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_pearson_lo | 0.0851689120916258 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_pearson_hi | 0.11772663343952681 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_dists | -0.003914112797455314 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_dists_lo | -0.006609137424809131 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_dists_hi | -0.001075401113399559 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_false_hot_per_img | -0.4879773691654879 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_false_hot_per_img_lo | -0.9095120226308346 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_false_hot_per_img_hi | -0.039603960396039535 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_psnr | 0.12498000940140686 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_psnr_lo | 0.10864303961031731 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | d_psnr_hi | 0.14140583686383373 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | c1_4_vs_TG | True |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | c5_i | True |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | c5_ii | False |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | c5_better_than_R2 | False |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | holm_family | D24 registered |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | p_holm_recall_person | 1.0 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | p_holm_false_hot | 0.026 |
| T3.58 | FMB-ZS · TG10 · fmb_ZS · E1_a0.9 | seeds | 42 43 44 45 46 47 48 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_recall_person | -0.0015444015444015444 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_recall_person_lo | -0.006493506493506493 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_recall_person_hi | 0.0024630541871921183 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_recall_vehicle | 0.010989010989010992 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_recall_vehicle_lo | 0.0 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_recall_vehicle_hi | 0.023515672091621417 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_pearson | 0.003571931963275981 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_pearson_lo | 0.0025456738709480945 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_pearson_hi | 0.004799489421769254 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_dists | -0.0008058762597011239 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_dists_lo | -0.001075793139330325 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_dists_hi | -0.0005369206784755987 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_false_hot_per_img | 0.7835926449787834 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_false_hot_per_img_lo | 0.63504243281471 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_false_hot_per_img_hi | 0.9321074964639321 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_psnr | 0.006035470769996943 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_psnr_lo | 0.004294676109119153 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | d_psnr_hi | 0.008015295323846455 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | c1_4_vs_TG | True |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | c5_i | False |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | c5_ii | True |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | c5_better_than_R2 | False |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | holm_family | D24 registered |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | p_holm_recall_person | 1.0 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.59 | FMB-ZS · TG10 · fmb_ZS · E2a-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_recall_person | -0.16756756756756758 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_recall_person_lo | -0.24102775560876116 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_recall_person_hi | -0.10440976238673619 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_recall_vehicle | -0.13626373626373628 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_recall_vehicle_lo | -0.22774467013597446 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_recall_vehicle_hi | -0.04017857142857143 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_pearson | -0.24343297338709402 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_pearson_lo | -0.27076858988112323 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_pearson_hi | -0.21523967126180463 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_dists | 0.01413890532784732 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_dists_lo | 0.011809115692127468 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_dists_hi | 0.01672733435133898 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_false_hot_per_img | 2.6350777934936347 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_false_hot_per_img_lo | 2.255940594059406 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_false_hot_per_img_hi | 3.038224893917963 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_psnr | -0.21400945606790975 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_psnr_lo | -0.23957669307311827 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | d_psnr_hi | -0.18982232313809916 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | c1_4_vs_TG | False |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | c5_i | False |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | c5_ii | False |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | c5_better_than_R2 | False |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | holm_family | D24 registered |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | p_holm_recall_person | 0.0 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | p_holm_false_hot | 0.0 |
| T3.60 | FMB-ZS · TG10 · fmb_ZS · E2a-TG | seeds | 42 43 44 45 46 47 48 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_recall_person | 0.005405405405405406 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_recall_person_lo | -0.0029761904761904747 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_recall_person_hi | 0.01465201465201465 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_recall_vehicle | 0.03076923076923077 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_recall_vehicle_lo | 0.011709601873536299 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_recall_vehicle_hi | 0.05009527152384293 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_pearson | 0.005151583476657364 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_pearson_lo | 0.003250272604731427 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_pearson_hi | 0.007156254319826614 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_dists | -0.002106170248378746 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_dists_lo | -0.002577937814295876 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_dists_hi | -0.0016493720682283226 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_false_hot_per_img | 1.3606789250353608 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_false_hot_per_img_lo | 1.0975954738330977 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_false_hot_per_img_hi | 1.649222065063649 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_psnr | 0.018056601838601062 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_psnr_lo | 0.014115619053680936 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | d_psnr_hi | 0.02241301825514525 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | c1_4_vs_TG | True |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | c5_i | False |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | c5_ii | True |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | c5_better_than_R2 | False |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | holm_family | D24 registered |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | p_holm_recall_person | 1.0 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.61 | FMB-ZS · TG10 · fmb_ZS · E2b-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_recall_person | -0.06332046332046333 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_recall_person_lo | -0.11521368600467141 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_recall_person_hi | -0.014126798260287732 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_recall_vehicle | -0.1076923076923077 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_recall_vehicle_lo | -0.19868369222689078 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_recall_vehicle_hi | -0.020033133681661878 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_pearson | -0.23218790101213604 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_pearson_lo | -0.25999296677397155 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_pearson_hi | -0.20357234038358768 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_dists | 0.012726806556175366 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_dists_lo | 0.010385586694611964 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_dists_hi | 0.015340866304482037 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_false_hot_per_img | 3.141442715700142 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_false_hot_per_img_lo | 2.749469589816124 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_false_hot_per_img_hi | 3.550247524752475 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_psnr | -0.1881033356010914 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_psnr_lo | -0.2145281191138292 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | d_psnr_hi | -0.16342207302304704 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | c1_4_vs_TG | True |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | c5_i | False |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | c5_ii | False |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | c5_better_than_R2 | False |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | holm_family | D24 registered |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | p_holm_recall_person | 0.088 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | p_holm_false_hot | 0.0 |
| T3.62 | FMB-ZS · TG10 · fmb_ZS · E2b-TG | seeds | 42 43 44 45 46 47 48 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_recall_person | -0.0023166023166023165 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_recall_person_lo | -0.007598784194528875 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_recall_person_hi | 0.00220941723198547 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_recall_vehicle | 0.010989010989010992 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_recall_vehicle_lo | 0.0 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_recall_vehicle_hi | 0.023515672091621417 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_pearson | 0.002398758378546511 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_pearson_lo | 0.0016251117792202546 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_pearson_hi | 0.003325323447287786 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_dists | -0.0007307008637840733 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_dists_lo | -0.000926686644029244 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_dists_hi | -0.0005313458158078742 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_false_hot_per_img | 0.6195190947666195 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_false_hot_per_img_lo | 0.49504950495049505 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_false_hot_per_img_hi | 0.751096181046676 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_psnr | 0.00519300426972225 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_psnr_lo | 0.0037828305959245884 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | d_psnr_hi | 0.006775065075158092 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | c1_4_vs_TG | True |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | c5_i | False |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | c5_ii | True |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | c5_better_than_R2 | False |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | holm_family | D24 registered |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | p_holm_recall_person | 1.0 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.63 | FMB-ZS · TG10 · fmb_ZS · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_recall_person | -0.16525096525096525 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_recall_person_lo | -0.23913130713936764 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_recall_person_hi | -0.10164636663914121 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_recall_vehicle | -0.15604395604395604 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_recall_vehicle_lo | -0.2582627118644068 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_recall_vehicle_hi | -0.05404198841698849 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_pearson | -0.24550981846462425 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_pearson_lo | -0.2727342085562471 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_pearson_hi | -0.21721109014597023 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_dists | 0.014213075376536748 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_dists_lo | 0.011921603283653513 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_dists_hi | 0.01674055105144497 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_false_hot_per_img | 2.445544554455446 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_false_hot_per_img_lo | 2.0550565770862796 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_false_hot_per_img_hi | 2.872736916548798 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_psnr | -0.2173604570930593 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_psnr_lo | -0.2430771118214099 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | d_psnr_hi | -0.19321036900695313 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | c1_4_vs_TG | False |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | c5_i | False |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | c5_ii | False |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | c5_better_than_R2 | False |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | holm_family | D24 registered |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | p_holm_recall_person | 0.0 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | p_holm_false_hot | 0.0 |
| T3.64 | FMB-ZS · TG10 · fmb_ZS · E2c-TG | seeds | 42 43 44 45 46 47 48 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_recall_person | 0.005405405405405404 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_recall_person_lo | -0.017174797994040977 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_recall_person_hi | 0.030557702648205384 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_recall_vehicle | -0.06813186813186814 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_recall_vehicle_lo | -0.12857728337236535 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_recall_vehicle_hi | -0.013803937997486497 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_pearson | -0.08980309002001684 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_pearson_lo | -0.10016143177057435 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_pearson_hi | -0.07900210426912592 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_dists | 0.009051022464281893 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_dists_lo | 0.007031214953110409 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_dists_hi | 0.01119893114219206 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_false_hot_per_img | 1.4158415841584158 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_false_hot_per_img_lo | 1.1824611032531824 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_false_hot_per_img_hi | 1.652050919377652 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_psnr | 0.06346464878231747 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_psnr_lo | 0.054173854681557915 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | d_psnr_hi | 0.07272798488030298 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | c1_4_vs_TG | True |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | c5_i | False |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | c5_ii | False |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | c5_better_than_R2 | False |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | holm_family | D24 registered |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | p_holm_recall_person | 1.0 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | p_holm_false_hot | 0.0 |
| T3.65 | FMB-ZS · TG10 · fmb_ZS · E3_p1 | seeds | 42 43 44 45 46 47 48 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_recall_person | 0.0007722007722007695 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_recall_person_lo | -0.023017676767676767 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_recall_person_hi | 0.02710982658959535 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_recall_vehicle | -0.06593406593406594 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_recall_vehicle_lo | -0.1266921233902366 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_recall_vehicle_hi | -0.009367681498829042 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_pearson | -0.09831837244574992 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_pearson_lo | -0.10940230273566404 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_pearson_hi | -0.0868562771490845 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_dists | 0.010511364255632672 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_dists_lo | 0.008400349358348227 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_dists_hi | 0.012770985572830337 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_false_hot_per_img | 1.702970297029703 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_false_hot_per_img_lo | 1.4426803394625176 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_false_hot_per_img_hi | 1.9717468175388964 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_psnr | 0.06805938666851027 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_psnr_lo | 0.05858111148454194 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | d_psnr_hi | 0.07783852770245389 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | c1_4_vs_TG | True |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | c5_i | False |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | c5_ii | False |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | c5_better_than_R2 | False |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | holm_family | D24 registered |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | p_holm_recall_person | 1.0 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | p_holm_false_hot | 0.0 |
| T3.66 | FMB-ZS · TG10 · fmb_ZS · E3_pinf | seeds | 42 43 44 45 46 47 48 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_recall_person | 0.0015444015444015444 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_recall_person_lo | -0.0023942537909018356 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_recall_person_hi | 0.005953160059835448 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_recall_vehicle | 0.013186813186813187 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_recall_vehicle_lo | -0.002132196162046911 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_recall_vehicle_hi | 0.028581780538302227 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_pearson | 0.002864895682291779 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_pearson_lo | 0.0020557947623666578 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_pearson_hi | 0.0038295550051340556 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_dists | -0.0006837808689259266 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_dists_lo | -0.0008651335849454028 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_dists_hi | -0.0005141836104444295 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_false_hot_per_img | 0.4512022630834512 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_false_hot_per_img_lo | 0.35074257425742583 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_false_hot_per_img_hi | 0.5573196605374822 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_psnr | 0.005493370260791118 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_psnr_lo | 0.004073879077866035 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | d_psnr_hi | 0.007027905640490924 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | c1_4_vs_TG | True |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | c5_i | False |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | c5_ii | True |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | c5_better_than_R2 | False |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | holm_family | D24 registered |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | p_holm_recall_person | 1.0 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | p_holm_false_hot | 0.0 |
| T3.67 | FMB-ZS · TG10 · fmb_ZS · E4-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_recall_person | -0.1667953667953668 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_recall_person_lo | -0.23921427179691776 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_recall_person_hi | -0.10267619680851066 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_recall_vehicle | -0.16043956043956042 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_recall_vehicle_lo | -0.2639225181598063 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_recall_vehicle_hi | -0.056196026053864236 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_pearson | -0.2450702195213427 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_pearson_lo | -0.27225141327071006 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_pearson_hi | -0.21683167802279288 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_dists | 0.014112129953276155 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_dists_lo | 0.0118535441938795 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_dists_hi | 0.016608958981508378 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_false_hot_per_img | 2.2758132956152757 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_false_hot_per_img_lo | 1.874009900990099 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_false_hot_per_img_hi | 2.7001414427157 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_psnr | -0.21669992202048913 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_psnr_lo | -0.24249932351295952 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | d_psnr_hi | -0.19266153362963584 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | c1_4_vs_TG | False |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | c5_i | False |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | c5_ii | False |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | c5_better_than_R2 | False |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | holm_family | D24 registered |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | p_holm_recall_person | 0.0 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | p_holm_false_hot | 0.0 |
| T3.68 | FMB-ZS · TG10 · fmb_ZS · E4-TG | seeds | 42 43 44 45 46 47 48 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | label | exploratory (D29) |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_recall_person | 0.0 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_recall_person_lo | -0.0022091310751104574 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_recall_person_hi | 0.0022918258212375866 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_recall_vehicle | 0.0 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_recall_vehicle_lo | 0.0 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_recall_vehicle_hi | 0.0 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_pearson | -0.0006690967723601347 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_pearson_lo | -0.000996991719311421 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_pearson_hi | -0.000380801105916486 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_dists | -0.00010706469737387054 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_dists_lo | -0.0001534149619347912 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_dists_hi | -6.232137724378215e-05 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_false_hot_per_img | 0.15134370579915132 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_false_hot_per_img_lo | 0.10325318246110328 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_false_hot_per_img_hi | 0.19943422913719944 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_psnr | 0.00024072646773141686 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_psnr_lo | 0.00012572587800551408 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | d_psnr_hi | 0.0003809603576090283 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | c1_4_vs_TG | True |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | c5_i | False |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | c5_ii | True |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | c5_better_than_R2 | False |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | holm_family | D29 exploratory |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | p_holm_recall_person | 1.0 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | p_holm_false_hot | 0.0 |
| T3.69 | FMB-ZS · TG10 · fmb_ZS · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | d_dists | 0.0 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.70 | FMB-ZS · TG10 · fmb_ZS · E8 (κ*=∞) | c5_better_than_R2 | False |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_recall_person | -0.020874103065883887 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_recall_person_lo | -0.0553694933153651 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_recall_person_hi | 0.0150721662045483 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_recall_vehicle | -0.1461038961038961 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_recall_vehicle_lo | -0.23657299634186899 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_recall_vehicle_hi | -0.04997061482820991 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_pearson | -0.03332492066114923 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_pearson_lo | -0.04683594762890987 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_pearson_hi | -0.019438647359207698 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_dists | 0.03948701727147005 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_dists_lo | 0.03468560096074124 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_dists_hi | 0.044601108537644756 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_false_hot_per_img | 1.1261160714285714 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_false_hot_per_img_lo | 0.7789899553571428 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_false_hot_per_img_hi | 1.4854910714285714 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_psnr | -1.5590421244533876 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_psnr_lo | -1.9394145820229427 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | d_psnr_hi | -1.2247798198131492 |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | c1_4_vs_TG | False |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | c5_i | False |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | c5_ii | False |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | c5_better_than_R2 | False |
| T3.71 | FMB-ALL · TG7 · fmb7 · B | seeds | 42 43 44 45 46 47 48 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_recall_person | -0.02022178734507501 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_recall_person_lo | -0.054843497734492985 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_recall_person_hi | 0.01565901916628148 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_recall_vehicle | -0.14772727272727273 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_recall_vehicle_lo | -0.2385865478018362 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_recall_vehicle_hi | -0.051239839736216555 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_pearson | -0.0333123251676648 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_pearson_lo | -0.046869804967680485 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_pearson_hi | -0.019470891459772762 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_dists | 0.024631839236434624 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_dists_lo | 0.020996454148876423 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_dists_hi | 0.028281550757739006 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_false_hot_per_img | 1.1171875 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_false_hot_per_img_lo | 0.7712053571428572 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_false_hot_per_img_hi | 1.478822544642857 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_psnr | -0.8885958663674272 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_psnr_lo | -1.1260980279252368 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | d_psnr_hi | -0.681188028879964 |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | c1_4_vs_TG | False |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | c5_i | False |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | c5_ii | False |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | c5_better_than_R2 | False |
| T3.72 | FMB-ALL · TG7 · fmb7 · Bp | seeds | 42 43 44 45 46 47 48 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_recall_person | -0.09523809523809525 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_recall_person_lo | -0.14222503160556257 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_recall_person_hi | -0.0452483003251552 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_recall_vehicle | 0.014610389610389608 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_recall_vehicle_lo | -0.06250250802568219 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_recall_vehicle_hi | 0.08536635427930633 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_pearson | -0.03647870716903994 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_pearson_lo | -0.05288413189358465 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_pearson_hi | -0.021642496332136454 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_dists | 0.00487174861285151 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_dists_lo | 0.0010960668629529525 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_dists_hi | 0.00844286733135885 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_false_hot_per_img | 1.34375 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_false_hot_per_img_lo | 1.0803571428571428 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_false_hot_per_img_hi | 1.611690848214285 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_psnr | 0.010120902926819306 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_psnr_lo | -0.12898903655494307 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | d_psnr_hi | 0.16012434292364788 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | c1_4_vs_TG | False |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | c5_i | False |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | c5_ii | False |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | c5_better_than_R2 | False |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | holm_family | D24 registered |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | p_holm_recall_person | 0.0 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | p_holm_false_hot | 0.0 |
| T3.73 | FMB-ALL · TG7 · fmb7 · E1_a0.1 | seeds | 42 43 44 45 46 47 48 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_recall_person | -0.04044357469015004 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_recall_person_lo | -0.06883512828634779 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_recall_person_hi | -0.011452022897707578 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_recall_vehicle | 0.014610389610389603 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_recall_vehicle_lo | -0.054515339274111195 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_recall_vehicle_hi | 0.078831417624521 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_pearson | -0.024144419802784155 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_pearson_lo | -0.03751362482822613 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_pearson_hi | -0.01223814305316315 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_dists | 0.00151940340898475 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_dists_lo | -0.001602992582077882 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_dists_hi | 0.0044632721543312074 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_false_hot_per_img | 0.9854910714285714 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_false_hot_per_img_lo | 0.7589006696428571 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_false_hot_per_img_hi | 1.2255022321428568 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_psnr | 0.10493570946475034 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_psnr_lo | -0.01460400067537548 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | d_psnr_hi | 0.23617084828630863 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | c1_4_vs_TG | True |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | c5_i | False |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | c5_ii | False |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | c5_better_than_R2 | False |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | holm_family | D24 registered |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | p_holm_recall_person | 0.13 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | p_holm_false_hot | 0.0 |
| T3.74 | FMB-ALL · TG7 · fmb7 · E1_a0.2 | seeds | 42 43 44 45 46 47 48 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_recall_person | -0.0136986301369863 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_recall_person_lo | -0.03265964450296247 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_recall_person_hi | 0.0053817741386558695 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_recall_vehicle | 0.012987012987012981 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_recall_vehicle_lo | -0.043958966565349554 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_recall_vehicle_hi | 0.06411149825783967 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_pearson | -0.013601431820791389 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_pearson_lo | -0.02323474589626892 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_pearson_hi | -0.005132708503295422 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_dists | -0.0013594799625630274 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_dists_lo | -0.0034543591859389324 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_dists_hi | 0.0006497647494685889 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_false_hot_per_img | 0.6551339285714286 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_false_hot_per_img_lo | 0.47653459821428573 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_false_hot_per_img_hi | 0.8426618303571427 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_psnr | 0.12750686356822857 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_psnr_lo | 0.04088513851547493 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | d_psnr_hi | 0.22247627857978883 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | c1_4_vs_TG | True |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | c5_i | False |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | c5_ii | False |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | c5_better_than_R2 | False |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | holm_family | D24 registered |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | p_holm_recall_person | 1.0 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | p_holm_false_hot | 0.0 |
| T3.75 | FMB-ALL · TG7 · fmb7 · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | label | exploratory (D27) |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_recall_person | 0.003913894324853228 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_recall_person_lo | -0.008322790162714387 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_recall_person_hi | 0.01617635733538696 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_recall_vehicle | 0.0016233766233766213 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_recall_vehicle_lo | -0.03422619047619047 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_recall_vehicle_hi | 0.03007518796992481 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_pearson | -0.005308538370270229 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_pearson_lo | -0.010275352063649984 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_pearson_hi | -0.0009243316878088181 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_dists | -0.0019349025220287087 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_dists_lo | -0.002971584249515922 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_dists_hi | -0.0008928611692117182 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_false_hot_per_img | 0.2946428571428571 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_false_hot_per_img_lo | 0.18747209821428565 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_false_hot_per_img_hi | 0.4051339285714286 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_psnr | 0.0881861886176257 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_psnr_lo | 0.04328415139332416 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | d_psnr_hi | 0.13759330997092534 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | c1_4_vs_TG | True |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | c5_i | False |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | c5_ii | False |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | c5_better_than_R2 | False |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | holm_family | D27 exploratory |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | p_holm_recall_person | 1.0 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | p_holm_false_hot | 0.0 |
| T3.76 | FMB-ALL · TG7 · fmb7 · E1_a0.4 | seeds | 42 43 44 45 46 47 48 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_recall_person | 0.001304631441617744 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_recall_person_lo | -0.012337662337662337 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_recall_person_hi | 0.01530612244897959 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_recall_vehicle | -0.014610389610389608 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_recall_vehicle_lo | -0.04503309905197776 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_recall_vehicle_hi | 0.01806764806965285 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_pearson | 0.001291815301342906 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_pearson_lo | -0.002753379515320347 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_pearson_hi | 0.005742956180556328 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_dists | 0.0030569936791244815 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_dists_lo | 0.002164939567750814 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_dists_hi | 0.00397355837967931 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_false_hot_per_img | -0.07589285714285714 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_false_hot_per_img_lo | -0.16294642857142855 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_false_hot_per_img_hi | 0.008928571428571432 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_psnr | -0.12662364472040233 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_psnr_lo | -0.177585216907837 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | d_psnr_hi | -0.08054433657170916 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | c1_4_vs_TG | True |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | c5_i | False |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | c5_ii | True |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | c5_better_than_R2 | False |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | holm_family | D24 registered |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | p_holm_recall_person | 1.0 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | p_holm_false_hot | 0.16 |
| T3.77 | FMB-ALL · TG7 · fmb7 · E1_a0.6 | seeds | 42 43 44 45 46 47 48 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_recall_person | 0.0065231572080887154 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_recall_person_lo | -0.013277823281874135 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_recall_person_hi | 0.02706104468219005 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_recall_vehicle | -0.06006493506493505 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_recall_vehicle_lo | -0.10787249550276036 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_recall_vehicle_hi | -0.0064170179740003315 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_pearson | -0.001908228026699713 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_pearson_lo | -0.009123795546947065 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_pearson_hi | 0.006062470915178959 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_dists | 0.007397435684593356 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_dists_lo | 0.005733822342084379 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_dists_hi | 0.009134084774523364 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_false_hot_per_img | 0.00558035714285714 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_false_hot_per_img_lo | -0.14620535714285715 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_false_hot_per_img_hi | 0.15848214285714282 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_psnr | -0.28379425145381215 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_psnr_lo | -0.38501061731125497 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | d_psnr_hi | -0.19270364089503222 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | c1_4_vs_TG | True |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | c5_i | False |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | c5_ii | False |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | c5_better_than_R2 | False |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | holm_family | D24 registered |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | p_holm_recall_person | 1.0 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | p_holm_false_hot | 0.947 |
| T3.78 | FMB-ALL · TG7 · fmb7 · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_recall_person | 0.001956947162426615 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_recall_person_lo | -0.023258530754183868 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_recall_person_hi | 0.02797859482220835 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_recall_vehicle | -0.09577922077922078 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_recall_vehicle_lo | -0.1654921153209546 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_recall_vehicle_hi | -0.019630879790940838 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_pearson | -0.009241525060204186 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_pearson_lo | -0.01895281059695892 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_pearson_hi | 0.0011635046055475742 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_dists | 0.012491389537344171 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_dists_lo | 0.010090769374857146 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_dists_hi | 0.014949111887386868 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_false_hot_per_img | 0.3292410714285715 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_false_hot_per_img_lo | 0.10597098214285715 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_false_hot_per_img_hi | 0.5591517857142858 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_psnr | -0.46591853400550204 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_psnr_lo | -0.6150137976357064 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | d_psnr_hi | -0.3332766943897965 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | c1_4_vs_TG | True |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | c5_i | False |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | c5_ii | False |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | c5_better_than_R2 | False |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | holm_family | D24 registered |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | p_holm_recall_person | 1.0 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | p_holm_false_hot | 0.006 |
| T3.79 | FMB-ALL · TG7 · fmb7 · E1_a0.8 | seeds | 42 43 44 45 46 47 48 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_recall_person | -0.0013046314416177425 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_recall_person_lo | -0.029968684309039074 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_recall_person_hi | 0.03086994962443634 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_recall_vehicle | -0.12337662337662338 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_recall_vehicle_lo | -0.2099168238724061 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_recall_vehicle_hi | -0.03382691422433639 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_pearson | -0.019966198899632116 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_pearson_lo | -0.03180623470196443 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_pearson_hi | -0.007543956532063788 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_dists | 0.0183687027133241 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_dists_lo | 0.015321381744073366 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_dists_hi | 0.02147911824985426 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_false_hot_per_img | 0.6651785714285714 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_false_hot_per_img_lo | 0.3760602678571428 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_false_hot_per_img_hi | 0.9643136160714284 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_psnr | -0.6687406438079174 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_psnr_lo | -0.8649075278677377 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | d_psnr_hi | -0.49755636002412906 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | c1_4_vs_TG | False |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | c5_i | False |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | c5_ii | False |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | c5_better_than_R2 | False |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | holm_family | D24 registered |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | p_holm_recall_person | 1.0 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | p_holm_false_hot | 0.0 |
| T3.80 | FMB-ALL · TG7 · fmb7 · E1_a0.9 | seeds | 42 43 44 45 46 47 48 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_recall_person | -0.0026092628832354854 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_recall_person_lo | -0.01010796579443265 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_recall_person_hi | 0.004167029616724736 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_recall_vehicle | -0.0032467532467532474 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_recall_vehicle_lo | -0.013975916453537936 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_recall_vehicle_hi | 0.00821256730438766 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_pearson | -0.0012964178595533985 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_pearson_lo | -0.001970001476525838 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_pearson_hi | -0.0006475521363687688 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_dists | -0.00020501920155116283 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_dists_lo | -0.00043219917404408115 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_dists_hi | 3.0196272597024198e-05 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_false_hot_per_img | 0.6216517857142857 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_false_hot_per_img_lo | 0.49999999999999994 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_false_hot_per_img_hi | 0.7511160714285714 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_psnr | -0.0642845913212701 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_psnr_lo | -0.09139516529714717 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | d_psnr_hi | -0.04047002749115438 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | c1_4_vs_TG | True |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | c5_i | False |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | c5_ii | True |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | c5_better_than_R2 | False |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | holm_family | D24 registered |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | p_holm_recall_person | 1.0 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.81 | FMB-ALL · TG7 · fmb7 · E2a-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_recall_person | -0.11285061969993478 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_recall_person_lo | -0.16435845244648226 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_recall_person_hi | -0.05995171535296853 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_recall_vehicle | 0.014610389610389608 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_recall_vehicle_lo | -0.06991109422492402 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_recall_vehicle_hi | 0.09624422502038225 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_pearson | -0.04897363567421694 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_pearson_lo | -0.06733764931837001 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_pearson_hi | -0.03176382241272744 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_dists | 0.004718091244600259 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_dists_lo | 0.000980965622833798 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_dists_hi | 0.008168282968657355 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_false_hot_per_img | 2.116071428571429 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_false_hot_per_img_lo | 1.8280970982142857 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_false_hot_per_img_hi | 2.4052455357142852 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_psnr | -0.21312155895540968 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_psnr_lo | -0.34208353343155584 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | d_psnr_hi | -0.07638547209948154 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | c1_4_vs_TG | False |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | c5_i | False |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | c5_ii | False |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | c5_better_than_R2 | False |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | holm_family | D24 registered |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | p_holm_recall_person | 0.0 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | p_holm_false_hot | 0.0 |
| T3.82 | FMB-ALL · TG7 · fmb7 · E2a-TG | seeds | 42 43 44 45 46 47 48 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_recall_person | 0.002609262883235486 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_recall_person_lo | -0.005547850208044382 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_recall_person_hi | 0.011751130284417379 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_recall_vehicle | -0.011363636363636364 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_recall_vehicle_lo | -0.04232949590092447 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_recall_vehicle_hi | 0.013392857142857142 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_pearson | -0.0022958757980404733 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_pearson_lo | -0.003612378658137359 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_pearson_hi | -0.0010785302520838734 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_dists | -0.00050008759206655 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_dists_lo | -0.0008563393135460044 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_dists_hi | -0.00014206804791275156 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_false_hot_per_img | 1.3314732142857144 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_false_hot_per_img_lo | 1.0903738839285713 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_false_hot_per_img_hi | 1.5892857142857144 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_psnr | -0.10358621896937303 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_psnr_lo | -0.15050964330924282 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | d_psnr_hi | -0.06442065720465433 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | c1_4_vs_TG | True |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | c5_i | False |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | c5_ii | True |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | c5_better_than_R2 | False |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | holm_family | D24 registered |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | p_holm_recall_person | 1.0 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.83 | FMB-ALL · TG7 · fmb7 · E2b-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_recall_person | -0.052837573385518595 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_recall_person_lo | -0.09503082482993197 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_recall_person_hi | -0.014071162527248094 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_recall_vehicle | 0.009740259740259737 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_recall_vehicle_lo | -0.0721685848833615 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_recall_vehicle_hi | 0.0952380952380952 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_pearson | -0.0477486902591406 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_pearson_lo | -0.06593428618979698 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_pearson_hi | -0.03130842581379634 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_dists | 0.003785765754933262 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_dists_lo | 0.00011557610789124023 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_dists_hi | 0.0070766345165213735 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_false_hot_per_img | 2.869419642857143 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_false_hot_per_img_lo | 2.566908482142857 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_false_hot_per_img_hi | 3.1953125 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_psnr | -0.2642683163688249 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_psnr_lo | -0.38608327581051993 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | d_psnr_hi | -0.13718573242443804 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | c1_4_vs_TG | True |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | c5_i | False |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | c5_ii | False |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | c5_better_than_R2 | False |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | holm_family | D24 registered |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | p_holm_recall_person | 0.112 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | p_holm_false_hot | 0.0 |
| T3.84 | FMB-ALL · TG7 · fmb7 · E2b-TG | seeds | 42 43 44 45 46 47 48 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_recall_person | 0.0 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_recall_person_lo | -0.005925636383585692 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_recall_person_hi | 0.00584482298523394 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_recall_vehicle | -6.30808536718839e-19 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_recall_vehicle_lo | -0.009966777408637873 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_recall_vehicle_hi | 0.01058201058201058 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_pearson | -0.0010278512336325486 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_pearson_lo | -0.0016187061599042475 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_pearson_hi | -0.000489213215600138 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_dists | -0.00016047083601659548 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_dists_lo | -0.000355144582232649 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_dists_hi | 4.331232576954284e-05 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_false_hot_per_img | 0.4821428571428571 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_false_hot_per_img_lo | 0.3839006696428572 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_false_hot_per_img_hi | 0.5881696428571428 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_psnr | -0.052658120238034414 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_psnr_lo | -0.07746820361755369 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | d_psnr_hi | -0.03211023581375613 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | c1_4_vs_TG | True |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | c5_i | False |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | c5_ii | True |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | c5_better_than_R2 | False |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | holm_family | D24 registered |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | p_holm_recall_person | 1.0 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.85 | FMB-ALL · TG7 · fmb7 · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_recall_person | -0.11350293542074365 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_recall_person_lo | -0.16546027442158429 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_recall_person_hi | -0.05968729040912143 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_recall_vehicle | 0.008116883116883107 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_recall_vehicle_lo | -0.08163265306122447 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_recall_vehicle_hi | 0.0919607782004115 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_pearson | -0.049486722733619155 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_pearson_lo | -0.06790952550204385 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_pearson_hi | -0.03228953432542752 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_dists | 0.0047856732777186795 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_dists_lo | 0.0010059763241787346 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_dists_hi | 0.008190081204686844 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_false_hot_per_img | 2.0111607142857144 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_false_hot_per_img_lo | 1.7376953125 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_false_hot_per_img_hi | 2.290206473214286 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_psnr | -0.20433892946840573 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_psnr_lo | -0.3365065950428398 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | d_psnr_hi | -0.06508782371314659 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | c1_4_vs_TG | False |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | c5_i | False |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | c5_ii | False |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | c5_better_than_R2 | False |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | holm_family | D24 registered |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | p_holm_recall_person | 0.0 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | p_holm_false_hot | 0.0 |
| T3.86 | FMB-ALL · TG7 · fmb7 · E2c-TG | seeds | 42 43 44 45 46 47 48 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_recall_person | -0.0136986301369863 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_recall_person_lo | -0.03795130461165049 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_recall_person_hi | 0.011260922472437243 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_recall_vehicle | -0.006493506493506496 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_recall_vehicle_lo | -0.06065453728661276 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_recall_vehicle_hi | 0.03958930961943009 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_pearson | -0.0216858288867357 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_pearson_lo | -0.027574569459850155 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_pearson_hi | -0.01591916877129149 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_dists | 0.00943534432625284 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_dists_lo | 0.007098836991251732 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_dists_hi | 0.011849620227911035 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_false_hot_per_img | 1.4988839285714288 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_false_hot_per_img_lo | 1.2633649553571429 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_false_hot_per_img_hi | 1.734375 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_psnr | -0.16294543077517126 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_psnr_lo | -0.23149362443442514 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | d_psnr_hi | -0.09578760007873433 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | c1_4_vs_TG | True |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | c5_i | False |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | c5_ii | False |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | c5_better_than_R2 | False |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | holm_family | D24 registered |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | p_holm_recall_person | 1.0 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | p_holm_false_hot | 0.0 |
| T3.87 | FMB-ALL · TG7 · fmb7 · E3_p1 | seeds | 42 43 44 45 46 47 48 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_recall_person | -0.013698630136986304 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_recall_person_lo | -0.03724746932641974 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_recall_person_hi | 0.011043279729998008 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_recall_vehicle | -0.009740259740259742 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_recall_vehicle_lo | -0.06271968449668798 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_recall_vehicle_hi | 0.034586466165413526 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_pearson | -0.024030847038700492 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_pearson_lo | -0.02980735743759412 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_pearson_hi | -0.018266387622284726 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_dists | 0.011718493140473659 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_dists_lo | 0.00924560753909909 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_dists_hi | 0.0142934221394208 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_false_hot_per_img | 1.6629464285714286 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_false_hot_per_img_lo | 1.4240513392857141 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_false_hot_per_img_hi | 1.9096261160714283 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_psnr | -0.21922327576376835 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_psnr_lo | -0.2920894259877309 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | d_psnr_hi | -0.1523338951439951 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | c1_4_vs_TG | True |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | c5_i | False |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | c5_ii | False |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | c5_better_than_R2 | False |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | holm_family | D24 registered |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | p_holm_recall_person | 1.0 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | p_holm_false_hot | 0.0 |
| T3.88 | FMB-ALL · TG7 · fmb7 · E3_pinf | seeds | 42 43 44 45 46 47 48 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_recall_person | 0.003261578604044358 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_recall_person_lo | -0.003232429335370512 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_recall_person_hi | 0.010661478986907913 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_recall_vehicle | -6.30808536718839e-19 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_recall_vehicle_lo | -0.009966777408637873 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_recall_vehicle_hi | 0.01058201058201058 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_pearson | -0.0008508080010808996 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_pearson_lo | -0.0014220441908569133 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_pearson_hi | -0.0003268160142281178 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_dists | -0.000210098149825115 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_dists_lo | -0.0004006701440227286 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_dists_hi | -1.7600195748465564e-05 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_false_hot_per_img | 0.36383928571428575 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_false_hot_per_img_lo | 0.2790178571428572 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_false_hot_per_img_hi | 0.4542410714285714 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_psnr | -0.04774368683238578 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_psnr_lo | -0.07050392503114027 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | d_psnr_hi | -0.028832378632160368 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | c1_4_vs_TG | True |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | c5_i | False |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | c5_ii | True |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | c5_better_than_R2 | False |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | holm_family | D24 registered |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | p_holm_recall_person | 1.0 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | p_holm_false_hot | 0.0 |
| T3.89 | FMB-ALL · TG7 · fmb7 · E4-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_recall_person | -0.10763209393346379 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_recall_person_lo | -0.160036525974026 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_recall_person_hi | -0.05298207514316671 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_recall_vehicle | 0.009740259740259737 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_recall_vehicle_lo | -0.08164350846721669 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_recall_vehicle_hi | 0.09360697137868669 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_pearson | -0.04902602359953461 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_pearson_lo | -0.06747795856797632 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_pearson_hi | -0.031864310670545744 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_dists | 0.004611775388523025 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_dists_lo | 0.0008045895683522125 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_dists_hi | 0.008099731144856433 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_false_hot_per_img | 1.7991071428571428 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_false_hot_per_img_lo | 1.524525669642857 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_false_hot_per_img_hi | 2.0859654017857143 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_psnr | -0.18710287890988792 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_psnr_lo | -0.32245817698806467 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | d_psnr_hi | -0.046003626991862334 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | c1_4_vs_TG | False |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | c5_i | False |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | c5_ii | False |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | c5_better_than_R2 | False |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | holm_family | D24 registered |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | p_holm_recall_person | 0.0 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | p_holm_false_hot | 0.0 |
| T3.90 | FMB-ALL · TG7 · fmb7 · E4-TG | seeds | 42 43 44 45 46 47 48 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | label | exploratory (D29) |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_recall_person | -0.0013046314416177427 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_recall_person_lo | -0.003949967083607637 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_recall_person_hi | 0.000717965730528544 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_recall_vehicle | -0.001623376623376624 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_recall_vehicle_lo | -0.005424954792043401 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_recall_vehicle_hi | 0.0 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_pearson | -0.0005167214666821177 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_pearson_lo | -0.0006421888612198076 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_pearson_hi | -0.00040370802399378376 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_dists | -0.00014963495488069396 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_dists_lo | -0.00021854909585446554 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_dists_hi | -7.55196748947601e-05 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_false_hot_per_img | 0.2299107142857143 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_false_hot_per_img_lo | 0.18300781249999995 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_false_hot_per_img_hi | 0.28125 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_psnr | -0.007091611607147884 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_psnr_lo | -0.009804774384216754 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | d_psnr_hi | -0.004897487615486472 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | c1_4_vs_TG | True |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | c5_i | False |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | c5_ii | True |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | c5_better_than_R2 | False |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | holm_family | D29 exploratory |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | p_holm_recall_person | 0.359 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | p_holm_false_hot | 0.0 |
| T3.91 | FMB-ALL · TG7 · fmb7 · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | d_dists | 0.0 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.92 | FMB-ALL · TG7 · fmb7 · E8 (κ*=∞) | c5_better_than_R2 | False |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_recall_person | -0.006177606177606178 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_recall_person_lo | -0.04187671045429665 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_recall_person_hi | 0.03220612130737061 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_recall_vehicle | -0.04395604395604395 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_recall_vehicle_lo | -0.1161938775510204 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_recall_vehicle_hi | 0.030453071518645236 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_pearson | -0.02333188674713772 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_pearson_lo | -0.037297742312598435 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_pearson_hi | -0.00756208721497691 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_dists | 0.03865372277285955 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_dists_lo | 0.03302083030751307 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_dists_hi | 0.04424424943625344 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_false_hot_per_img | 0.9632248939179632 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_false_hot_per_img_lo | 0.5571428571428572 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_false_hot_per_img_hi | 1.3663366336633667 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_psnr | -0.8518273011466205 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_psnr_lo | -1.1467524902040638 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | d_psnr_hi | -0.57704806332559 |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | c1_4_vs_TG | False |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | c5_i | False |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | c5_ii | False |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | c5_better_than_R2 | False |
| T3.93 | FMB-ZS · TG7 · fmb7_ZS · B | seeds | 42 43 44 45 46 47 48 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_recall_person | -0.005405405405405403 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_recall_person_lo | -0.041274961597542244 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_recall_person_hi | 0.03302752849866601 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_recall_vehicle | -0.04395604395604395 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_recall_vehicle_lo | -0.1161938775510204 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_recall_vehicle_hi | 0.030453071518645236 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_pearson | -0.023350242876872533 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_pearson_lo | -0.037325880402514854 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_pearson_hi | -0.007602892855374637 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_dists | 0.02224755223016683 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_dists_lo | 0.0182646411199509 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_dists_hi | 0.026109915688896364 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_false_hot_per_img | 0.9533239038189534 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_false_hot_per_img_lo | 0.545968882602546 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_false_hot_per_img_hi | 1.3536775106082033 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_psnr | -0.3373388169282764 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_psnr_lo | -0.46676832330536805 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | d_psnr_hi | -0.2114181883178537 |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | c1_4_vs_TG | True |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | c5_i | False |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | c5_ii | False |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | c5_better_than_R2 | False |
| T3.94 | FMB-ZS · TG7 · fmb7_ZS · Bp | seeds | 42 43 44 45 46 47 48 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_recall_person | -0.11583011583011582 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_recall_person_lo | -0.17233686770797702 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_recall_person_hi | -0.06493319898492313 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_recall_vehicle | -0.03296703296703297 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_recall_vehicle_lo | -0.11945022696388817 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_recall_vehicle_hi | 0.0554674288655244 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_pearson | -0.047003569902789345 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_pearson_lo | -0.06573260759559102 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_pearson_hi | -0.030708871526440955 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_dists | 0.011776065056571286 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_dists_lo | 0.008495778676465067 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_dists_hi | 0.014975141432070684 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_false_hot_per_img | 1.6704384724186707 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_false_hot_per_img_lo | 1.366301272984441 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_false_hot_per_img_hi | 1.963224893917963 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_psnr | -0.2984485782281089 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_psnr_lo | -0.38167583716187325 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | d_psnr_hi | -0.20945707327686125 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | c1_4_vs_TG | False |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | c5_i | False |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | c5_ii | False |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | c5_better_than_R2 | False |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | holm_family | D24 registered |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | p_holm_recall_person | 0.0 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | p_holm_false_hot | 0.0 |
| T3.95 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.1 | seeds | 42 43 44 45 46 47 48 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_recall_person | -0.050965250965250966 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_recall_person_lo | -0.08282674772036473 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_recall_person_hi | -0.019441292403248937 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_recall_vehicle | -0.024175824175824184 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_recall_vehicle_lo | -0.10307970510502157 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_recall_vehicle_hi | 0.05412028447742728 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_pearson | -0.03228473729234636 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_pearson_lo | -0.0475239994064869 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_pearson_hi | -0.019066353108818653 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_dists | 0.006825720785648624 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_dists_lo | 0.004051797409813468 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_dists_hi | 0.00958915027386988 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_false_hot_per_img | 1.2531824611032534 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_false_hot_per_img_lo | 0.9914427157001414 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_false_hot_per_img_hi | 1.5134370579915135 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_psnr | -0.17598674664584973 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_psnr_lo | -0.24023513452081913 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | d_psnr_hi | -0.10523528897186549 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | c1_4_vs_TG | True |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | c5_i | False |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | c5_ii | False |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | c5_better_than_R2 | False |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | holm_family | D24 registered |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | p_holm_recall_person | 0.014 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | p_holm_false_hot | 0.0 |
| T3.96 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.2 | seeds | 42 43 44 45 46 47 48 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_recall_person | -0.020077220077220074 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_recall_person_lo | -0.040577997421572844 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_recall_person_hi | -8.44341169816382e-19 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_recall_vehicle | -0.015384615384615387 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_recall_vehicle_lo | -0.08301585943991008 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_recall_vehicle_hi | 0.05292658730158722 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_pearson | -0.01914480466029928 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_pearson_lo | -0.030208933840691895 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_pearson_hi | -0.009660712738600526 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_dists | 0.001841732200577769 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_dists_lo | -0.00012507897650425507 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_dists_hi | 0.003753397018883795 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_false_hot_per_img | 0.8415841584158416 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_false_hot_per_img_lo | 0.6278995756718528 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_false_hot_per_img_hi | 1.0608557284299858 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_psnr | -0.08448856566473795 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_psnr_lo | -0.12831041325761805 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | d_psnr_hi | -0.036131229680401104 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | c1_4_vs_TG | True |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | c5_i | False |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | c5_ii | False |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | c5_better_than_R2 | False |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | holm_family | D24 registered |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | p_holm_recall_person | 0.5880000000000001 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | p_holm_false_hot | 0.0 |
| T3.97 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | label | exploratory (D27) |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_recall_person | 0.002316602316602315 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_recall_person_lo | -0.011237011066993326 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_recall_person_hi | 0.015963719159578497 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_recall_vehicle | -0.010989010989010988 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_recall_vehicle_lo | -0.05523963133640554 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_recall_vehicle_hi | 0.02702869125282917 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_pearson | -0.008094669641864213 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_pearson_lo | -0.01387584661562635 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_pearson_hi | -0.0031605257516824615 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_dists | -0.0005626702378640668 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_dists_lo | -0.0015692828423589649 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_dists_hi | 0.0004035672271321655 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_false_hot_per_img | 0.3875530410183875 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_false_hot_per_img_lo | 0.25601131541725597 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_false_hot_per_img_hi | 0.5275813295615275 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_psnr | -0.025731271382658086 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_psnr_lo | -0.04820035517340465 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | d_psnr_hi | -0.0009891410852805188 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | c1_4_vs_TG | True |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | c5_i | False |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | c5_ii | False |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | c5_better_than_R2 | False |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | holm_family | D27 exploratory |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | p_holm_recall_person | 1.0 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | p_holm_false_hot | 0.0 |
| T3.98 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.4 | seeds | 42 43 44 45 46 47 48 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_recall_person | 0.003088803088803089 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_recall_person_lo | -0.011339376176002315 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_recall_person_hi | 0.01815521671228735 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_recall_vehicle | 0.004395604395604398 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_recall_vehicle_lo | -0.02576112412177986 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_recall_vehicle_hi | 0.035165631469979294 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_pearson | 0.0038854286948022693 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_pearson_lo | -0.0005148994509342937 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_pearson_hi | 0.009083882688577759 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_dists | 0.0022335201793454162 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_dists_lo | 0.0013282597444062125 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_dists_hi | 0.003150036438220635 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_false_hot_per_img | -0.14144271570014144 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_false_hot_per_img_lo | -0.2376237623762376 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_false_hot_per_img_hi | -0.048055162659123206 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_psnr | -0.007078302076698039 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_psnr_lo | -0.03322495983399887 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | d_psnr_hi | 0.016204068798537842 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | c1_4_vs_TG | True |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | c5_i | False |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | c5_ii | True |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | c5_better_than_R2 | False |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | holm_family | D24 registered |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | p_holm_recall_person | 1.0 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | p_holm_false_hot | 0.012 |
| T3.99 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.6 | seeds | 42 43 44 45 46 47 48 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_recall_person | 0.011583011583011582 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_recall_person_lo | -0.009412603364699172 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_recall_person_hi | 0.03321038363591552 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_recall_vehicle | -0.008791208791208788 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_recall_vehicle_lo | -0.04842723106191629 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_recall_vehicle_hi | 0.02985074626865671 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_pearson | 0.0029511973024526805 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_pearson_lo | -0.004859828687167105 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_pearson_hi | 0.012167438186889505 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_dists | 0.006005156180163418 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_dists_lo | 0.0042510339337785644 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_dists_hi | 0.007747495245851879 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_false_hot_per_img | -0.09193776520509193 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_false_hot_per_img_lo | -0.26732673267326734 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_false_hot_per_img_hi | 0.08490099009900971 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_psnr | -0.04596928068741143 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_psnr_lo | -0.09843675628810503 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | d_psnr_hi | 0.0019482594857029901 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | c1_4_vs_TG | True |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | c5_i | False |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | c5_ii | False |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | c5_better_than_R2 | False |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | holm_family | D24 registered |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | p_holm_recall_person | 1.0 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | p_holm_false_hot | 0.309 |
| T3.100 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_recall_person | 0.0069498069498069494 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_recall_person_lo | -0.021077948690653606 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_recall_person_hi | 0.03612933075687884 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_recall_vehicle | -0.021978021978021976 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_recall_vehicle_lo | -0.07619458128078817 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_recall_vehicle_hi | 0.026919575926322527 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_pearson | -0.0024413248857697075 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_pearson_lo | -0.01270034264293602 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_pearson_hi | 0.009418139275267055 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_dists | 0.010715856535793983 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_dists_lo | 0.008193760702054798 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_dists_hi | 0.013310009239646087 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_false_hot_per_img | 0.21074964639321073 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_false_hot_per_img_lo | -0.045261669024045256 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_false_hot_per_img_hi | 0.46255304101838735 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_psnr | -0.11531158294224689 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_psnr_lo | -0.1939137586106465 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | d_psnr_hi | -0.04095687987529781 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | c1_4_vs_TG | True |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | c5_i | False |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | c5_ii | False |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | c5_better_than_R2 | False |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | holm_family | D24 registered |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | p_holm_recall_person | 1.0 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | p_holm_false_hot | 0.212 |
| T3.101 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.8 | seeds | 42 43 44 45 46 47 48 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_recall_person | 0.0038610038610038594 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_recall_person_lo | -0.028969381841977657 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_recall_person_hi | 0.04049986579398338 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_recall_vehicle | -0.026373626373626377 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_recall_vehicle_lo | -0.09127146760343481 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_recall_vehicle_hi | 0.03783346672002125 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_pearson | -0.011485277946928435 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_pearson_lo | -0.023658996714584074 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_pearson_hi | 0.002420724479932949 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_dists | 0.016240624882237088 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_dists_lo | 0.01298688520219928 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_dists_hi | 0.019547475396187102 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_false_hot_per_img | 0.5077793493635079 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_false_hot_per_img_lo | 0.17393917963224892 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_false_hot_per_img_hi | 0.8401697312588401 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_psnr | -0.21322131453599302 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_psnr_lo | -0.3181871470685164 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | d_psnr_hi | -0.1133982389454218 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | c1_4_vs_TG | True |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | c5_i | False |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | c5_ii | False |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | c5_better_than_R2 | False |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | holm_family | D24 registered |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | p_holm_recall_person | 1.0 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | p_holm_false_hot | 0.015 |
| T3.102 | FMB-ZS · TG7 · fmb7_ZS · E1_a0.9 | seeds | 42 43 44 45 46 47 48 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_recall_person | -0.002316602316602316 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_recall_person_lo | -0.010318591167036763 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_recall_person_hi | 0.005494505494505495 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_recall_vehicle | -0.0021978021978021987 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_recall_vehicle_lo | -0.015873015873015872 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_recall_vehicle_hi | 0.012317948168772741 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_pearson | -0.0005328780374630543 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_pearson_lo | -0.001146301850258847 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_pearson_hi | 8.231839711668781e-05 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_dists | -0.0003536972864266682 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_dists_lo | -0.0006023429596610716 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_dists_hi | -0.00011045527289058201 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_false_hot_per_img | 0.6633663366336632 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_false_hot_per_img_lo | 0.5148514851485149 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_false_hot_per_img_hi | 0.8218175388967466 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_psnr | -0.0142204626365892 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_psnr_lo | -0.025424696914560188 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | d_psnr_hi | -0.006118243464551725 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | c1_4_vs_TG | True |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | c5_i | False |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | c5_ii | True |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | c5_better_than_R2 | False |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | holm_family | D24 registered |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | p_holm_recall_person | 1.0 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.103 | FMB-ZS · TG7 · fmb7_ZS · E2a-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_recall_person | -0.13745173745173744 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_recall_person_lo | -0.19885323313958425 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_recall_person_hi | -0.08141024008961989 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_recall_vehicle | -0.02857142857142858 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_recall_vehicle_lo | -0.12927671068427374 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_recall_vehicle_hi | 0.06919642857142856 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_pearson | -0.06064483761949554 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_pearson_lo | -0.08190929122202535 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_pearson_hi | -0.04161515113256403 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_dists | 0.011437959925302554 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_dists_lo | 0.008372683559203571 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_dists_hi | 0.014538026173870618 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_false_hot_per_img | 2.5007072135785005 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_false_hot_per_img_lo | 2.1654879773691658 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_false_hot_per_img_hi | 2.826060820367751 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_psnr | -0.438305877022083 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_psnr_lo | -0.5358151282052188 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | d_psnr_hi | -0.3374533957025233 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | c1_4_vs_TG | False |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | c5_i | False |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | c5_ii | False |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | c5_better_than_R2 | False |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | holm_family | D24 registered |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | p_holm_recall_person | 0.0 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | p_holm_false_hot | 0.0 |
| T3.104 | FMB-ZS · TG7 · fmb7_ZS · E2a-TG | seeds | 42 43 44 45 46 47 48 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_recall_person | 0.0038610038610038607 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_recall_person_lo | -0.005133143139347226 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_recall_person_hi | 0.013851565470908843 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_recall_vehicle | 1.708035422500241e-18 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_recall_vehicle_lo | -0.019574740328164985 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_recall_vehicle_hi | 0.018433179723502304 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_pearson | -0.0010021796477563505 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_pearson_lo | -0.002152130833522739 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_pearson_hi | 0.00014541742280855697 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_dists | -0.0007863714853611464 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_dists_lo | -0.0011838432452450046 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_dists_hi | -0.00040831013260055716 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_false_hot_per_img | 1.292786421499293 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_false_hot_per_img_lo | 1.0353606789250356 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_false_hot_per_img_hi | 1.5615275813295613 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_psnr | -0.02357704414330506 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_psnr_lo | -0.03841190984648807 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | d_psnr_hi | -0.009609604544055838 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | c1_4_vs_TG | True |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | c5_i | False |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | c5_ii | True |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | c5_better_than_R2 | False |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | holm_family | D24 registered |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | p_holm_recall_person | 1.0 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.105 | FMB-ZS · TG7 · fmb7_ZS · E2b-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_recall_person | -0.06718146718146718 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_recall_person_lo | -0.11579389650597081 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_recall_person_hi | -0.023141878845609257 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_recall_vehicle | -0.02637362637362638 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_recall_vehicle_lo | -0.125 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_recall_vehicle_hi | 0.07356192476990778 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_pearson | -0.05835596333010687 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_pearson_lo | -0.07914341071306041 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_pearson_hi | -0.0394788268219102 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_dists | 0.010098970332957528 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_dists_lo | 0.007154069044818618 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_dists_hi | 0.01307369053159675 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_false_hot_per_img | 3.2319660537482315 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_false_hot_per_img_lo | 2.862729844413012 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_false_hot_per_img_hi | 3.575707213578501 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_psnr | -0.4346305044661998 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_psnr_lo | -0.5323216362719742 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | d_psnr_hi | -0.3353647047975689 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | c1_4_vs_TG | True |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | c5_i | False |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | c5_ii | False |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | c5_better_than_R2 | False |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | holm_family | D24 registered |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | p_holm_recall_person | 0.014 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | p_holm_false_hot | 0.0 |
| T3.106 | FMB-ZS · TG7 · fmb7_ZS · E2b-TG | seeds | 42 43 44 45 46 47 48 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_recall_person | 0.0007722007722007724 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_recall_person_lo | -0.005465231489821654 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_recall_person_hi | 0.007475191769146474 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_recall_vehicle | 0.002197802197802197 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_recall_vehicle_lo | -0.01020408163265306 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_recall_vehicle_hi | 0.015384615384615382 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_pearson | -0.00035081675704333763 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_pearson_lo | -0.0008519567777124443 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_pearson_hi | 0.00014941668521573022 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_dists | -0.00030212853752703436 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_dists_lo | -0.0005189443681454686 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_dists_hi | -8.862826193148667e-05 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_false_hot_per_img | 0.49222065063649223 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_false_hot_per_img_lo | 0.3804809052333805 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_false_hot_per_img_hi | 0.6067892503536066 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_psnr | -0.010679512368318161 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_psnr_lo | -0.018054227539365857 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | d_psnr_hi | -0.004755910347232182 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | c1_4_vs_TG | True |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | c5_i | False |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | c5_ii | True |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | c5_better_than_R2 | False |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | holm_family | D24 registered |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | p_holm_recall_person | 1.0 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.107 | FMB-ZS · TG7 · fmb7_ZS · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_recall_person | -0.13822393822393822 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_recall_person_lo | -0.1994155140379852 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_recall_person_hi | -0.08188896471539786 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_recall_vehicle | -0.037362637362637376 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_recall_vehicle_lo | -0.1384632034632035 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_recall_vehicle_hi | 0.06429147465437784 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_pearson | -0.06139879050381254 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_pearson_lo | -0.08271950828600312 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_pearson_hi | -0.04246519164490673 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_dists | 0.011584150114638 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_dists_lo | 0.008499286772861873 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_dists_hi | 0.014656620300620964 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_false_hot_per_img | 2.3734087694483734 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_false_hot_per_img_lo | 2.057956152758133 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_false_hot_per_img_hi | 2.6845827439886847 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_psnr | -0.4422804939913214 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_psnr_lo | -0.539613940642616 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | d_psnr_hi | -0.3400471309977012 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | c1_4_vs_TG | False |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | c5_i | False |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | c5_ii | False |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | c5_better_than_R2 | False |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | holm_family | D24 registered |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | p_holm_recall_person | 0.0 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | p_holm_false_hot | 0.0 |
| T3.108 | FMB-ZS · TG7 · fmb7_ZS · E2c-TG | seeds | 42 43 44 45 46 47 48 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_recall_person | -0.022393822393822392 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_recall_person_lo | -0.04789180125003362 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_recall_person_hi | 0.0022208664877868224 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_recall_vehicle | -0.032967032967032975 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_recall_vehicle_lo | -0.10270377304147466 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_recall_vehicle_hi | 0.02414564308930505 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_pearson | -0.02637134473874211 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_pearson_lo | -0.03285473870287192 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_pearson_hi | -0.01981504413299337 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_dists | 0.010400006974046711 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_dists_lo | 0.007724506316119679 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_dists_hi | 0.013075120149293289 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_false_hot_per_img | 1.7581329561527579 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_false_hot_per_img_lo | 1.4922206506364923 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_false_hot_per_img_hi | 2.0240806223479493 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_psnr | -0.1742475234542559 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_psnr_lo | -0.23804799800017817 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | d_psnr_hi | -0.11551746193628225 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | c1_4_vs_TG | True |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | c5_i | False |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | c5_ii | False |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | c5_better_than_R2 | False |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | holm_family | D24 registered |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | p_holm_recall_person | 0.8 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | p_holm_false_hot | 0.0 |
| T3.109 | FMB-ZS · TG7 · fmb7_ZS · E3_p1 | seeds | 42 43 44 45 46 47 48 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_recall_person | -0.022393822393822396 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_recall_person_lo | -0.04712061161702226 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_recall_person_hi | 0.002168619424054181 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_recall_vehicle | -0.03516483516483517 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_recall_vehicle_lo | -0.10409153213524215 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_recall_vehicle_hi | 0.020738374528697093 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_pearson | -0.028877170422893075 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_pearson_lo | -0.03538215638883257 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_pearson_hi | -0.02225498659655424 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_dists | 0.012472256289069667 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_dists_lo | 0.009631275133377418 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_dists_hi | 0.015350061146188856 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_false_hot_per_img | 1.9420084865629423 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_false_hot_per_img_lo | 1.6788189533239033 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_false_hot_per_img_hi | 2.2150282885431403 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_psnr | -0.20802602279457244 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_psnr_lo | -0.2744647007003198 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | d_psnr_hi | -0.1466343008758245 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | c1_4_vs_TG | True |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | c5_i | False |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | c5_ii | False |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | c5_better_than_R2 | False |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | holm_family | D24 registered |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | p_holm_recall_person | 0.7919999999999999 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | p_holm_false_hot | 0.0 |
| T3.110 | FMB-ZS · TG7 · fmb7_ZS · E3_pinf | seeds | 42 43 44 45 46 47 48 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_recall_person | 0.004633204633204634 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_recall_person_lo | -0.0017216951429411022 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_recall_person_hi | 0.012031666467756687 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_recall_vehicle | 0.002197802197802197 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_recall_vehicle_lo | -0.01020408163265306 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_recall_vehicle_hi | 0.015384615384615382 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_pearson | -0.0002047971001453833 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_pearson_lo | -0.0006874557085493148 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_pearson_hi | 0.0002831343486838835 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_dists | -0.00032514327892818455 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_dists_lo | -0.0005328877360620142 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_dists_hi | -0.0001269343329152479 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_false_hot_per_img | 0.36067892503536075 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_false_hot_per_img_lo | 0.26166902404526166 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_false_hot_per_img_hi | 0.4611032531824611 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_psnr | -0.008741695838484592 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_psnr_lo | -0.01538818397843612 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | d_psnr_hi | -0.0033500148485735657 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | c1_4_vs_TG | True |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | c5_i | False |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | c5_ii | True |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | c5_better_than_R2 | False |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | holm_family | D24 registered |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | p_holm_recall_person | 1.0 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | p_holm_false_hot | 0.0 |
| T3.111 | FMB-ZS · TG7 · fmb7_ZS · E4-R2 | seeds | 42 43 44 45 46 47 48 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_recall_person | -0.13050193050193049 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_recall_person_lo | -0.19151337858481504 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_recall_person_hi | -0.07296238785369229 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_recall_vehicle | -0.03296703296703298 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_recall_vehicle_lo | -0.1359447004608295 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_recall_vehicle_hi | 0.07142857142857141 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_pearson | -0.061021906463880046 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_pearson_lo | -0.08231174444866306 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_pearson_hi | -0.042066295712192316 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_dists | 0.011553180719308427 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_dists_lo | 0.008434363189217167 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_dists_hi | 0.014663729431752825 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_false_hot_per_img | 2.1527581329561527 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_false_hot_per_img_lo | 1.8344766619519095 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_false_hot_per_img_hi | 2.462553041018388 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_psnr | -0.436957722868089 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_psnr_lo | -0.5347380578757693 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | d_psnr_hi | -0.3345717786969271 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | c1_4_vs_TG | False |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | c5_i | False |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | c5_ii | False |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | c5_better_than_R2 | False |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | holm_family | D24 registered |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | p_holm_recall_person | 0.0 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | p_holm_false_hot | 0.0 |
| T3.112 | FMB-ZS · TG7 · fmb7_ZS · E4-TG | seeds | 42 43 44 45 46 47 48 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | label | exploratory (D29) |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_recall_person | -0.002316602316602316 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_recall_person_lo | -0.005291005291005289 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_recall_person_hi | 0.0 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_recall_vehicle | -0.0021978021978021987 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_recall_vehicle_lo | -0.007263922518159808 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_recall_vehicle_hi | 0.0 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_pearson | -0.0005733227401113844 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_pearson_lo | -0.0007140508287123596 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_pearson_hi | -0.0004409056517014502 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_dists | -0.000187145578884564 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_dists_lo | -0.0002572819007352819 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_dists_hi | -0.00011568399412291333 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_false_hot_per_img | 0.27015558698727016 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_false_hot_per_img_lo | 0.2121640735502122 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_false_hot_per_img_hi | 0.3309759547383309 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_psnr | -0.005199452414671429 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_psnr_lo | -0.00659515060149696 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | d_psnr_hi | -0.003985567457536299 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | c1_4_vs_TG | True |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | c5_i | False |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | c5_ii | True |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | c5_better_than_R2 | False |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | holm_family | D29 exploratory |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | p_holm_recall_person | 0.073 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | p_holm_false_hot | 0.0 |
| T3.113 | FMB-ZS · TG7 · fmb7_ZS · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | d_dists | 0.0 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.114 | FMB-ZS · TG7 · fmb7_ZS · E8 (κ*=∞) | c5_better_than_R2 | False |
| T3.115 | M3FD-N · m3fdN · B | d_recall_person | -0.28061224489795916 |
| T3.115 | M3FD-N · m3fdN · B | d_recall_person_lo | -0.37755826762523187 |
| T3.115 | M3FD-N · m3fdN · B | d_recall_person_hi | -0.1875 |
| T3.115 | M3FD-N · m3fdN · B | d_recall_vehicle | -0.32 |
| T3.115 | M3FD-N · m3fdN · B | d_recall_vehicle_lo | -0.40299109292248436 |
| T3.115 | M3FD-N · m3fdN · B | d_recall_vehicle_hi | -0.22142564402810305 |
| T3.115 | M3FD-N · m3fdN · B | d_pearson | -0.10190069674741356 |
| T3.115 | M3FD-N · m3fdN · B | d_pearson_lo | -0.12211002567471158 |
| T3.115 | M3FD-N · m3fdN · B | d_pearson_hi | -0.0845195996943486 |
| T3.115 | M3FD-N · m3fdN · B | d_dists | 0.03421929294680372 |
| T3.115 | M3FD-N · m3fdN · B | d_dists_lo | 0.028287002902179642 |
| T3.115 | M3FD-N · m3fdN · B | d_dists_hi | 0.04059283805841749 |
| T3.115 | M3FD-N · m3fdN · B | d_false_hot_per_img | 3.08 |
| T3.115 | M3FD-N · m3fdN · B | d_false_hot_per_img_lo | 2.2827142295597485 |
| T3.115 | M3FD-N · m3fdN · B | d_false_hot_per_img_hi | 3.915256196818349 |
| T3.115 | M3FD-N · m3fdN · B | d_psnr | -5.473938655560023 |
| T3.115 | M3FD-N · m3fdN · B | d_psnr_lo | -5.958850676481251 |
| T3.115 | M3FD-N · m3fdN · B | d_psnr_hi | -4.993285532948737 |
| T3.115 | M3FD-N · m3fdN · B | c1_4_vs_TG | False |
| T3.115 | M3FD-N · m3fdN · B | c5_i | False |
| T3.115 | M3FD-N · m3fdN · B | c5_ii | False |
| T3.115 | M3FD-N · m3fdN · B | c5_better_than_R2 | False |
| T3.115 | M3FD-N · m3fdN · B | seeds | 42 43 |
| T3.116 | M3FD-N · m3fdN · Bp | d_recall_person | -0.2780612244897959 |
| T3.116 | M3FD-N · m3fdN · Bp | d_recall_person_lo | -0.3755139358624343 |
| T3.116 | M3FD-N · m3fdN · Bp | d_recall_person_hi | -0.18571060382916055 |
| T3.116 | M3FD-N · m3fdN · Bp | d_recall_vehicle | -0.31333333333333335 |
| T3.116 | M3FD-N · m3fdN · Bp | d_recall_vehicle_lo | -0.3941412490922295 |
| T3.116 | M3FD-N · m3fdN · Bp | d_recall_vehicle_hi | -0.2212846409055427 |
| T3.116 | M3FD-N · m3fdN · Bp | d_pearson | -0.10036377742036039 |
| T3.116 | M3FD-N · m3fdN · Bp | d_pearson_lo | -0.12008013584632825 |
| T3.116 | M3FD-N · m3fdN · Bp | d_pearson_hi | -0.08340517277990764 |
| T3.116 | M3FD-N · m3fdN · Bp | d_dists | 0.031817251517448894 |
| T3.116 | M3FD-N · m3fdN · Bp | d_dists_lo | 0.026432708516746426 |
| T3.116 | M3FD-N · m3fdN · Bp | d_dists_hi | 0.03741553291002532 |
| T3.116 | M3FD-N · m3fdN · Bp | d_false_hot_per_img | 3.11 |
| T3.116 | M3FD-N · m3fdN · Bp | d_false_hot_per_img_lo | 2.2998863636363636 |
| T3.116 | M3FD-N · m3fdN · Bp | d_false_hot_per_img_hi | 3.9796853741496596 |
| T3.116 | M3FD-N · m3fdN · Bp | d_psnr | -4.321821768436415 |
| T3.116 | M3FD-N · m3fdN · Bp | d_psnr_lo | -4.530999428341885 |
| T3.116 | M3FD-N · m3fdN · Bp | d_psnr_hi | -4.106531753826897 |
| T3.116 | M3FD-N · m3fdN · Bp | c1_4_vs_TG | False |
| T3.116 | M3FD-N · m3fdN · Bp | c5_i | False |
| T3.116 | M3FD-N · m3fdN · Bp | c5_ii | False |
| T3.116 | M3FD-N · m3fdN · Bp | c5_better_than_R2 | False |
| T3.116 | M3FD-N · m3fdN · Bp | seeds | 42 43 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_recall_person | 0.05612244897959184 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_recall_person_lo | 0.021852015950376606 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_recall_person_hi | 0.08871156165209526 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_recall_vehicle | 0.19333333333333333 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_recall_vehicle_lo | 0.10239569388665774 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_recall_vehicle_hi | 0.3 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_pearson | 0.0260926854200077 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_pearson_lo | 0.020151557153395373 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_pearson_hi | 0.03286182052640765 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_dists | -0.026990214983622234 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_dists_lo | -0.0315522952979365 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_dists_hi | -0.022271054083474816 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_false_hot_per_img | -0.04 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_false_hot_per_img_lo | -0.21878125 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_false_hot_per_img_hi | 0.125 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_psnr | 2.6208713313195373 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_psnr_lo | 2.091683643345748 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | d_psnr_hi | 3.1790013890639943 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | c1_4_vs_TG | False |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | c5_i | True |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | c5_ii | True |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | c5_better_than_R2 | True |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | holm_family | D24 registered |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | p_holm_recall_person | 0.013000000000000001 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | p_holm_false_hot | 0.668 |
| T3.117 | M3FD-N · m3fdN · E1_a0.1 | seeds | 42 43 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_recall_person | 0.05102040816326531 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_recall_person_lo | 0.017963688008598187 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_recall_person_hi | 0.0821958098307816 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_recall_vehicle | 0.14 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_recall_vehicle_lo | 0.07894736842105263 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_recall_vehicle_hi | 0.20562192889488382 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_pearson | 0.024581402907936614 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_pearson_lo | 0.019398780122466066 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_pearson_hi | 0.030586558606769215 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_dists | -0.0208748177981671 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_dists_lo | -0.0244417153206032 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_dists_hi | -0.017142809548866156 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_false_hot_per_img | -0.1 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_false_hot_per_img_lo | -0.23080357142857144 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_false_hot_per_img_hi | 0.022248062015503736 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_psnr | 2.3575096001675457 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_psnr_lo | 1.9576067352853226 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | d_psnr_hi | 2.7825512667331482 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | c1_4_vs_TG | False |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | c5_i | True |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | c5_ii | True |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | c5_better_than_R2 | True |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | holm_family | D24 registered |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | p_holm_recall_person | 0.022 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | p_holm_false_hot | 0.309 |
| T3.118 | M3FD-N · m3fdN · E1_a0.2 | seeds | 42 43 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_recall_person | 0.04591836734693878 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_recall_person_lo | 0.01904091213950369 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_recall_person_hi | 0.07366443452380951 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_recall_vehicle | 0.12 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_recall_vehicle_lo | 0.07257533955857386 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_recall_vehicle_hi | 0.17425144300144296 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_pearson | 0.019788060102183966 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_pearson_lo | 0.01581850742128589 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_pearson_hi | 0.024371854736948164 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_dists | -0.013893823932718348 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_dists_lo | -0.01642824813792872 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_dists_hi | -0.011272862008422365 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_false_hot_per_img | -0.11 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_false_hot_per_img_lo | -0.24489795918367346 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_false_hot_per_img_hi | 0.011370243128964024 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_psnr | 1.7377033385508684 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_psnr_lo | 1.4951507192964029 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | d_psnr_hi | 1.9922214195156804 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | c1_4_vs_TG | False |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | c5_i | True |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | c5_ii | True |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | c5_better_than_R2 | True |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | holm_family | D24 registered |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | p_holm_recall_person | 0.013000000000000001 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | p_holm_false_hot | 0.309 |
| T3.119 | M3FD-N · m3fdN · E1_a0.3 | seeds | 42 43 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | label | exploratory (D27) |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_recall_person | 0.02295918367346939 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_recall_person_lo | 0.004522384174908902 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_recall_person_hi | 0.04142052698682533 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_recall_vehicle | 0.06 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_recall_vehicle_lo | 0.02702702702702703 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_recall_vehicle_hi | 0.10716036414565816 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_pearson | 0.011591358067188078 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_pearson_lo | 0.009341121717200456 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_pearson_hi | 0.014211856870553903 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_dists | -0.0067570566395182665 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_dists_lo | -0.008127517501654032 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_dists_hi | -0.0053253809323039235 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_false_hot_per_img | -0.1 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_false_hot_per_img_lo | -0.1795 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_false_hot_per_img_hi | -0.026773966165413596 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_psnr | 0.9146092809128501 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_psnr_lo | 0.8086209538378919 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | d_psnr_hi | 1.023098200242869 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | c1_4_vs_TG | False |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | c5_i | True |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | c5_ii | True |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | c5_better_than_R2 | True |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | holm_family | D27 exploratory |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | p_holm_recall_person | 0.036 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | p_holm_false_hot | 0.022 |
| T3.120 | M3FD-N · m3fdN · E1_a0.4 | seeds | 42 43 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_recall_person | -0.04846938775510204 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_recall_person_lo | -0.0689675697865353 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_recall_person_hi | -0.02984705186936606 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_recall_vehicle | -0.04 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_recall_vehicle_lo | -0.07692307692307693 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_recall_vehicle_hi | -0.006574730094466959 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_pearson | -0.01485952736777637 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_pearson_lo | -0.018086612515381042 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_pearson_hi | -0.012120438997066541 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_dists | 0.005779887055173332 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_dists_lo | 0.004225366561018999 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_dists_hi | 0.007406785526230366 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_false_hot_per_img | 0.26 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_false_hot_per_img_lo | 0.14285714285714285 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_false_hot_per_img_hi | 0.3942307692307692 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_psnr | -0.9354683010676136 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_psnr_lo | -1.012284691930691 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | d_psnr_hi | -0.8576105046004472 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | c1_4_vs_TG | False |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | c5_i | False |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | c5_ii | False |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | c5_better_than_R2 | False |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | holm_family | D24 registered |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | p_holm_recall_person | 0.0 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | p_holm_false_hot | 0.0 |
| T3.121 | M3FD-N · m3fdN · E1_a0.6 | seeds | 42 43 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_recall_person | -0.10204081632653061 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_recall_person_lo | -0.13637435677530016 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_recall_person_hi | -0.06629686688388346 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_recall_vehicle | -0.14 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_recall_vehicle_lo | -0.1893939393939394 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_recall_vehicle_hi | -0.08016808924827803 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_pearson | -0.03273187282462376 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_pearson_lo | -0.03965026379749605 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_pearson_hi | -0.026837543642241706 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_dists | 0.012026328363536317 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_dists_lo | 0.009215629332196442 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_dists_hi | 0.014873823169618845 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_false_hot_per_img | 0.9 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_false_hot_per_img_lo | 0.5818181818181818 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_false_hot_per_img_hi | 1.2604279891304349 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_psnr | -1.8520300538290941 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_psnr_lo | -1.9825384991616095 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | d_psnr_hi | -1.7207456311871894 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | c1_4_vs_TG | False |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | c5_i | False |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | c5_ii | False |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | c5_better_than_R2 | False |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | holm_family | D24 registered |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | p_holm_recall_person | 0.0 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | p_holm_false_hot | 0.0 |
| T3.122 | M3FD-N · m3fdN · E1_a0.7 | seeds | 42 43 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_recall_person | -0.17091836734693877 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_recall_person_lo | -0.2258236834849738 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_recall_person_hi | -0.11516543203738691 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_recall_vehicle | -0.21333333333333335 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_recall_vehicle_lo | -0.26153846153846155 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_recall_vehicle_hi | -0.15555555555555556 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_pearson | -0.05325499939088571 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_pearson_lo | -0.06428822176057146 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_pearson_hi | -0.04386126312775057 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_dists | 0.01871469212167057 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_dists_lo | 0.014923547202120984 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_dists_hi | 0.02256019996061664 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_false_hot_per_img | 1.63 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_false_hot_per_img_lo | 1.1193199893955463 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_false_hot_per_img_hi | 2.209332386363635 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_psnr | -2.7280572044714777 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_psnr_lo | -2.8964677051930416 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | d_psnr_hi | -2.5577910459025706 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | c1_4_vs_TG | False |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | c5_i | False |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | c5_ii | False |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | c5_better_than_R2 | False |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | holm_family | D24 registered |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | p_holm_recall_person | 0.0 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | p_holm_false_hot | 0.0 |
| T3.123 | M3FD-N · m3fdN · E1_a0.8 | seeds | 42 43 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_recall_person | -0.23214285714285715 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_recall_person_lo | -0.31990798180314306 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_recall_person_hi | -0.1507921918767507 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_recall_vehicle | -0.26666666666666666 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_recall_vehicle_lo | -0.3312552668539326 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_recall_vehicle_hi | -0.1937449596774194 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_pearson | -0.07599660705354847 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_pearson_lo | -0.09131405681285555 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_pearson_hi | -0.06286804492853552 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_dists | 0.025697701139214598 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_dists_lo | 0.02104712768545221 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_dists_hi | 0.030491918249519218 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_false_hot_per_img | 2.38 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_false_hot_per_img_lo | 1.663029891304348 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_false_hot_per_img_hi | 3.163049023957409 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_psnr | -3.5536404759930074 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_psnr_lo | -3.7477267802464134 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | d_psnr_hi | -3.3566111688213867 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | c1_4_vs_TG | False |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | c5_i | False |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | c5_ii | False |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | c5_better_than_R2 | False |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | holm_family | D24 registered |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | p_holm_recall_person | 0.0 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | p_holm_false_hot | 0.0 |
| T3.124 | M3FD-N · m3fdN · E1_a0.9 | seeds | 42 43 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_recall_person | -0.02040816326530612 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_recall_person_lo | -0.04086576257861635 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_recall_person_hi | -0.004853782655597771 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_recall_vehicle | -0.006666666666666667 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_recall_vehicle_lo | -0.029854477611940298 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_recall_vehicle_hi | 0.017857142857142856 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_pearson | -0.006967125082670512 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_pearson_lo | -0.009186155271403004 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_pearson_hi | -0.005019484409600322 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_dists | 0.0009785857465532091 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_dists_lo | 0.00015377492838820748 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_dists_hi | 0.001770335704088211 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_false_hot_per_img | 0.78 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_false_hot_per_img_lo | 0.5471698113207547 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_false_hot_per_img_hi | 1.0104222074468086 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_psnr | -0.45833338841761156 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_psnr_lo | -0.5721792492911736 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | d_psnr_hi | -0.35656070357833763 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | c1_4_vs_TG | False |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | c5_i | False |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | c5_ii | False |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | c5_better_than_R2 | False |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | holm_family | D24 registered |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | p_holm_recall_person | 0.063 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.125 | M3FD-N · m3fdN · E2a-R2 | seeds | 42 43 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_recall_person | 0.03826530612244898 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_recall_person_lo | 0.0 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_recall_person_hi | 0.07291666666666667 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_recall_vehicle | 0.16666666666666666 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_recall_vehicle_lo | 0.08181354359925788 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_recall_vehicle_hi | 0.2527115474520803 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_pearson | 0.019270093833701988 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_pearson_lo | 0.013639979916221248 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_pearson_hi | 0.025847394407941027 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_dists | -0.027976378246589943 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_dists_lo | -0.031933642462256835 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_dists_hi | -0.023874825254862172 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_false_hot_per_img | 0.69 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_false_hot_per_img_lo | 0.4528301886792453 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_false_hot_per_img_hi | 0.9322033898305084 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_psnr | 1.7198256420517415 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_psnr_lo | 1.1832143210538262 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | d_psnr_hi | 2.2883333149659606 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | c1_4_vs_TG | False |
| T3.126 | M3FD-N · m3fdN · E2a-TG | c5_i | False |
| T3.126 | M3FD-N · m3fdN · E2a-TG | c5_ii | True |
| T3.126 | M3FD-N · m3fdN · E2a-TG | c5_better_than_R2 | False |
| T3.126 | M3FD-N · m3fdN · E2a-TG | holm_family | D24 registered |
| T3.126 | M3FD-N · m3fdN · E2a-TG | p_holm_recall_person | 0.228 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | p_holm_false_hot | 0.0 |
| T3.126 | M3FD-N · m3fdN · E2a-TG | seeds | 42 43 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_recall_person | -0.05612244897959184 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_recall_person_lo | -0.08209916910293892 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_recall_person_hi | -0.029813675174856953 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_recall_vehicle | -0.013333333333333334 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_recall_vehicle_lo | -0.040983606557377046 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_recall_vehicle_hi | 0.012048192771084338 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_pearson | -0.01117715760901783 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_pearson_lo | -0.01476778473291452 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_pearson_hi | -0.007776067181120452 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_dists | 0.0014101285257457216 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_dists_lo | 0.00048568772073378917 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_dists_hi | 0.0023467419264280075 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_false_hot_per_img | 2.53 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_false_hot_per_img_lo | 1.7934329710144927 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_false_hot_per_img_hi | 3.274591503267973 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_psnr | -0.6701907974683601 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_psnr_lo | -0.8477729355272421 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | d_psnr_hi | -0.5004753240435744 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | c1_4_vs_TG | False |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | c5_i | False |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | c5_ii | False |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | c5_better_than_R2 | False |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | holm_family | D24 registered |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | p_holm_recall_person | 0.0 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.127 | M3FD-N · m3fdN · E2b-R2 | seeds | 42 43 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_recall_person | 0.015306122448979591 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_recall_person_lo | -0.019554441888487237 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_recall_person_hi | 0.046875 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_recall_vehicle | 0.13333333333333333 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_recall_vehicle_lo | 0.04310344827586207 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_recall_vehicle_hi | 0.225 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_pearson | 0.014347329596997895 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_pearson_lo | 0.007879980477177612 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_pearson_hi | 0.021774765245199473 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_dists | -0.0265354068926823 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_dists_lo | -0.030779660915255358 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_dists_hi | -0.02218623498144729 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_false_hot_per_img | 2.45 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_false_hot_per_img_lo | 1.662976825266612 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_false_hot_per_img_hi | 3.3140591966173356 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_psnr | 1.3468522649466954 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_psnr_lo | 0.7264147625605717 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | d_psnr_hi | 1.979234083629328 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | c1_4_vs_TG | False |
| T3.128 | M3FD-N · m3fdN · E2b-TG | c5_i | False |
| T3.128 | M3FD-N · m3fdN · E2b-TG | c5_ii | True |
| T3.128 | M3FD-N · m3fdN · E2b-TG | c5_better_than_R2 | False |
| T3.128 | M3FD-N · m3fdN · E2b-TG | holm_family | D24 registered |
| T3.128 | M3FD-N · m3fdN · E2b-TG | p_holm_recall_person | 0.422 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | p_holm_false_hot | 0.0 |
| T3.128 | M3FD-N · m3fdN · E2b-TG | seeds | 42 43 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_recall_person | -0.01020408163265306 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_recall_person_lo | -0.024305555555555556 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_recall_person_hi | 0.0 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_recall_vehicle | -0.006666666666666667 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_recall_vehicle_lo | -0.029854477611940298 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_recall_vehicle_hi | 0.017857142857142856 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_pearson | -0.006106533434163095 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_pearson_lo | -0.008156472425504385 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_pearson_hi | -0.004330327908457786 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_dists | 0.0008370927822442702 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_dists_lo | 2.8830554359887232e-05 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_dists_hi | 0.0016363034029902067 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_false_hot_per_img | 0.69 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_false_hot_per_img_lo | 0.45454545454545453 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_false_hot_per_img_hi | 0.935305555555555 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_psnr | -0.38532450282348035 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_psnr_lo | -0.4799070224183891 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | d_psnr_hi | -0.3001452650928363 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | c1_4_vs_TG | False |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | c5_i | False |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | c5_ii | True |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | c5_better_than_R2 | False |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | holm_family | D24 registered |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | p_holm_recall_person | 0.246 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.129 | M3FD-N · m3fdN · E2c-R2 | seeds | 42 43 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_recall_person | 0.04081632653061224 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_recall_person_lo | 0.003493550368550369 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_recall_person_hi | 0.0745208908839779 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_recall_vehicle | 0.16666666666666666 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_recall_vehicle_lo | 0.08181354359925788 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_recall_vehicle_hi | 0.2527115474520803 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_pearson | 0.0200380049874116 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_pearson_lo | 0.014451474340769679 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_pearson_hi | 0.026533521815169814 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_dists | -0.028300623466939102 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_dists_lo | -0.03232675674024922 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_dists_hi | -0.024182316710132254 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_false_hot_per_img | 0.56 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_false_hot_per_img_lo | 0.30612244897959184 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_false_hot_per_img_hi | 0.8018867924528302 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_psnr | 1.827341365953552 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_psnr_lo | 1.2960304666772906 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | d_psnr_hi | 2.378320686917106 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | c1_4_vs_TG | False |
| T3.130 | M3FD-N · m3fdN · E2c-TG | c5_i | True |
| T3.130 | M3FD-N · m3fdN · E2c-TG | c5_ii | True |
| T3.130 | M3FD-N · m3fdN · E2c-TG | c5_better_than_R2 | True |
| T3.130 | M3FD-N · m3fdN · E2c-TG | holm_family | D24 registered |
| T3.130 | M3FD-N · m3fdN · E2c-TG | p_holm_recall_person | 0.2 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | p_holm_false_hot | 0.0 |
| T3.130 | M3FD-N · m3fdN · E2c-TG | seeds | 42 43 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_recall_person | 0.03316326530612245 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_recall_person_lo | 0.007772020725388601 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_recall_person_hi | 0.058481507823613076 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_recall_vehicle | 0.05333333333333334 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_recall_vehicle_lo | -0.03616688978134761 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_recall_vehicle_hi | 0.15 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_pearson | 0.0038243075591701432 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_pearson_lo | 0.0015686419901456692 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_pearson_hi | 0.0059508321018627245 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_dists | 0.005867904351081377 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_dists_lo | 0.003129491422857557 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_dists_hi | 0.008808229319985516 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_false_hot_per_img | 0.9 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_false_hot_per_img_lo | 0.6145833333333334 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_false_hot_per_img_hi | 1.1900969387755096 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_psnr | 0.20116268415037916 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_psnr_lo | -0.010711191231520707 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | d_psnr_hi | 0.41843868677129736 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | c1_4_vs_TG | False |
| T3.131 | M3FD-N · m3fdN · E3_p1 | c5_i | True |
| T3.131 | M3FD-N · m3fdN · E3_p1 | c5_ii | False |
| T3.131 | M3FD-N · m3fdN · E3_p1 | c5_better_than_R2 | False |
| T3.131 | M3FD-N · m3fdN · E3_p1 | holm_family | D24 registered |
| T3.131 | M3FD-N · m3fdN · E3_p1 | p_holm_recall_person | 0.088 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | p_holm_false_hot | 0.0 |
| T3.131 | M3FD-N · m3fdN · E3_p1 | seeds | 42 43 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_recall_person | 0.03316326530612245 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_recall_person_lo | 0.007772020725388601 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_recall_person_hi | 0.058481507823613076 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_recall_vehicle | 0.05333333333333334 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_recall_vehicle_lo | -0.03616688978134761 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_recall_vehicle_hi | 0.15 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_pearson | 0.0017012658010121158 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_pearson_lo | -0.0004879556682275159 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_pearson_hi | 0.0037229683191261657 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_dists | 0.008735323393786396 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_dists_lo | 0.005479238215026406 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_dists_hi | 0.012157965332646913 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_false_hot_per_img | 0.94 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_false_hot_per_img_lo | 0.6353645833333333 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_false_hot_per_img_hi | 1.264720888355342 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_psnr | -0.023345855501018704 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_psnr_lo | -0.22491578074850282 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | d_psnr_hi | 0.17396174622915464 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | c1_4_vs_TG | False |
| T3.132 | M3FD-N · m3fdN · E3_pinf | c5_i | True |
| T3.132 | M3FD-N · m3fdN · E3_pinf | c5_ii | False |
| T3.132 | M3FD-N · m3fdN · E3_pinf | c5_better_than_R2 | False |
| T3.132 | M3FD-N · m3fdN · E3_pinf | holm_family | D24 registered |
| T3.132 | M3FD-N · m3fdN · E3_pinf | p_holm_recall_person | 0.088 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | p_holm_false_hot | 0.0 |
| T3.132 | M3FD-N · m3fdN · E3_pinf | seeds | 42 43 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_recall_person | -0.007653061224489796 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_recall_person_lo | -0.016216216216216217 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_recall_person_hi | 0.0 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_recall_vehicle | 0.0 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_recall_vehicle_lo | -0.016666666666666666 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_recall_vehicle_hi | 0.021739130434782608 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_pearson | -0.00580143496472566 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_pearson_lo | -0.007718763217345185 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_pearson_hi | -0.0041126424765483074 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_dists | 0.0006401016388410403 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_dists_lo | -0.0001369676395925626 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_dists_hi | 0.0014343726347352183 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_false_hot_per_img | 0.62 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_false_hot_per_img_lo | 0.39622641509433965 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_false_hot_per_img_hi | 0.8611111111111112 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_psnr | -0.36637416423212377 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_psnr_lo | -0.4555007137537797 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | d_psnr_hi | -0.2856150275823621 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | c1_4_vs_TG | False |
| T3.133 | M3FD-N · m3fdN · E4-R2 | c5_i | False |
| T3.133 | M3FD-N · m3fdN · E4-R2 | c5_ii | True |
| T3.133 | M3FD-N · m3fdN · E4-R2 | c5_better_than_R2 | False |
| T3.133 | M3FD-N · m3fdN · E4-R2 | holm_family | D24 registered |
| T3.133 | M3FD-N · m3fdN · E4-R2 | p_holm_recall_person | 0.246 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | p_holm_false_hot | 0.0 |
| T3.133 | M3FD-N · m3fdN · E4-R2 | seeds | 42 43 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_recall_person | 0.04846938775510204 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_recall_person_lo | 0.017154077540106952 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_recall_person_hi | 0.07857220835932625 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_recall_vehicle | 0.17333333333333334 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_recall_vehicle_lo | 0.08694927536231883 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_recall_vehicle_hi | 0.25658339260312946 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_pearson | 0.02110334901809503 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_pearson_lo | 0.01550288607851497 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_pearson_hi | 0.027395076144209864 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_dists | -0.02923628246342694 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_dists_lo | -0.033284585548008415 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_dists_hi | -0.02507184958728448 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_false_hot_per_img | 0.4 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_false_hot_per_img_lo | 0.1777314814814815 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_false_hot_per_img_hi | 0.6146033653846154 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_psnr | 1.9329586666346803 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_psnr_lo | 1.4111629538650967 |
| T3.134 | M3FD-N · m3fdN · E4-TG | d_psnr_hi | 2.4705560961004154 |
| T3.134 | M3FD-N · m3fdN · E4-TG | c1_4_vs_TG | False |
| T3.134 | M3FD-N · m3fdN · E4-TG | c5_i | True |
| T3.134 | M3FD-N · m3fdN · E4-TG | c5_ii | True |
| T3.134 | M3FD-N · m3fdN · E4-TG | c5_better_than_R2 | True |
| T3.134 | M3FD-N · m3fdN · E4-TG | holm_family | D24 registered |
| T3.134 | M3FD-N · m3fdN · E4-TG | p_holm_recall_person | 0.03 |
| T3.134 | M3FD-N · m3fdN · E4-TG | p_holm_false_hot | 0.0 |
| T3.134 | M3FD-N · m3fdN · E4-TG | seeds | 42 43 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | label | exploratory (D29) |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_recall_person | 0.0 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_recall_person_lo | 0.0 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_recall_person_hi | 0.0 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_recall_vehicle | -0.006666666666666667 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_recall_vehicle_lo | -0.019736842105263157 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_recall_vehicle_hi | 0.0 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_pearson | -0.00013071680475072614 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_pearson_lo | -0.00022217332090487517 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_pearson_hi | -4.580308627815227e-05 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_dists | -6.516406565536688e-06 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_dists_lo | -5.159004516331459e-05 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_dists_hi | 3.890856064001288e-05 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_false_hot_per_img | 0.04 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_false_hot_per_img_lo | 0.0 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_false_hot_per_img_hi | 0.11627906976744186 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_psnr | -0.0114958940859459 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_psnr_lo | -0.020387564034651997 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | d_psnr_hi | -0.004241316466223016 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | c1_4_vs_TG | False |
| T3.135 | M3FD-N · m3fdN · E8_k3 | c5_i | False |
| T3.135 | M3FD-N · m3fdN · E8_k3 | c5_ii | True |
| T3.135 | M3FD-N · m3fdN · E8_k3 | c5_better_than_R2 | False |
| T3.135 | M3FD-N · m3fdN · E8_k3 | holm_family | D29 exploratory |
| T3.135 | M3FD-N · m3fdN · E8_k3 | p_holm_recall_person | 1.0 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | p_holm_false_hot | 0.234 |
| T3.135 | M3FD-N · m3fdN · E8_k3 | seeds | 42 43 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | d_dists | 0.0 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.136 | M3FD-N · m3fdN · E8 (κ*=∞) | c5_better_than_R2 | False |
| T3.137 | KAIST-N · kaistN · B | d_recall_person | 0.027227722772277228 |
| T3.137 | KAIST-N · kaistN · B | d_recall_person_lo | -0.01356747412183947 |
| T3.137 | KAIST-N · kaistN · B | d_recall_person_hi | 0.06666666666666667 |
| T3.137 | KAIST-N · kaistN · B | d_pearson | 0.12815683815303397 |
| T3.137 | KAIST-N · kaistN · B | d_pearson_lo | 0.1078932312901501 |
| T3.137 | KAIST-N · kaistN · B | d_pearson_hi | 0.14905871666911694 |
| T3.137 | KAIST-N · kaistN · B | d_dists | -0.06954892209420602 |
| T3.137 | KAIST-N · kaistN · B | d_dists_lo | -0.07425044876469063 |
| T3.137 | KAIST-N · kaistN · B | d_dists_hi | -0.06507708696793749 |
| T3.137 | KAIST-N · kaistN · B | d_false_hot_per_img | 1.875 |
| T3.137 | KAIST-N · kaistN · B | d_false_hot_per_img_lo | 1.6159332632071062 |
| T3.137 | KAIST-N · kaistN · B | d_false_hot_per_img_hi | 2.128149802752078 |
| T3.137 | KAIST-N · kaistN · B | d_psnr | 11.943212841899307 |
| T3.137 | KAIST-N · kaistN · B | d_psnr_lo | 11.384200347824386 |
| T3.137 | KAIST-N · kaistN · B | d_psnr_hi | 12.480505091849981 |
| T3.137 | KAIST-N · kaistN · B | c1_4_vs_TG | False |
| T3.137 | KAIST-N · kaistN · B | c5_i | False |
| T3.137 | KAIST-N · kaistN · B | c5_ii | True |
| T3.137 | KAIST-N · kaistN · B | c5_better_than_R2 | False |
| T3.137 | KAIST-N · kaistN · B | seeds | 42 43 44 45 |
| T3.138 | KAIST-N · kaistN · Bp | d_recall_person | 0.0297029702970297 |
| T3.138 | KAIST-N · kaistN · Bp | d_recall_person_lo | -0.0118373745819398 |
| T3.138 | KAIST-N · kaistN · Bp | d_recall_person_hi | 0.06901134672619047 |
| T3.138 | KAIST-N · kaistN · Bp | d_pearson | 0.128455056400023 |
| T3.138 | KAIST-N · kaistN · Bp | d_pearson_lo | 0.10817637559112642 |
| T3.138 | KAIST-N · kaistN · Bp | d_pearson_hi | 0.14932131089973605 |
| T3.138 | KAIST-N · kaistN · Bp | d_dists | 0.003952100872993469 |
| T3.138 | KAIST-N · kaistN · Bp | d_dists_lo | -0.001142666974112767 |
| T3.138 | KAIST-N · kaistN · Bp | d_dists_hi | 0.008573304639213752 |
| T3.138 | KAIST-N · kaistN · Bp | d_false_hot_per_img | 1.8713592233009708 |
| T3.138 | KAIST-N · kaistN · Bp | d_false_hot_per_img_lo | 1.6087782118055556 |
| T3.138 | KAIST-N · kaistN · Bp | d_false_hot_per_img_hi | 2.122579656862745 |
| T3.138 | KAIST-N · kaistN · Bp | d_psnr | 0.014779512015737965 |
| T3.138 | KAIST-N · kaistN · Bp | d_psnr_lo | -0.022807155295585125 |
| T3.138 | KAIST-N · kaistN · Bp | d_psnr_hi | 0.053475711170568666 |
| T3.138 | KAIST-N · kaistN · Bp | c1_4_vs_TG | False |
| T3.138 | KAIST-N · kaistN · Bp | c5_i | False |
| T3.138 | KAIST-N · kaistN · Bp | c5_ii | True |
| T3.138 | KAIST-N · kaistN · Bp | c5_better_than_R2 | False |
| T3.138 | KAIST-N · kaistN · Bp | seeds | 42 43 44 45 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_recall_person | -0.10767326732673267 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_recall_person_lo | -0.14977028489337488 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_recall_person_hi | -0.06499792817679559 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_pearson | -0.29511698287854143 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_pearson_lo | -0.3192169033814288 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_pearson_hi | -0.2708742715197901 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_dists | 0.03599559962749481 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_dists_lo | 0.03316188293440103 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_dists_hi | 0.03871454691012063 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_false_hot_per_img | -0.6504854368932039 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_false_hot_per_img_lo | -0.8357558945908461 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_false_hot_per_img_hi | -0.47125 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_psnr | -0.48662493141197866 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_psnr_lo | -0.532676479351836 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | d_psnr_hi | -0.439602859086442 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | c1_4_vs_TG | False |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | c5_i | True |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | c5_ii | False |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | c5_better_than_R2 | False |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | holm_family | D24 registered |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | p_holm_recall_person | 0.0 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | p_holm_false_hot | 0.0 |
| T3.139 | KAIST-N · kaistN · E1_a0.1 | seeds | 42 43 44 45 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_recall_person | -0.06683168316831684 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_recall_person_lo | -0.10288217138707335 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_recall_person_hi | -0.0318169261677549 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_pearson | -0.22196831082602111 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_pearson_lo | -0.24163454444354254 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_pearson_hi | -0.20248157395935015 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_dists | 0.026347386154035726 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_dists_lo | 0.024108283321553806 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_dists_hi | 0.02853070916982331 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_false_hot_per_img | -0.6820388349514563 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_false_hot_per_img_lo | -0.8469362745098039 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_false_hot_per_img_hi | -0.5193763516311602 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_psnr | -0.33220978316441646 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_psnr_lo | -0.3655423839638965 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | d_psnr_hi | -0.29845480761636056 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | c1_4_vs_TG | True |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | c5_i | True |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | c5_ii | False |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | c5_better_than_R2 | False |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | holm_family | D24 registered |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | p_holm_recall_person | 0.0 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | p_holm_false_hot | 0.0 |
| T3.140 | KAIST-N · kaistN · E1_a0.2 | seeds | 42 43 44 45 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_recall_person | -0.04084158415841584 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_recall_person_lo | -0.06904581952741431 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_recall_person_hi | -0.014101731601731607 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_pearson | -0.14492606055284826 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_pearson_lo | -0.15878842919691502 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_pearson_hi | -0.1312738001706867 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_dists | 0.016042032341162363 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_dists_lo | 0.014560984668642654 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_dists_hi | 0.01757179651901551 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_false_hot_per_img | -0.6699029126213593 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_false_hot_per_img_lo | -0.8229731525784157 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_false_hot_per_img_hi | -0.5201866010333753 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_psnr | -0.1979328799129029 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_psnr_lo | -0.2190361584382164 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | d_psnr_hi | -0.17618071982460548 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | c1_4_vs_TG | True |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | c5_i | True |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | c5_ii | False |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | c5_better_than_R2 | False |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | holm_family | D24 registered |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | p_holm_recall_person | 0.048 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | p_holm_false_hot | 0.0 |
| T3.141 | KAIST-N · kaistN · E1_a0.3 | seeds | 42 43 44 45 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | label | exploratory (D27) |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_recall_person | -0.02103960396039604 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_recall_person_lo | -0.03210405050342974 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_recall_person_hi | -0.010478693775240218 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_pearson | -0.06883253875586312 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_pearson_lo | -0.07583426891138613 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_pearson_hi | -0.06192079178658345 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_dists | 0.006920418764154116 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_dists_lo | 0.006111856076088144 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_dists_hi | 0.007798195695293292 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_false_hot_per_img | -0.39927184466019416 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_false_hot_per_img_lo | -0.4975814922743291 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_false_hot_per_img_hi | -0.30635212418300667 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_psnr | -0.08635099735407893 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_psnr_lo | -0.09656674728817477 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | d_psnr_hi | -0.07614181267745955 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | c1_4_vs_TG | True |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | c5_i | True |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | c5_ii | False |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | c5_better_than_R2 | False |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | holm_family | D27 exploratory |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | p_holm_recall_person | 0.0 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | p_holm_false_hot | 0.0 |
| T3.142 | KAIST-N · kaistN · E1_a0.4 | seeds | 42 43 44 45 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_recall_person | 0.011138613861386138 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_recall_person_lo | -0.0011852613470652571 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_recall_person_hi | 0.024011978487614077 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_pearson | 0.05544565658190074 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_pearson_lo | 0.04917950058360037 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_pearson_hi | 0.06191167398368798 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_dists | -0.0046437240516146025 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_dists_lo | -0.005650916228420215 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_dists_hi | -0.0037348531562201217 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_false_hot_per_img | 0.5400485436893204 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_false_hot_per_img_lo | 0.43449132962982195 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_false_hot_per_img_hi | 0.6436922942345027 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_psnr | 0.059951889143990605 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_psnr_lo | 0.05083957635797078 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | d_psnr_hi | 0.06923721856960874 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | c1_4_vs_TG | True |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | c5_i | False |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | c5_ii | True |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | c5_better_than_R2 | False |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | holm_family | D24 registered |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | p_holm_recall_person | 0.46199999999999997 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | p_holm_false_hot | 0.0 |
| T3.143 | KAIST-N · kaistN · E1_a0.6 | seeds | 42 43 44 45 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_recall_person | 0.022277227722772276 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_recall_person_lo | 0.002450092355782893 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_recall_person_hi | 0.045454545454545456 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_pearson | 0.0944519337024757 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_pearson_lo | 0.08319929077768867 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_pearson_hi | 0.10598268159264874 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_dists | -0.006085643420616785 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_dists_lo | -0.008208321776861946 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_dists_hi | -0.004199466788868527 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_false_hot_per_img | 1.0424757281553398 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_false_hot_per_img_lo | 0.8867817324185249 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_false_hot_per_img_hi | 1.190847236265588 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_psnr | 0.09137388798294044 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_psnr_lo | 0.07430790522615678 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | d_psnr_hi | 0.10900407597344274 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | c1_4_vs_TG | False |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | c5_i | True |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | c5_ii | True |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | c5_better_than_R2 | True |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | holm_family | D24 registered |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | p_holm_recall_person | 0.27 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | p_holm_false_hot | 0.0 |
| T3.144 | KAIST-N · kaistN · E1_a0.7 | seeds | 42 43 44 45 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_recall_person | 0.02599009900990099 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_recall_person_lo | 0.0 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_recall_person_hi | 0.05386875744773047 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_pearson | 0.1175375299229704 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_pearson_lo | 0.10253658576675444 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_pearson_hi | 0.13330906221375427 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_dists | -0.004691284646590551 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_dists_lo | -0.008012764710475751 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_dists_hi | -0.0017462913093689184 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_false_hot_per_img | 1.4490291262135921 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_false_hot_per_img_lo | 1.234423975930085 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_false_hot_per_img_hi | 1.6497753456221198 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_psnr | 0.09409382159232048 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_psnr_lo | 0.0701567658973483 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | d_psnr_hi | 0.11956667843711752 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | c1_4_vs_TG | False |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | c5_i | False |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | c5_ii | True |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | c5_better_than_R2 | False |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | holm_family | D24 registered |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | p_holm_recall_person | 0.42 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | p_holm_false_hot | 0.0 |
| T3.145 | KAIST-N · kaistN · E1_a0.8 | seeds | 42 43 44 45 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_recall_person | 0.028465346534653466 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_recall_person_lo | -0.005982854864433812 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_recall_person_hi | 0.06363688973063972 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_pearson | 0.12765805098160327 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_pearson_lo | 0.10979018434385218 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_pearson_hi | 0.14630513147451904 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_dists | -0.0009423711647590002 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_dists_lo | -0.005238476505356211 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_dists_hi | 0.0029344019184035872 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_false_hot_per_img | 1.6686893203883495 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_false_hot_per_img_lo | 1.4305467428087986 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_false_hot_per_img_hi | 1.890941966739967 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_psnr | 0.06813282665996706 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_psnr_lo | 0.03783911388307572 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | d_psnr_hi | 0.10010600612875477 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | c1_4_vs_TG | False |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | c5_i | False |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | c5_ii | True |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | c5_better_than_R2 | False |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | holm_family | D24 registered |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | p_holm_recall_person | 0.56 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | p_holm_false_hot | 0.0 |
| T3.146 | KAIST-N · kaistN · E1_a0.9 | seeds | 42 43 44 45 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_recall_person | 0.0012376237623762376 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_recall_person_lo | -0.010223619659942715 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_recall_person_hi | 0.01601401767603591 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_pearson | 0.0004558062605236144 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_pearson_lo | -0.000561408985721624 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_pearson_hi | 0.0015575083478444034 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_dists | -0.0006091305986046791 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_dists_lo | -0.0010202726811015495 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_dists_hi | -0.00023738309642258959 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_false_hot_per_img | 0.7111650485436893 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_false_hot_per_img_lo | 0.5887371323529412 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_false_hot_per_img_hi | 0.8317479674796745 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_psnr | -0.03147619809827728 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_psnr_lo | -0.036427886037727314 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | d_psnr_hi | -0.026561050627824195 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | c1_4_vs_TG | True |
| T3.147 | KAIST-N · kaistN · E2a-R2 | c5_i | False |
| T3.147 | KAIST-N · kaistN · E2a-R2 | c5_ii | True |
| T3.147 | KAIST-N · kaistN · E2a-R2 | c5_better_than_R2 | False |
| T3.147 | KAIST-N · kaistN · E2a-R2 | holm_family | D24 registered |
| T3.147 | KAIST-N · kaistN · E2a-R2 | p_holm_recall_person | 1.0 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | p_holm_false_hot | 0.0 |
| T3.147 | KAIST-N · kaistN · E2a-R2 | seeds | 42 43 44 45 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_recall_person | -0.09653465346534654 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_recall_person_lo | -0.13961082135949157 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_recall_person_hi | -0.049272365196078464 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_pearson | -0.3464217836683901 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_pearson_lo | -0.3739961115643252 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_pearson_hi | -0.3189565259489343 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_dists | 0.04065885469317436 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_dists_lo | 0.0375621743362259 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_dists_hi | 0.043596485811979356 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_false_hot_per_img | 0.11771844660194175 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_false_hot_per_img_lo | -0.017946917689480618 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_false_hot_per_img_hi | 0.2525043857541092 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_psnr | -0.6905909946860166 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_psnr_lo | -0.7497970303133648 |
| T3.148 | KAIST-N · kaistN · E2a-TG | d_psnr_hi | -0.6292012493791281 |
| T3.148 | KAIST-N · kaistN · E2a-TG | c1_4_vs_TG | False |
| T3.148 | KAIST-N · kaistN · E2a-TG | c5_i | False |
| T3.148 | KAIST-N · kaistN · E2a-TG | c5_ii | False |
| T3.148 | KAIST-N · kaistN · E2a-TG | c5_better_than_R2 | False |
| T3.148 | KAIST-N · kaistN · E2a-TG | holm_family | D24 registered |
| T3.148 | KAIST-N · kaistN · E2a-TG | p_holm_recall_person | 0.0 |
| T3.148 | KAIST-N · kaistN · E2a-TG | p_holm_false_hot | 0.336 |
| T3.148 | KAIST-N · kaistN · E2a-TG | seeds | 42 43 44 45 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_recall_person | 0.006188118811881188 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_recall_person_lo | -0.014030970534281128 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_recall_person_hi | 0.02778130287648052 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_pearson | -0.00022142082325747348 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_pearson_lo | -0.0010423040039568988 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_pearson_hi | 0.0007919513657549453 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_dists | -0.00020672051856915157 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_dists_lo | -0.000555156150654437 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_dists_hi | 0.00015817469751587754 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_false_hot_per_img | 0.28883495145631066 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_false_hot_per_img_lo | 0.20147369678700094 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_false_hot_per_img_hi | 0.3822150735294117 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_psnr | -0.020323979347442973 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_psnr_lo | -0.024858069197153762 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | d_psnr_hi | -0.016163009737689936 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | c1_4_vs_TG | True |
| T3.149 | KAIST-N · kaistN · E2b-R2 | c5_i | False |
| T3.149 | KAIST-N · kaistN · E2b-R2 | c5_ii | True |
| T3.149 | KAIST-N · kaistN · E2b-R2 | c5_better_than_R2 | False |
| T3.149 | KAIST-N · kaistN · E2b-R2 | holm_family | D24 registered |
| T3.149 | KAIST-N · kaistN · E2b-R2 | p_holm_recall_person | 1.0 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | p_holm_false_hot | 0.0 |
| T3.149 | KAIST-N · kaistN · E2b-R2 | seeds | 42 43 44 45 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_recall_person | -0.08044554455445545 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_recall_person_lo | -0.12680177621555158 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_recall_person_hi | -0.025125515215294256 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_pearson | -0.35229829149745573 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_pearson_lo | -0.3796525948355541 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_pearson_hi | -0.32498682839553666 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_dists | 0.04212718158960342 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_dists_lo | 0.039150392127513534 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_dists_hi | 0.0450663088032985 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_false_hot_per_img | -0.07766990291262135 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_false_hot_per_img_lo | -0.22624084249084248 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_false_hot_per_img_hi | 0.08048780487804878 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_psnr | -0.6801762278866744 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_psnr_lo | -0.7377737471189583 |
| T3.150 | KAIST-N · kaistN · E2b-TG | d_psnr_hi | -0.6196618538996176 |
| T3.150 | KAIST-N · kaistN · E2b-TG | c1_4_vs_TG | True |
| T3.150 | KAIST-N · kaistN · E2b-TG | c5_i | False |
| T3.150 | KAIST-N · kaistN · E2b-TG | c5_ii | False |
| T3.150 | KAIST-N · kaistN · E2b-TG | c5_better_than_R2 | False |
| T3.150 | KAIST-N · kaistN · E2b-TG | holm_family | D24 registered |
| T3.150 | KAIST-N · kaistN · E2b-TG | p_holm_recall_person | 0.088 |
| T3.150 | KAIST-N · kaistN · E2b-TG | p_holm_false_hot | 0.672 |
| T3.150 | KAIST-N · kaistN · E2b-TG | seeds | 42 43 44 45 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_recall_person | 0.0012376237623762376 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_recall_person_lo | -0.008155838444885441 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_recall_person_hi | 0.01170300169813205 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_pearson | -0.00017402548837319186 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_pearson_lo | -0.0004554715149493172 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_pearson_hi | 0.00012317704909130047 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_dists | -3.7124194204807284e-05 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_dists_lo | -0.00021375657137912607 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_dists_hi | 0.00016597730351032848 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_false_hot_per_img | 0.13592233009708737 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_false_hot_per_img_lo | 0.0874340668277721 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_false_hot_per_img_hi | 0.18625061274509805 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_psnr | -0.007216465922692864 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_psnr_lo | -0.009123894060942377 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | d_psnr_hi | -0.00551285938637806 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | c1_4_vs_TG | True |
| T3.151 | KAIST-N · kaistN · E2c-R2 | c5_i | False |
| T3.151 | KAIST-N · kaistN · E2c-R2 | c5_ii | True |
| T3.151 | KAIST-N · kaistN · E2c-R2 | c5_better_than_R2 | False |
| T3.151 | KAIST-N · kaistN · E2c-R2 | holm_family | D24 registered |
| T3.151 | KAIST-N · kaistN · E2c-R2 | p_holm_recall_person | 1.0 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | p_holm_false_hot | 0.0 |
| T3.151 | KAIST-N · kaistN · E2c-R2 | seeds | 42 43 44 45 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_recall_person | -0.11262376237623763 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_recall_person_lo | -0.1576371274571972 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_recall_person_hi | -0.062199987068408125 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_pearson | -0.35861303402888367 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_pearson_lo | -0.38668810838181455 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_pearson_hi | -0.33107329422229953 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_dists | 0.042952645445863406 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_dists_lo | 0.0399102906000306 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_dists_hi | 0.04586539583312018 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_false_hot_per_img | -0.41504854368932037 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_false_hot_per_img_lo | -0.5825477107495239 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_false_hot_per_img_hi | -0.2462740208749941 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_psnr | -0.6657359533690909 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_psnr_lo | -0.7244810812394102 |
| T3.152 | KAIST-N · kaistN · E2c-TG | d_psnr_hi | -0.6054513229362178 |
| T3.152 | KAIST-N · kaistN · E2c-TG | c1_4_vs_TG | False |
| T3.152 | KAIST-N · kaistN · E2c-TG | c5_i | True |
| T3.152 | KAIST-N · kaistN · E2c-TG | c5_ii | False |
| T3.152 | KAIST-N · kaistN · E2c-TG | c5_better_than_R2 | False |
| T3.152 | KAIST-N · kaistN · E2c-TG | holm_family | D24 registered |
| T3.152 | KAIST-N · kaistN · E2c-TG | p_holm_recall_person | 0.0 |
| T3.152 | KAIST-N · kaistN · E2c-TG | p_holm_false_hot | 0.0 |
| T3.152 | KAIST-N · kaistN · E2c-TG | seeds | 42 43 44 45 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_recall_person | -0.04084158415841584 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_recall_person_lo | -0.07692522321428572 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_recall_person_hi | -0.00738611954404859 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_pearson | -0.26381894931842953 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_pearson_lo | -0.28921229655912994 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_pearson_hi | -0.23812792788753628 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_dists | 0.049831689521670344 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_dists_lo | 0.046384064478562685 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_dists_hi | 0.053258311500126505 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_false_hot_per_img | 0.03640776699029126 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_false_hot_per_img_lo | -0.1304425837320574 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_false_hot_per_img_hi | 0.2208143649450756 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_psnr | -0.6641360820450487 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_psnr_lo | -0.7100918726264405 |
| T3.153 | KAIST-N · kaistN · E3_p1 | d_psnr_hi | -0.6193511390941541 |
| T3.153 | KAIST-N · kaistN · E3_p1 | c1_4_vs_TG | True |
| T3.153 | KAIST-N · kaistN · E3_p1 | c5_i | False |
| T3.153 | KAIST-N · kaistN · E3_p1 | c5_ii | False |
| T3.153 | KAIST-N · kaistN · E3_p1 | c5_better_than_R2 | False |
| T3.153 | KAIST-N · kaistN · E3_p1 | holm_family | D24 registered |
| T3.153 | KAIST-N · kaistN · E3_p1 | p_holm_recall_person | 0.2 |
| T3.153 | KAIST-N · kaistN · E3_p1 | p_holm_false_hot | 0.672 |
| T3.153 | KAIST-N · kaistN · E3_p1 | seeds | 42 43 44 45 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_recall_person | -0.03712871287128713 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_recall_person_lo | -0.07266909110861824 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_recall_person_hi | -0.0029069767441860465 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_pearson | -0.2660675597529327 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_pearson_lo | -0.29134639781375904 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_pearson_hi | -0.24038984413063402 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_dists | 0.051968938360611595 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_dists_lo | 0.048518901161917156 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_dists_hi | 0.055493542959148275 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_false_hot_per_img | 0.12135922330097088 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_false_hot_per_img_lo | -0.05027532089620905 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_false_hot_per_img_hi | 0.2987873774509802 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_psnr | -0.6955053337938809 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_psnr_lo | -0.7438805624226006 |
| T3.154 | KAIST-N · kaistN · E3_pinf | d_psnr_hi | -0.6487468629824673 |
| T3.154 | KAIST-N · kaistN · E3_pinf | c1_4_vs_TG | True |
| T3.154 | KAIST-N · kaistN · E3_pinf | c5_i | False |
| T3.154 | KAIST-N · kaistN · E3_pinf | c5_ii | False |
| T3.154 | KAIST-N · kaistN · E3_pinf | c5_better_than_R2 | False |
| T3.154 | KAIST-N · kaistN · E3_pinf | holm_family | D24 registered |
| T3.154 | KAIST-N · kaistN · E3_pinf | p_holm_recall_person | 0.28 |
| T3.154 | KAIST-N · kaistN · E3_pinf | p_holm_false_hot | 0.516 |
| T3.154 | KAIST-N · kaistN · E3_pinf | seeds | 42 43 44 45 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_recall_person | 0.0012376237623762376 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_recall_person_lo | -0.007177033492822967 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_recall_person_hi | 0.01056384603919815 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_pearson | 0.0001651100445280557 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_pearson_lo | -0.00010575766631266602 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_pearson_hi | 0.00046091251860966206 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_dists | -1.1902861297130585e-05 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_dists_lo | -0.00014366872458702933 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_dists_hi | 0.00014967946636195467 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_false_hot_per_img | 0.12864077669902912 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_false_hot_per_img_lo | 0.0817523985666397 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_false_hot_per_img_hi | 0.17874289902877036 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_psnr | -0.006277004372513617 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_psnr_lo | -0.007898527942387667 |
| T3.155 | KAIST-N · kaistN · E4-R2 | d_psnr_hi | -0.004768720061973091 |
| T3.155 | KAIST-N · kaistN · E4-R2 | c1_4_vs_TG | True |
| T3.155 | KAIST-N · kaistN · E4-R2 | c5_i | False |
| T3.155 | KAIST-N · kaistN · E4-R2 | c5_ii | True |
| T3.155 | KAIST-N · kaistN · E4-R2 | c5_better_than_R2 | False |
| T3.155 | KAIST-N · kaistN · E4-R2 | holm_family | D24 registered |
| T3.155 | KAIST-N · kaistN · E4-R2 | p_holm_recall_person | 1.0 |
| T3.155 | KAIST-N · kaistN · E4-R2 | p_holm_false_hot | 0.0 |
| T3.155 | KAIST-N · kaistN · E4-R2 | seeds | 42 43 44 45 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_recall_person | -0.11262376237623763 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_recall_person_lo | -0.15782306674507496 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_recall_person_hi | -0.062199987068408125 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_pearson | -0.3586948483901692 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_pearson_lo | -0.38680814970483596 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_pearson_hi | -0.331119974934087 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_dists | 0.04313253021488587 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_dists_lo | 0.04003030765233171 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_dists_hi | 0.046114703370686856 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_false_hot_per_img | -0.4890776699029126 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_false_hot_per_img_lo | -0.6646929146039604 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_false_hot_per_img_hi | -0.3166414141414143 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_psnr | -0.6640649534817863 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_psnr_lo | -0.7227836717952795 |
| T3.156 | KAIST-N · kaistN · E4-TG | d_psnr_hi | -0.6040288502474636 |
| T3.156 | KAIST-N · kaistN · E4-TG | c1_4_vs_TG | False |
| T3.156 | KAIST-N · kaistN · E4-TG | c5_i | True |
| T3.156 | KAIST-N · kaistN · E4-TG | c5_ii | False |
| T3.156 | KAIST-N · kaistN · E4-TG | c5_better_than_R2 | False |
| T3.156 | KAIST-N · kaistN · E4-TG | holm_family | D24 registered |
| T3.156 | KAIST-N · kaistN · E4-TG | p_holm_recall_person | 0.0 |
| T3.156 | KAIST-N · kaistN · E4-TG | p_holm_false_hot | 0.0 |
| T3.156 | KAIST-N · kaistN · E4-TG | seeds | 42 43 44 45 |
| T3.157 | KAIST-N · kaistN · E8_k3 | label | exploratory (D29) |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_recall_person | 0.0024752475247524753 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_recall_person_lo | 0.0 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_recall_person_hi | 0.008810896605338169 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_pearson | -0.0003905313103584772 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_pearson_lo | -0.0005276678981291729 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_pearson_hi | -0.0002578582738632581 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_dists | -0.00013582141449054082 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_dists_lo | -0.00028274778087547764 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_dists_hi | 9.459414142222401e-06 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_false_hot_per_img | 0.25970873786407767 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_false_hot_per_img_lo | 0.198775090442292 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_false_hot_per_img_hi | 0.3229716127902906 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_psnr | -0.004757241173200325 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_psnr_lo | -0.0056553003225190655 |
| T3.157 | KAIST-N · kaistN · E8_k3 | d_psnr_hi | -0.003926401792551872 |
| T3.157 | KAIST-N · kaistN · E8_k3 | c1_4_vs_TG | True |
| T3.157 | KAIST-N · kaistN · E8_k3 | c5_i | False |
| T3.157 | KAIST-N · kaistN · E8_k3 | c5_ii | True |
| T3.157 | KAIST-N · kaistN · E8_k3 | c5_better_than_R2 | False |
| T3.157 | KAIST-N · kaistN · E8_k3 | holm_family | D29 exploratory |
| T3.157 | KAIST-N · kaistN · E8_k3 | p_holm_recall_person | 0.736 |
| T3.157 | KAIST-N · kaistN · E8_k3 | p_holm_false_hot | 0.0 |
| T3.157 | KAIST-N · kaistN · E8_k3 | seeds | 42 43 44 45 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | label | D29: ≡ R2 giống từng bit (unit test); Δ = 0 theo định nghĩa |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | d_recall_person | 0.0 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | d_recall_vehicle | 0.0 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | d_pearson | 0.0 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | d_dists | 0.0 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | d_false_hot_per_img | 0.0 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | d_psnr | 0.0 |
| T3.158 | KAIST-N · kaistN · E8 (κ*=∞) | c5_better_than_R2 | False |

## T4_controls.csv (380 dòng)

Nguồn: P4/P7/stats_cp3/<tag>/deltas.csv (delta, ci_lo, ci_hi)

| # | khóa | trường | giá trị |
|---|---|---|---|
| T4.1 | MSRS · msrs · E6_TG_t200 · TG · recall_person · E6 | delta | 0.08839779005524862 |
| T4.1 | MSRS · msrs · E6_TG_t200 · TG · recall_person · E6 | ci_lo | 0.029069767441860465 |
| T4.1 | MSRS · msrs · E6_TG_t200 · TG · recall_person · E6 | ci_hi | 0.14554379255666447 |
| T4.1 | MSRS · msrs · E6_TG_t200 · TG · recall_person · E6 | n_units | 75 |
| T4.1 | MSRS · msrs · E6_TG_t200 · TG · recall_person · E6 | seeds | 42 |
| T4.2 | MSRS · msrs · E6_TG_t200 · TG · pearson · E6 | delta | 0.0221645673921165 |
| T4.2 | MSRS · msrs · E6_TG_t200 · TG · pearson · E6 | ci_lo | 0.013181572047516063 |
| T4.2 | MSRS · msrs · E6_TG_t200 · TG · pearson · E6 | ci_hi | 0.031257835336147545 |
| T4.2 | MSRS · msrs · E6_TG_t200 · TG · pearson · E6 | n_units | 98 |
| T4.2 | MSRS · msrs · E6_TG_t200 · TG · pearson · E6 | seeds | 42 |
| T4.3 | MSRS · msrs · E6_TG_t200 · TG · dists · E6 | delta | 0.0252334505927806 |
| T4.3 | MSRS · msrs · E6_TG_t200 · TG · dists · E6 | ci_lo | 0.020132431524748706 |
| T4.3 | MSRS · msrs · E6_TG_t200 · TG · dists · E6 | ci_hi | 0.029970522909140096 |
| T4.3 | MSRS · msrs · E6_TG_t200 · TG · dists · E6 | n_units | 98 |
| T4.3 | MSRS · msrs · E6_TG_t200 · TG · dists · E6 | seeds | 42 |
| T4.4 | MSRS · msrs · E6_TG_t200 · TG · false_hot_per_img · E6 | delta | -0.24489795918367346 |
| T4.4 | MSRS · msrs · E6_TG_t200 · TG · false_hot_per_img · E6 | ci_lo | -0.6941326530612245 |
| T4.4 | MSRS · msrs · E6_TG_t200 · TG · false_hot_per_img · E6 | ci_hi | 0.20408163265306123 |
| T4.4 | MSRS · msrs · E6_TG_t200 · TG · false_hot_per_img · E6 | n_units | 98 |
| T4.4 | MSRS · msrs · E6_TG_t200 · TG · false_hot_per_img · E6 | seeds | 42 |
| T4.5 | MSRS · msrs · E6_TG_t200 · R2 · recall_person · E6 | delta | -0.0718232044198895 |
| T4.5 | MSRS · msrs · E6_TG_t200 · R2 · recall_person · E6 | ci_lo | -0.13872832369942195 |
| T4.5 | MSRS · msrs · E6_TG_t200 · R2 · recall_person · E6 | ci_hi | -0.010360037199415452 |
| T4.5 | MSRS · msrs · E6_TG_t200 · R2 · recall_person · E6 | n_units | 75 |
| T4.5 | MSRS · msrs · E6_TG_t200 · R2 · recall_person · E6 | seeds | 42 |
| T4.6 | MSRS · msrs · E6_TG_t200 · R2 · pearson · E6 | delta | -0.030618484945654573 |
| T4.6 | MSRS · msrs · E6_TG_t200 · R2 · pearson · E6 | ci_lo | -0.041397179474547095 |
| T4.6 | MSRS · msrs · E6_TG_t200 · R2 · pearson · E6 | ci_hi | -0.020356408919099473 |
| T4.6 | MSRS · msrs · E6_TG_t200 · R2 · pearson · E6 | n_units | 98 |
| T4.6 | MSRS · msrs · E6_TG_t200 · R2 · pearson · E6 | seeds | 42 |
| T4.7 | MSRS · msrs · E6_TG_t200 · R2 · dists · E6 | delta | 0.02216018584309792 |
| T4.7 | MSRS · msrs · E6_TG_t200 · R2 · dists · E6 | ci_lo | 0.01901655869216335 |
| T4.7 | MSRS · msrs · E6_TG_t200 · R2 · dists · E6 | ci_hi | 0.025022258183785846 |
| T4.7 | MSRS · msrs · E6_TG_t200 · R2 · dists · E6 | n_units | 98 |
| T4.7 | MSRS · msrs · E6_TG_t200 · R2 · dists · E6 | seeds | 42 |
| T4.8 | MSRS · msrs · E6_TG_t200 · R2 · false_hot_per_img · E6 | delta | -0.061224489795918366 |
| T4.8 | MSRS · msrs · E6_TG_t200 · R2 · false_hot_per_img · E6 | ci_lo | -0.5714285714285714 |
| T4.8 | MSRS · msrs · E6_TG_t200 · R2 · false_hot_per_img · E6 | ci_hi | 0.46964285714285575 |
| T4.8 | MSRS · msrs · E6_TG_t200 · R2 · false_hot_per_img · E6 | n_units | 98 |
| T4.8 | MSRS · msrs · E6_TG_t200 · R2 · false_hot_per_img · E6 | seeds | 42 |
| T4.9 | MSRS · msrs · E6_TG_t400 · TG · recall_person · E6 | delta | 0.13812154696132597 |
| T4.9 | MSRS · msrs · E6_TG_t400 · TG · recall_person · E6 | ci_lo | 0.05589975363475485 |
| T4.9 | MSRS · msrs · E6_TG_t400 · TG · recall_person · E6 | ci_hi | 0.22037028120184882 |
| T4.9 | MSRS · msrs · E6_TG_t400 · TG · recall_person · E6 | n_units | 75 |
| T4.9 | MSRS · msrs · E6_TG_t400 · TG · recall_person · E6 | seeds | 42 |
| T4.10 | MSRS · msrs · E6_TG_t400 · TG · pearson · E6 | delta | 0.007929840807973198 |
| T4.10 | MSRS · msrs · E6_TG_t400 · TG · pearson · E6 | ci_lo | -0.011378869602410918 |
| T4.10 | MSRS · msrs · E6_TG_t400 · TG · pearson · E6 | ci_hi | 0.027611134192122147 |
| T4.10 | MSRS · msrs · E6_TG_t400 · TG · pearson · E6 | n_units | 98 |
| T4.10 | MSRS · msrs · E6_TG_t400 · TG · pearson · E6 | seeds | 42 |
| T4.11 | MSRS · msrs · E6_TG_t400 · TG · dists · E6 | delta | 0.02805230082297812 |
| T4.11 | MSRS · msrs · E6_TG_t400 · TG · dists · E6 | ci_lo | 0.021699924295654104 |
| T4.11 | MSRS · msrs · E6_TG_t400 · TG · dists · E6 | ci_hi | 0.03438571753854654 |
| T4.11 | MSRS · msrs · E6_TG_t400 · TG · dists · E6 | n_units | 98 |
| T4.11 | MSRS · msrs · E6_TG_t400 · TG · dists · E6 | seeds | 42 |
| T4.12 | MSRS · msrs · E6_TG_t400 · TG · false_hot_per_img · E6 | delta | -0.05102040816326531 |
| T4.12 | MSRS · msrs · E6_TG_t400 · TG · false_hot_per_img · E6 | ci_lo | -0.5614795918367347 |
| T4.12 | MSRS · msrs · E6_TG_t400 · TG · false_hot_per_img · E6 | ci_hi | 0.47959183673469385 |
| T4.12 | MSRS · msrs · E6_TG_t400 · TG · false_hot_per_img · E6 | n_units | 98 |
| T4.12 | MSRS · msrs · E6_TG_t400 · TG · false_hot_per_img · E6 | seeds | 42 |
| T4.13 | MSRS · msrs · E6_TG_t400 · R2 · recall_person · E6 | delta | -0.022099447513812154 |
| T4.13 | MSRS · msrs · E6_TG_t400 · R2 · recall_person · E6 | ci_lo | -0.06951871657754011 |
| T4.13 | MSRS · msrs · E6_TG_t400 · R2 · recall_person · E6 | ci_hi | 0.02381669535283989 |
| T4.13 | MSRS · msrs · E6_TG_t400 · R2 · recall_person · E6 | n_units | 75 |
| T4.13 | MSRS · msrs · E6_TG_t400 · R2 · recall_person · E6 | seeds | 42 |
| T4.14 | MSRS · msrs · E6_TG_t400 · R2 · pearson · E6 | delta | -0.044853211529797876 |
| T4.14 | MSRS · msrs · E6_TG_t400 · R2 · pearson · E6 | ci_lo | -0.0545091581054277 |
| T4.14 | MSRS · msrs · E6_TG_t400 · R2 · pearson · E6 | ci_hi | -0.03513659105892398 |
| T4.14 | MSRS · msrs · E6_TG_t400 · R2 · pearson · E6 | n_units | 98 |
| T4.14 | MSRS · msrs · E6_TG_t400 · R2 · pearson · E6 | seeds | 42 |
| T4.15 | MSRS · msrs · E6_TG_t400 · R2 · dists · E6 | delta | 0.02497903607329544 |
| T4.15 | MSRS · msrs · E6_TG_t400 · R2 · dists · E6 | ci_lo | 0.02104483430787009 |
| T4.15 | MSRS · msrs · E6_TG_t400 · R2 · dists · E6 | ci_hi | 0.02894016295975568 |
| T4.15 | MSRS · msrs · E6_TG_t400 · R2 · dists · E6 | n_units | 98 |
| T4.15 | MSRS · msrs · E6_TG_t400 · R2 · dists · E6 | seeds | 42 |
| T4.16 | MSRS · msrs · E6_TG_t400 · R2 · false_hot_per_img · E6 | delta | 0.1326530612244898 |
| T4.16 | MSRS · msrs · E6_TG_t400 · R2 · false_hot_per_img · E6 | ci_lo | -0.3877551020408163 |
| T4.16 | MSRS · msrs · E6_TG_t400 · R2 · false_hot_per_img · E6 | ci_hi | 0.6530612244897959 |
| T4.16 | MSRS · msrs · E6_TG_t400 · R2 · false_hot_per_img · E6 | n_units | 98 |
| T4.16 | MSRS · msrs · E6_TG_t400 · R2 · false_hot_per_img · E6 | seeds | 42 |
| T4.17 | MSRS · msrs · E6_TG_t600 · TG · recall_person · E6 | delta | 0.13812154696132597 |
| T4.17 | MSRS · msrs · E6_TG_t600 · TG · recall_person · E6 | ci_lo | 0.0517130857648099 |
| T4.17 | MSRS · msrs · E6_TG_t600 · TG · recall_person · E6 | ci_hi | 0.22451338917069705 |
| T4.17 | MSRS · msrs · E6_TG_t600 · TG · recall_person · E6 | n_units | 75 |
| T4.17 | MSRS · msrs · E6_TG_t600 · TG · recall_person · E6 | seeds | 42 |
| T4.18 | MSRS · msrs · E6_TG_t600 · TG · pearson · E6 | delta | -0.026981790235192468 |
| T4.18 | MSRS · msrs · E6_TG_t600 · TG · pearson · E6 | ci_lo | -0.05319410881663227 |
| T4.18 | MSRS · msrs · E6_TG_t600 · TG · pearson · E6 | ci_hi | -0.0016586978938153791 |
| T4.18 | MSRS · msrs · E6_TG_t600 · TG · pearson · E6 | n_units | 98 |
| T4.18 | MSRS · msrs · E6_TG_t600 · TG · pearson · E6 | seeds | 42 |
| T4.19 | MSRS · msrs · E6_TG_t600 · TG · dists · E6 | delta | 0.025491495521701112 |
| T4.19 | MSRS · msrs · E6_TG_t600 · TG · dists · E6 | ci_lo | 0.018622382228471793 |
| T4.19 | MSRS · msrs · E6_TG_t600 · TG · dists · E6 | ci_hi | 0.032044948515843365 |
| T4.19 | MSRS · msrs · E6_TG_t600 · TG · dists · E6 | n_units | 98 |
| T4.19 | MSRS · msrs · E6_TG_t600 · TG · dists · E6 | seeds | 42 |
| T4.20 | MSRS · msrs · E6_TG_t600 · TG · false_hot_per_img · E6 | delta | 0.6836734693877551 |
| T4.20 | MSRS · msrs · E6_TG_t600 · TG · false_hot_per_img · E6 | ci_lo | 0.06096938775510206 |
| T4.20 | MSRS · msrs · E6_TG_t600 · TG · false_hot_per_img · E6 | ci_hi | 1.336734693877551 |
| T4.20 | MSRS · msrs · E6_TG_t600 · TG · false_hot_per_img · E6 | n_units | 98 |
| T4.20 | MSRS · msrs · E6_TG_t600 · TG · false_hot_per_img · E6 | seeds | 42 |
| T4.21 | MSRS · msrs · E6_TG_t600 · R2 · recall_person · E6 | delta | -0.022099447513812154 |
| T4.21 | MSRS · msrs · E6_TG_t600 · R2 · recall_person · E6 | ci_lo | -0.07407407407407407 |
| T4.21 | MSRS · msrs · E6_TG_t600 · R2 · recall_person · E6 | ci_hi | 0.028574846206425135 |
| T4.21 | MSRS · msrs · E6_TG_t600 · R2 · recall_person · E6 | n_units | 75 |
| T4.21 | MSRS · msrs · E6_TG_t600 · R2 · recall_person · E6 | seeds | 42 |
| T4.22 | MSRS · msrs · E6_TG_t600 · R2 · pearson · E6 | delta | -0.07976484257296354 |
| T4.22 | MSRS · msrs · E6_TG_t600 · R2 · pearson · E6 | ci_lo | -0.09320793620053171 |
| T4.22 | MSRS · msrs · E6_TG_t600 · R2 · pearson · E6 | ci_hi | -0.06687897442504229 |
| T4.22 | MSRS · msrs · E6_TG_t600 · R2 · pearson · E6 | n_units | 98 |
| T4.22 | MSRS · msrs · E6_TG_t600 · R2 · pearson · E6 | seeds | 42 |
| T4.23 | MSRS · msrs · E6_TG_t600 · R2 · dists · E6 | delta | 0.022418230772018433 |
| T4.23 | MSRS · msrs · E6_TG_t600 · R2 · dists · E6 | ci_lo | 0.017562201223811327 |
| T4.23 | MSRS · msrs · E6_TG_t600 · R2 · dists · E6 | ci_hi | 0.027317672481342228 |
| T4.23 | MSRS · msrs · E6_TG_t600 · R2 · dists · E6 | n_units | 98 |
| T4.23 | MSRS · msrs · E6_TG_t600 · R2 · dists · E6 | seeds | 42 |
| T4.24 | MSRS · msrs · E6_TG_t600 · R2 · false_hot_per_img · E6 | delta | 0.8673469387755102 |
| T4.24 | MSRS · msrs · E6_TG_t600 · R2 · false_hot_per_img · E6 | ci_lo | 0.3466836734693878 |
| T4.24 | MSRS · msrs · E6_TG_t600 · R2 · false_hot_per_img · E6 | ci_hi | 1.3982142857142845 |
| T4.24 | MSRS · msrs · E6_TG_t600 · R2 · false_hot_per_img · E6 | n_units | 98 |
| T4.24 | MSRS · msrs · E6_TG_t600 · R2 · false_hot_per_img · E6 | seeds | 42 |
| T4.25 | MSRS · msrs · E6_R2B_t400 · TG · recall_person · E6 | delta | 0.14917127071823205 |
| T4.25 | MSRS · msrs · E6_R2B_t400 · TG · recall_person · E6 | ci_lo | 0.06707317073170732 |
| T4.25 | MSRS · msrs · E6_R2B_t400 · TG · recall_person · E6 | ci_hi | 0.22916666666666666 |
| T4.25 | MSRS · msrs · E6_R2B_t400 · TG · recall_person · E6 | n_units | 75 |
| T4.25 | MSRS · msrs · E6_R2B_t400 · TG · recall_person · E6 | seeds | 42 |
| T4.26 | MSRS · msrs · E6_R2B_t400 · TG · pearson · E6 | delta | -0.04749213897619177 |
| T4.26 | MSRS · msrs · E6_R2B_t400 · TG · pearson · E6 | ci_lo | -0.07434699218330748 |
| T4.26 | MSRS · msrs · E6_R2B_t400 · TG · pearson · E6 | ci_hi | -0.020760138997310208 |
| T4.26 | MSRS · msrs · E6_R2B_t400 · TG · pearson · E6 | n_units | 98 |
| T4.26 | MSRS · msrs · E6_R2B_t400 · TG · pearson · E6 | seeds | 42 |
| T4.27 | MSRS · msrs · E6_R2B_t400 · TG · dists · E6 | delta | 0.029057146943345363 |
| T4.27 | MSRS · msrs · E6_R2B_t400 · TG · dists · E6 | ci_lo | 0.02248768040112087 |
| T4.27 | MSRS · msrs · E6_R2B_t400 · TG · dists · E6 | ci_hi | 0.03509197952796001 |
| T4.27 | MSRS · msrs · E6_R2B_t400 · TG · dists · E6 | n_units | 98 |
| T4.27 | MSRS · msrs · E6_R2B_t400 · TG · dists · E6 | seeds | 42 |
| T4.28 | MSRS · msrs · E6_R2B_t400 · TG · false_hot_per_img · E6 | delta | 1.7959183673469388 |
| T4.28 | MSRS · msrs · E6_R2B_t400 · TG · false_hot_per_img · E6 | ci_lo | 1.1426020408163264 |
| T4.28 | MSRS · msrs · E6_R2B_t400 · TG · false_hot_per_img · E6 | ci_hi | 2.438775510204082 |
| T4.28 | MSRS · msrs · E6_R2B_t400 · TG · false_hot_per_img · E6 | n_units | 98 |
| T4.28 | MSRS · msrs · E6_R2B_t400 · TG · false_hot_per_img · E6 | seeds | 42 |
| T4.29 | MSRS · msrs · E6_R2B_t400 · R2 · recall_person · E6 | delta | -0.011049723756906077 |
| T4.29 | MSRS · msrs · E6_R2B_t400 · R2 · recall_person · E6 | ci_lo | -0.058147085472666865 |
| T4.29 | MSRS · msrs · E6_R2B_t400 · R2 · recall_person · E6 | ci_hi | 0.03529933867037936 |
| T4.29 | MSRS · msrs · E6_R2B_t400 · R2 · recall_person · E6 | n_units | 75 |
| T4.29 | MSRS · msrs · E6_R2B_t400 · R2 · recall_person · E6 | seeds | 42 |
| T4.30 | MSRS · msrs · E6_R2B_t400 · R2 · pearson · E6 | delta | -0.10027519131396284 |
| T4.30 | MSRS · msrs · E6_R2B_t400 · R2 · pearson · E6 | ci_lo | -0.11380504791786235 |
| T4.30 | MSRS · msrs · E6_R2B_t400 · R2 · pearson · E6 | ci_hi | -0.0866481201607995 |
| T4.30 | MSRS · msrs · E6_R2B_t400 · R2 · pearson · E6 | n_units | 98 |
| T4.30 | MSRS · msrs · E6_R2B_t400 · R2 · pearson · E6 | seeds | 42 |
| T4.31 | MSRS · msrs · E6_R2B_t400 · R2 · dists · E6 | delta | 0.025983882193662683 |
| T4.31 | MSRS · msrs · E6_R2B_t400 · R2 · dists · E6 | ci_lo | 0.02184375305565036 |
| T4.31 | MSRS · msrs · E6_R2B_t400 · R2 · dists · E6 | ci_hi | 0.02996653496306769 |
| T4.31 | MSRS · msrs · E6_R2B_t400 · R2 · dists · E6 | n_units | 98 |
| T4.31 | MSRS · msrs · E6_R2B_t400 · R2 · dists · E6 | seeds | 42 |
| T4.32 | MSRS · msrs · E6_R2B_t400 · R2 · false_hot_per_img · E6 | delta | 1.9795918367346939 |
| T4.32 | MSRS · msrs · E6_R2B_t400 · R2 · false_hot_per_img · E6 | ci_lo | 1.4795918367346939 |
| T4.32 | MSRS · msrs · E6_R2B_t400 · R2 · false_hot_per_img · E6 | ci_hi | 2.510204081632653 |
| T4.32 | MSRS · msrs · E6_R2B_t400 · R2 · false_hot_per_img · E6 | n_units | 98 |
| T4.32 | MSRS · msrs · E6_R2B_t400 · R2 · false_hot_per_img · E6 | seeds | 42 |
| T4.33 | MSRS · msrs · R2-1 · TG-ens-2 · recall_person · E7 | delta | 0.11049723756906077 |
| T4.33 | MSRS · msrs · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | 0.037488425925925925 |
| T4.33 | MSRS · msrs · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | 0.18183155080213897 |
| T4.33 | MSRS · msrs · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 75 |
| T4.33 | MSRS · msrs · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.34 | MSRS · msrs · R2-1 · TG-ens-2 · pearson · E7 | delta | 0.020198977212396052 |
| T4.34 | MSRS · msrs · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | 0.005719307290360548 |
| T4.34 | MSRS · msrs · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | 0.03460781670537406 |
| T4.34 | MSRS · msrs · R2-1 · TG-ens-2 · pearson · E7 | n_units | 98 |
| T4.34 | MSRS · msrs · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.35 | MSRS · msrs · R2-1 · TG-ens-2 · dists · E7 | delta | -0.006501121180398124 |
| T4.35 | MSRS · msrs · R2-1 · TG-ens-2 · dists · E7 | ci_lo | -0.010493304337165794 |
| T4.35 | MSRS · msrs · R2-1 · TG-ens-2 · dists · E7 | ci_hi | -0.0025748546026190936 |
| T4.35 | MSRS · msrs · R2-1 · TG-ens-2 · dists · E7 | n_units | 98 |
| T4.35 | MSRS · msrs · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.36 | MSRS · msrs · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | 0.7959183673469388 |
| T4.36 | MSRS · msrs · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | 0.30612244897959184 |
| T4.36 | MSRS · msrs · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | 1.2857142857142858 |
| T4.36 | MSRS · msrs · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 98 |
| T4.36 | MSRS · msrs · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.37 | MSRS · msrs · R2-1 · Bp-ens-2 · recall_person · E7 | delta | 0.022099447513812154 |
| T4.37 | MSRS · msrs · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.03847222222222223 |
| T4.37 | MSRS · msrs · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.08291234887737473 |
| T4.37 | MSRS · msrs · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 75 |
| T4.37 | MSRS · msrs · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.38 | MSRS · msrs · R2-1 · Bp-ens-2 · pearson · E7 | delta | 0.11243589435086983 |
| T4.38 | MSRS · msrs · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | 0.09502182454693424 |
| T4.38 | MSRS · msrs · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | 0.1308975476129323 |
| T4.38 | MSRS · msrs · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 98 |
| T4.38 | MSRS · msrs · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.39 | MSRS · msrs · R2-1 · Bp-ens-2 · dists · E7 | delta | -0.014521115288442495 |
| T4.39 | MSRS · msrs · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.018253649360671337 |
| T4.39 | MSRS · msrs · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | -0.010874753977571218 |
| T4.39 | MSRS · msrs · R2-1 · Bp-ens-2 · dists · E7 | n_units | 98 |
| T4.39 | MSRS · msrs · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.40 | MSRS · msrs · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | -1.4795918367346939 |
| T4.40 | MSRS · msrs · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -2.0306122448979593 |
| T4.40 | MSRS · msrs · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -0.9591836734693877 |
| T4.40 | MSRS · msrs · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 98 |
| T4.40 | MSRS · msrs · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.41 | MSRS · msrs · E5 · R2-K4 · recall_person · E5 | delta | -0.055248618784530384 |
| T4.41 | MSRS · msrs · E5 · R2-K4 · recall_person · E5 | ci_lo | -0.10404925337186899 |
| T4.41 | MSRS · msrs · E5 · R2-K4 · recall_person · E5 | ci_hi | -0.0058462630564851525 |
| T4.41 | MSRS · msrs · E5 · R2-K4 · recall_person · E5 | n_units | 75 |
| T4.41 | MSRS · msrs · E5 · R2-K4 · recall_person · E5 | seeds | ens |
| T4.42 | MSRS · msrs · E5 · R2-K4 · pearson · E5 | delta | -0.010656191662214619 |
| T4.42 | MSRS · msrs · E5 · R2-K4 · pearson · E5 | ci_lo | -0.017655064911808308 |
| T4.42 | MSRS · msrs · E5 · R2-K4 · pearson · E5 | ci_hi | -0.004121165985799445 |
| T4.42 | MSRS · msrs · E5 · R2-K4 · pearson · E5 | n_units | 98 |
| T4.42 | MSRS · msrs · E5 · R2-K4 · pearson · E5 | seeds | ens |
| T4.43 | MSRS · msrs · E5 · R2-K4 · dists · E5 | delta | 0.002376401302765827 |
| T4.43 | MSRS · msrs · E5 · R2-K4 · dists · E5 | ci_lo | -4.2294209100762045e-06 |
| T4.43 | MSRS · msrs · E5 · R2-K4 · dists · E5 | ci_hi | 0.0049031631222793 |
| T4.43 | MSRS · msrs · E5 · R2-K4 · dists · E5 | n_units | 98 |
| T4.43 | MSRS · msrs · E5 · R2-K4 · dists · E5 | seeds | ens |
| T4.44 | MSRS · msrs · E5 · R2-K4 · false_hot_per_img · E5 | delta | -0.23469387755102042 |
| T4.44 | MSRS · msrs · E5 · R2-K4 · false_hot_per_img · E5 | ci_lo | -0.5816326530612245 |
| T4.44 | MSRS · msrs · E5 · R2-K4 · false_hot_per_img · E5 | ci_hi | 0.12244897959183673 |
| T4.44 | MSRS · msrs · E5 · R2-K4 · false_hot_per_img · E5 | n_units | 98 |
| T4.44 | MSRS · msrs · E5 · R2-K4 · false_hot_per_img · E5 | seeds | ens |
| T4.45 | MSRS · msrs · R2-2 · R2-1 · recall_person · E7 | delta | 0.03867403314917127 |
| T4.45 | MSRS · msrs · R2-2 · R2-1 · recall_person · E7 | ci_lo | -0.0058823529411764705 |
| T4.45 | MSRS · msrs · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.08121827411167512 |
| T4.45 | MSRS · msrs · R2-2 · R2-1 · recall_person · E7 | n_units | 75 |
| T4.45 | MSRS · msrs · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.46 | MSRS · msrs · R2-2 · R2-1 · pearson · E7 | delta | 0.022940935108185338 |
| T4.46 | MSRS · msrs · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.01986752596954399 |
| T4.46 | MSRS · msrs · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.02610915732903353 |
| T4.46 | MSRS · msrs · R2-2 · R2-1 · pearson · E7 | n_units | 98 |
| T4.46 | MSRS · msrs · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.47 | MSRS · msrs · R2-2 · R2-1 · dists · E7 | delta | 0.012794453878791965 |
| T4.47 | MSRS · msrs · R2-2 · R2-1 · dists · E7 | ci_lo | 0.010887861464704785 |
| T4.47 | MSRS · msrs · R2-2 · R2-1 · dists · E7 | ci_hi | 0.014845435138867824 |
| T4.47 | MSRS · msrs · R2-2 · R2-1 · dists · E7 | n_units | 98 |
| T4.47 | MSRS · msrs · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.48 | MSRS · msrs · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.29591836734693877 |
| T4.48 | MSRS · msrs · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.5614795918367347 |
| T4.48 | MSRS · msrs · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.01020408163265306 |
| T4.48 | MSRS · msrs · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 98 |
| T4.48 | MSRS · msrs · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.49 | MSRS · msrs · R2-4 · R2-1 · recall_person · E7 | delta | 0.049723756906077346 |
| T4.49 | MSRS · msrs · R2-4 · R2-1 · recall_person · E7 | ci_lo | 0.0 |
| T4.49 | MSRS · msrs · R2-4 · R2-1 · recall_person · E7 | ci_hi | 0.09816216887123656 |
| T4.49 | MSRS · msrs · R2-4 · R2-1 · recall_person · E7 | n_units | 75 |
| T4.49 | MSRS · msrs · R2-4 · R2-1 · recall_person · E7 | seeds | ens |
| T4.50 | MSRS · msrs · R2-4 · R2-1 · pearson · E7 | delta | 0.03229132711231995 |
| T4.50 | MSRS · msrs · R2-4 · R2-1 · pearson · E7 | ci_lo | 0.027595898762972897 |
| T4.50 | MSRS · msrs · R2-4 · R2-1 · pearson · E7 | ci_hi | 0.03671995051642937 |
| T4.50 | MSRS · msrs · R2-4 · R2-1 · pearson · E7 | n_units | 98 |
| T4.50 | MSRS · msrs · R2-4 · R2-1 · pearson · E7 | seeds | ens |
| T4.51 | MSRS · msrs · R2-4 · R2-1 · dists · E7 | delta | 0.025423996302546287 |
| T4.51 | MSRS · msrs · R2-4 · R2-1 · dists · E7 | ci_lo | 0.02266063817909786 |
| T4.51 | MSRS · msrs · R2-4 · R2-1 · dists · E7 | ci_hi | 0.02818375448791348 |
| T4.51 | MSRS · msrs · R2-4 · R2-1 · dists · E7 | n_units | 98 |
| T4.51 | MSRS · msrs · R2-4 · R2-1 · dists · E7 | seeds | ens |
| T4.52 | MSRS · msrs · R2-4 · R2-1 · false_hot_per_img · E7 | delta | -0.6326530612244898 |
| T4.52 | MSRS · msrs · R2-4 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.9693877551020408 |
| T4.52 | MSRS · msrs · R2-4 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.3163265306122449 |
| T4.52 | MSRS · msrs · R2-4 · R2-1 · false_hot_per_img · E7 | n_units | 98 |
| T4.52 | MSRS · msrs · R2-4 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.53 | MSRS · msrs · R2-10 · R2-1 · recall_person · E7 | delta | 0.055248618784530384 |
| T4.53 | MSRS · msrs · R2-10 · R2-1 · recall_person · E7 | ci_lo | 0.0 |
| T4.53 | MSRS · msrs · R2-10 · R2-1 · recall_person · E7 | ci_hi | 0.10990359333917608 |
| T4.53 | MSRS · msrs · R2-10 · R2-1 · recall_person · E7 | n_units | 75 |
| T4.53 | MSRS · msrs · R2-10 · R2-1 · recall_person · E7 | seeds | ens |
| T4.54 | MSRS · msrs · R2-10 · R2-1 · pearson · E7 | delta | 0.03860615678654813 |
| T4.54 | MSRS · msrs · R2-10 · R2-1 · pearson · E7 | ci_lo | 0.03327319480701825 |
| T4.54 | MSRS · msrs · R2-10 · R2-1 · pearson · E7 | ci_hi | 0.04389014508391338 |
| T4.54 | MSRS · msrs · R2-10 · R2-1 · pearson · E7 | n_units | 98 |
| T4.54 | MSRS · msrs · R2-10 · R2-1 · pearson · E7 | seeds | ens |
| T4.55 | MSRS · msrs · R2-10 · R2-1 · dists · E7 | delta | 0.04076782842071689 |
| T4.55 | MSRS · msrs · R2-10 · R2-1 · dists · E7 | ci_lo | 0.03776553292967835 |
| T4.55 | MSRS · msrs · R2-10 · R2-1 · dists · E7 | ci_hi | 0.04390097687743147 |
| T4.55 | MSRS · msrs · R2-10 · R2-1 · dists · E7 | n_units | 98 |
| T4.55 | MSRS · msrs · R2-10 · R2-1 · dists · E7 | seeds | ens |
| T4.56 | MSRS · msrs · R2-10 · R2-1 · false_hot_per_img · E7 | delta | -0.7857142857142857 |
| T4.56 | MSRS · msrs · R2-10 · R2-1 · false_hot_per_img · E7 | ci_lo | -1.1431122448979592 |
| T4.56 | MSRS · msrs · R2-10 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.42831632653061363 |
| T4.56 | MSRS · msrs · R2-10 · R2-1 · false_hot_per_img · E7 | n_units | 98 |
| T4.56 | MSRS · msrs · R2-10 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.57 | MSRS · msrs · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.049723756906077346 |
| T4.57 | MSRS · msrs · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | 0.010202786698435719 |
| T4.57 | MSRS · msrs · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.09473684210526316 |
| T4.57 | MSRS · msrs · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 75 |
| T4.57 | MSRS · msrs · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.58 | MSRS · msrs · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.03258407512537502 |
| T4.58 | MSRS · msrs · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.027612986446631228 |
| T4.58 | MSRS · msrs · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.03765495924471319 |
| T4.58 | MSRS · msrs · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 98 |
| T4.58 | MSRS · msrs · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.59 | MSRS · msrs · TG-ens-2 · TG-ens-1 · dists · E7 | delta | 0.009574385930080804 |
| T4.59 | MSRS · msrs · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | 0.007332853243059042 |
| T4.59 | MSRS · msrs · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 0.011735584465216617 |
| T4.59 | MSRS · msrs · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 98 |
| T4.59 | MSRS · msrs · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.60 | MSRS · msrs · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.9795918367346939 |
| T4.60 | MSRS · msrs · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.3267857142857142 |
| T4.60 | MSRS · msrs · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.6224489795918368 |
| T4.60 | MSRS · msrs · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 98 |
| T4.60 | MSRS · msrs · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.61 | MSRS · msrs · TG-ens-10 · TG-ens-1 · recall_person · E7 | delta | 0.055248618784530384 |
| T4.61 | MSRS · msrs · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_lo | 0.0 |
| T4.61 | MSRS · msrs · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_hi | 0.11276152213462697 |
| T4.61 | MSRS · msrs · TG-ens-10 · TG-ens-1 · recall_person · E7 | n_units | 75 |
| T4.61 | MSRS · msrs · TG-ens-10 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.62 | MSRS · msrs · TG-ens-10 · TG-ens-1 · pearson · E7 | delta | 0.057156075951743775 |
| T4.62 | MSRS · msrs · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_lo | 0.04845921891981201 |
| T4.62 | MSRS · msrs · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_hi | 0.0655383257761321 |
| T4.62 | MSRS · msrs · TG-ens-10 · TG-ens-1 · pearson · E7 | n_units | 98 |
| T4.62 | MSRS · msrs · TG-ens-10 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.63 | MSRS · msrs · TG-ens-10 · TG-ens-1 · dists · E7 | delta | 0.04502266402147254 |
| T4.63 | MSRS · msrs · TG-ens-10 · TG-ens-1 · dists · E7 | ci_lo | 0.04152287515450497 |
| T4.63 | MSRS · msrs · TG-ens-10 · TG-ens-1 · dists · E7 | ci_hi | 0.048257252756430176 |
| T4.63 | MSRS · msrs · TG-ens-10 · TG-ens-1 · dists · E7 | n_units | 98 |
| T4.63 | MSRS · msrs · TG-ens-10 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.64 | MSRS · msrs · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | delta | -1.3979591836734695 |
| T4.64 | MSRS · msrs · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.8061224489795917 |
| T4.64 | MSRS · msrs · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -1.030357142857144 |
| T4.64 | MSRS · msrs · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | n_units | 98 |
| T4.64 | MSRS · msrs · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.65 | MSRS · msrs · R2-10 · TG-ens-10 · recall_person · E7 | delta | 0.16022099447513813 |
| T4.65 | MSRS · msrs · R2-10 · TG-ens-10 · recall_person · E7 | ci_lo | 0.10365853658536585 |
| T4.65 | MSRS · msrs · R2-10 · TG-ens-10 · recall_person · E7 | ci_hi | 0.21875 |
| T4.65 | MSRS · msrs · R2-10 · TG-ens-10 · recall_person · E7 | n_units | 75 |
| T4.65 | MSRS · msrs · R2-10 · TG-ens-10 · recall_person · E7 | seeds | ens |
| T4.66 | MSRS · msrs · R2-10 · TG-ens-10 · pearson · E7 | delta | 0.034233133172575446 |
| T4.66 | MSRS · msrs · R2-10 · TG-ens-10 · pearson · E7 | ci_lo | 0.020363899020676493 |
| T4.66 | MSRS · msrs · R2-10 · TG-ens-10 · pearson · E7 | ci_hi | 0.04747234637014975 |
| T4.66 | MSRS · msrs · R2-10 · TG-ens-10 · pearson · E7 | n_units | 98 |
| T4.66 | MSRS · msrs · R2-10 · TG-ens-10 · pearson · E7 | seeds | ens |
| T4.67 | MSRS · msrs · R2-10 · TG-ens-10 · dists · E7 | delta | -0.0011815708510729732 |
| T4.67 | MSRS · msrs · R2-10 · TG-ens-10 · dists · E7 | ci_lo | -0.006101543319468595 |
| T4.67 | MSRS · msrs · R2-10 · TG-ens-10 · dists · E7 | ci_hi | 0.0036066677497357635 |
| T4.67 | MSRS · msrs · R2-10 · TG-ens-10 · dists · E7 | n_units | 98 |
| T4.67 | MSRS · msrs · R2-10 · TG-ens-10 · dists · E7 | seeds | ens |
| T4.68 | MSRS · msrs · R2-10 · TG-ens-10 · false_hot_per_img · E7 | delta | 0.42857142857142855 |
| T4.68 | MSRS · msrs · R2-10 · TG-ens-10 · false_hot_per_img · E7 | ci_lo | 0.04081632653061224 |
| T4.68 | MSRS · msrs · R2-10 · TG-ens-10 · false_hot_per_img · E7 | ci_hi | 0.836989795918366 |
| T4.68 | MSRS · msrs · R2-10 · TG-ens-10 · false_hot_per_img · E7 | n_units | 98 |
| T4.68 | MSRS · msrs · R2-10 · TG-ens-10 · false_hot_per_img · E7 | seeds | ens |
| T4.69 | MSRS · msrs · E5 · TG-ens-4 · recall_person · E5 | delta | 0.08839779005524862 |
| T4.69 | MSRS · msrs · E5 · TG-ens-4 · recall_person · E5 | ci_lo | 0.022468771577427656 |
| T4.69 | MSRS · msrs · E5 · TG-ens-4 · recall_person · E5 | ci_hi | 0.15591397849462366 |
| T4.69 | MSRS · msrs · E5 · TG-ens-4 · recall_person · E5 | n_units | 75 |
| T4.69 | MSRS · msrs · E5 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.70 | MSRS · msrs · E5 · TG-ens-4 · pearson · E5 | delta | 0.026432531694405834 |
| T4.70 | MSRS · msrs · E5 · TG-ens-4 · pearson · E5 | ci_lo | 0.01118053119650123 |
| T4.70 | MSRS · msrs · E5 · TG-ens-4 · pearson · E5 | ci_hi | 0.04045984948441656 |
| T4.70 | MSRS · msrs · E5 · TG-ens-4 · pearson · E5 | n_units | 98 |
| T4.70 | MSRS · msrs · E5 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.71 | MSRS · msrs · E5 · TG-ens-4 · dists · E5 | delta | 0.004096815172506839 |
| T4.71 | MSRS · msrs · E5 · TG-ens-4 · dists · E5 | ci_lo | -0.0009924189168579725 |
| T4.71 | MSRS · msrs · E5 · TG-ens-4 · dists · E5 | ci_hi | 0.009346321818171714 |
| T4.71 | MSRS · msrs · E5 · TG-ens-4 · dists · E5 | n_units | 98 |
| T4.71 | MSRS · msrs · E5 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.72 | MSRS · msrs · E5 · TG-ens-4 · false_hot_per_img · E5 | delta | 0.11224489795918367 |
| T4.72 | MSRS · msrs · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -0.35714285714285715 |
| T4.72 | MSRS · msrs · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | 0.6224489795918368 |
| T4.72 | MSRS · msrs · E5 · TG-ens-4 · false_hot_per_img · E5 | n_units | 98 |
| T4.72 | MSRS · msrs · E5 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.73 | MSRS · msrs · R2-K4 · TG-ens-4 · recall_person · E5 | delta | 0.143646408839779 |
| T4.73 | MSRS · msrs · R2-K4 · TG-ens-4 · recall_person · E5 | ci_lo | 0.07954545454545454 |
| T4.73 | MSRS · msrs · R2-K4 · TG-ens-4 · recall_person · E5 | ci_hi | 0.20666759776536311 |
| T4.73 | MSRS · msrs · R2-K4 · TG-ens-4 · recall_person · E5 | n_units | 75 |
| T4.73 | MSRS · msrs · R2-K4 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.74 | MSRS · msrs · R2-K4 · TG-ens-4 · pearson · E5 | delta | 0.037088723356620446 |
| T4.74 | MSRS · msrs · R2-K4 · TG-ens-4 · pearson · E5 | ci_lo | 0.022800687489391413 |
| T4.74 | MSRS · msrs · R2-K4 · TG-ens-4 · pearson · E5 | ci_hi | 0.05072944638661159 |
| T4.74 | MSRS · msrs · R2-K4 · TG-ens-4 · pearson · E5 | n_units | 98 |
| T4.74 | MSRS · msrs · R2-K4 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.75 | MSRS · msrs · R2-K4 · TG-ens-4 · dists · E5 | delta | 0.0017204138697410117 |
| T4.75 | MSRS · msrs · R2-K4 · TG-ens-4 · dists · E5 | ci_lo | -0.0024129964867416693 |
| T4.75 | MSRS · msrs · R2-K4 · TG-ens-4 · dists · E5 | ci_hi | 0.006093877508324018 |
| T4.75 | MSRS · msrs · R2-K4 · TG-ens-4 · dists · E5 | n_units | 98 |
| T4.75 | MSRS · msrs · R2-K4 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.76 | MSRS · msrs · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | delta | 0.3469387755102041 |
| T4.76 | MSRS · msrs · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -0.061224489795918366 |
| T4.76 | MSRS · msrs · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | 0.7857142857142857 |
| T4.76 | MSRS · msrs · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | n_units | 98 |
| T4.76 | MSRS · msrs · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.77 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · recall_person · E7 | delta | 0.06077348066298342 |
| T4.77 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · recall_person · E7 | ci_lo | 0.028897581556042787 |
| T4.77 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · recall_person · E7 | ci_hi | 0.09574627341062555 |
| T4.77 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · recall_person · E7 | n_units | 75 |
| T4.77 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · recall_person · E7 | seeds | ens |
| T4.78 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · pearson · E7 | delta | 0.039313484055213184 |
| T4.78 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · pearson · E7 | ci_lo | 0.03456590328744646 |
| T4.78 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · pearson · E7 | ci_hi | 0.04424501280881853 |
| T4.78 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · pearson · E7 | n_units | 98 |
| T4.78 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · pearson · E7 | seeds | ens |
| T4.79 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · dists · E7 | delta | 0.029313185385295322 |
| T4.79 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · dists · E7 | ci_lo | 0.025199119989969293 |
| T4.79 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · dists · E7 | ci_hi | 0.033321393342042455 |
| T4.79 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · dists · E7 | n_units | 98 |
| T4.79 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · dists · E7 | seeds | ens |
| T4.80 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · false_hot_per_img · E7 | delta | -1.1428571428571428 |
| T4.80 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · false_hot_per_img · E7 | ci_lo | -1.530612244897959 |
| T4.80 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · false_hot_per_img · E7 | ci_hi | -0.7448979591836735 |
| T4.80 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · false_hot_per_img · E7 | n_units | 98 |
| T4.80 | MSRS · msrs · Bp-ens-10 · Bp-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.81 | MSRS · msrs · R2-4 · TG-ens-4 · recall_person · E7 | delta | 0.143646408839779 |
| T4.81 | MSRS · msrs · R2-4 · TG-ens-4 · recall_person · E7 | ci_lo | 0.07954545454545454 |
| T4.81 | MSRS · msrs · R2-4 · TG-ens-4 · recall_person · E7 | ci_hi | 0.20666759776536311 |
| T4.81 | MSRS · msrs · R2-4 · TG-ens-4 · recall_person · E7 | n_units | 75 |
| T4.81 | MSRS · msrs · R2-4 · TG-ens-4 · recall_person · E7 | seeds | ens |
| T4.82 | MSRS · msrs · R2-4 · TG-ens-4 · pearson · E7 | delta | 0.037088723356620446 |
| T4.82 | MSRS · msrs · R2-4 · TG-ens-4 · pearson · E7 | ci_lo | 0.022800687489391413 |
| T4.82 | MSRS · msrs · R2-4 · TG-ens-4 · pearson · E7 | ci_hi | 0.05072944638661159 |
| T4.82 | MSRS · msrs · R2-4 · TG-ens-4 · pearson · E7 | n_units | 98 |
| T4.82 | MSRS · msrs · R2-4 · TG-ens-4 · pearson · E7 | seeds | ens |
| T4.83 | MSRS · msrs · R2-4 · TG-ens-4 · dists · E7 | delta | 0.0017204138697410117 |
| T4.83 | MSRS · msrs · R2-4 · TG-ens-4 · dists · E7 | ci_lo | -0.0024129964867416693 |
| T4.83 | MSRS · msrs · R2-4 · TG-ens-4 · dists · E7 | ci_hi | 0.006093877508324018 |
| T4.83 | MSRS · msrs · R2-4 · TG-ens-4 · dists · E7 | n_units | 98 |
| T4.83 | MSRS · msrs · R2-4 · TG-ens-4 · dists · E7 | seeds | ens |
| T4.84 | MSRS · msrs · R2-4 · TG-ens-4 · false_hot_per_img · E7 | delta | 0.3469387755102041 |
| T4.84 | MSRS · msrs · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_lo | -0.061224489795918366 |
| T4.84 | MSRS · msrs · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_hi | 0.7857142857142857 |
| T4.84 | MSRS · msrs · R2-4 · TG-ens-4 · false_hot_per_img · E7 | n_units | 98 |
| T4.84 | MSRS · msrs · R2-4 · TG-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.85 | MSRS · msrs · R2-4 · Bp-ens-4 · recall_person · E7 | delta | 0.06077348066298342 |
| T4.85 | MSRS · msrs · R2-4 · Bp-ens-4 · recall_person · E7 | ci_lo | 0.0 |
| T4.85 | MSRS · msrs · R2-4 · Bp-ens-4 · recall_person · E7 | ci_hi | 0.12 |
| T4.85 | MSRS · msrs · R2-4 · Bp-ens-4 · recall_person · E7 | n_units | 75 |
| T4.85 | MSRS · msrs · R2-4 · Bp-ens-4 · recall_person · E7 | seeds | ens |
| T4.86 | MSRS · msrs · R2-4 · Bp-ens-4 · pearson · E7 | delta | 0.13382429159831297 |
| T4.86 | MSRS · msrs · R2-4 · Bp-ens-4 · pearson · E7 | ci_lo | 0.11660980386313205 |
| T4.86 | MSRS · msrs · R2-4 · Bp-ens-4 · pearson · E7 | ci_hi | 0.15169380036821498 |
| T4.86 | MSRS · msrs · R2-4 · Bp-ens-4 · pearson · E7 | n_units | 98 |
| T4.86 | MSRS · msrs · R2-4 · Bp-ens-4 · pearson · E7 | seeds | ens |
| T4.87 | MSRS · msrs · R2-4 · Bp-ens-4 · dists · E7 | delta | 0.0003345097814287458 |
| T4.87 | MSRS · msrs · R2-4 · Bp-ens-4 · dists · E7 | ci_lo | -0.0037390651903590377 |
| T4.87 | MSRS · msrs · R2-4 · Bp-ens-4 · dists · E7 | ci_hi | 0.00433188958131537 |
| T4.87 | MSRS · msrs · R2-4 · Bp-ens-4 · dists · E7 | n_units | 98 |
| T4.87 | MSRS · msrs · R2-4 · Bp-ens-4 · dists · E7 | seeds | ens |
| T4.88 | MSRS · msrs · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | delta | -1.9081632653061225 |
| T4.88 | MSRS · msrs · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_lo | -2.489795918367347 |
| T4.88 | MSRS · msrs · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_hi | -1.3265306122448979 |
| T4.88 | MSRS · msrs · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | n_units | 98 |
| T4.88 | MSRS · msrs · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.89 | MSRS · msrs · R2-2 · Bp-ens-2 · recall_person · E7 | delta | 0.06077348066298342 |
| T4.89 | MSRS · msrs · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | 0.010523574561403508 |
| T4.89 | MSRS · msrs · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.11173184357541899 |
| T4.89 | MSRS · msrs · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 75 |
| T4.89 | MSRS · msrs · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.90 | MSRS · msrs · R2-2 · Bp-ens-2 · pearson · E7 | delta | 0.1353768294590552 |
| T4.90 | MSRS · msrs · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | 0.11794186781959705 |
| T4.90 | MSRS · msrs · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | 0.1533482375487679 |
| T4.90 | MSRS · msrs · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 98 |
| T4.90 | MSRS · msrs · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.91 | MSRS · msrs · R2-2 · Bp-ens-2 · dists · E7 | delta | -0.00172666140965053 |
| T4.91 | MSRS · msrs · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | -0.005897265383783652 |
| T4.91 | MSRS · msrs · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | 0.0025380523533237204 |
| T4.91 | MSRS · msrs · R2-2 · Bp-ens-2 · dists · E7 | n_units | 98 |
| T4.91 | MSRS · msrs · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.92 | MSRS · msrs · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | -1.7755102040816326 |
| T4.92 | MSRS · msrs · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -2.295918367346939 |
| T4.92 | MSRS · msrs · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -1.2551020408163265 |
| T4.92 | MSRS · msrs · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 98 |
| T4.92 | MSRS · msrs · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.93 | MSRS · msrs · R2-2 · TG-ens-2 · recall_person · E7 | delta | 0.14917127071823205 |
| T4.93 | MSRS · msrs · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | 0.09288355310049894 |
| T4.93 | MSRS · msrs · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | 0.20604244046318543 |
| T4.93 | MSRS · msrs · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 75 |
| T4.93 | MSRS · msrs · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.94 | MSRS · msrs · R2-2 · TG-ens-2 · pearson · E7 | delta | 0.0431399123205814 |
| T4.94 | MSRS · msrs · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | 0.028547478207415655 |
| T4.94 | MSRS · msrs · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | 0.05748422349419966 |
| T4.94 | MSRS · msrs · R2-2 · TG-ens-2 · pearson · E7 | n_units | 98 |
| T4.94 | MSRS · msrs · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.95 | MSRS · msrs · R2-2 · TG-ens-2 · dists · E7 | delta | 0.0062933326983938415 |
| T4.95 | MSRS · msrs · R2-2 · TG-ens-2 · dists · E7 | ci_lo | 0.0022596500966013695 |
| T4.95 | MSRS · msrs · R2-2 · TG-ens-2 · dists · E7 | ci_hi | 0.010367240452644776 |
| T4.95 | MSRS · msrs · R2-2 · TG-ens-2 · dists · E7 | n_units | 98 |
| T4.95 | MSRS · msrs · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.96 | MSRS · msrs · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | 0.5 |
| T4.96 | MSRS · msrs · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | 0.07142857142857142 |
| T4.96 | MSRS · msrs · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | 0.9591836734693877 |
| T4.96 | MSRS · msrs · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 98 |
| T4.96 | MSRS · msrs · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.97 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · recall_person · E7 | delta | 0.1461187214611872 |
| T4.97 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | 0.05999769585253456 |
| T4.97 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | 0.23333700440528632 |
| T4.97 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 105 |
| T4.97 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.98 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · pearson · E7 | delta | 0.2283843560388369 |
| T4.98 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | 0.2020299105045122 |
| T4.98 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | 0.25534680200550547 |
| T4.98 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · pearson · E7 | n_units | 175 |
| T4.98 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.99 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · dists · E7 | delta | -0.01664618866784232 |
| T4.99 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · dists · E7 | ci_lo | -0.019016190699168614 |
| T4.99 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · dists · E7 | ci_hi | -0.014386783846787047 |
| T4.99 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · dists · E7 | n_units | 175 |
| T4.99 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.100 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.0703125 |
| T4.100 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.5078125 |
| T4.100 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -0.6248046875000011 |
| T4.100 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.100 | FMB-ALL · TG10 · fmb · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.101 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · recall_person · E7 | delta | -0.0410958904109589 |
| T4.101 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.08403454302074813 |
| T4.101 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.0 |
| T4.101 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 105 |
| T4.101 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.102 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · pearson · E7 | delta | -0.09961616550437524 |
| T4.102 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | -0.11823587384672747 |
| T4.102 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | -0.08075044529826239 |
| T4.102 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 175 |
| T4.102 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.103 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · dists · E7 | delta | -0.0017759394645690918 |
| T4.103 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.004775516484464918 |
| T4.103 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | 0.0011846779073987686 |
| T4.103 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · dists · E7 | n_units | 175 |
| T4.103 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.104 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | 0.5390625 |
| T4.104 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | 0.0390625 |
| T4.104 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | 1.0546875 |
| T4.104 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.104 | FMB-ALL · TG10 · fmb · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.105 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · recall_person · E5 | delta | -0.0410958904109589 |
| T4.105 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · recall_person · E5 | ci_lo | -0.08962264150943396 |
| T4.105 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · recall_person · E5 | ci_hi | 0.008302256771188943 |
| T4.105 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · recall_person · E5 | n_units | 105 |
| T4.105 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · recall_person · E5 | seeds | ens |
| T4.106 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · pearson · E5 | delta | 0.0005259070694949003 |
| T4.106 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · pearson · E5 | ci_lo | -0.015658932716410896 |
| T4.106 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · pearson · E5 | ci_hi | 0.014685823384764903 |
| T4.106 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · pearson · E5 | n_units | 175 |
| T4.106 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · pearson · E5 | seeds | ens |
| T4.107 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · dists · E5 | delta | 0.007789005892617362 |
| T4.107 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · dists · E5 | ci_lo | 0.0061637594955308095 |
| T4.107 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · dists · E5 | ci_hi | 0.00927865251473018 |
| T4.107 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · dists · E5 | n_units | 175 |
| T4.107 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · dists · E5 | seeds | ens |
| T4.108 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · false_hot_per_img · E5 | delta | -0.234375 |
| T4.108 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · false_hot_per_img · E5 | ci_lo | -0.5548828125 |
| T4.108 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · false_hot_per_img · E5 | ci_hi | 0.09394531249999893 |
| T4.108 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · false_hot_per_img · E5 | n_units | 128 |
| T4.108 | FMB-ALL · TG10 · fmb · E5 · R2-K4 · false_hot_per_img · E5 | seeds | ens |
| T4.109 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · recall_person · E7 | delta | 0.0410958904109589 |
| T4.109 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · recall_person · E7 | ci_lo | 0.008509736747205194 |
| T4.109 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.0784313725490196 |
| T4.109 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · recall_person · E7 | n_units | 105 |
| T4.109 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.110 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · pearson · E7 | delta | 0.011538373017388151 |
| T4.110 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.007816541478729705 |
| T4.110 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.016030174082699317 |
| T4.110 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · pearson · E7 | n_units | 175 |
| T4.110 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.111 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · dists · E7 | delta | 0.004491662297930036 |
| T4.111 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · dists · E7 | ci_lo | 0.0031437414799417767 |
| T4.111 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · dists · E7 | ci_hi | 0.00572082655770438 |
| T4.111 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · dists · E7 | n_units | 175 |
| T4.111 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.112 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.375 |
| T4.112 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.65625 |
| T4.112 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.09375 |
| T4.112 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.112 | FMB-ALL · TG10 · fmb · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.113 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · recall_person · E7 | delta | 0.0273972602739726 |
| T4.113 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · recall_person · E7 | ci_lo | -0.004906315318005374 |
| T4.113 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · recall_person · E7 | ci_hi | 0.06465570852633384 |
| T4.113 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · recall_person · E7 | n_units | 105 |
| T4.113 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · recall_person · E7 | seeds | ens |
| T4.114 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · pearson · E7 | delta | 0.01330810466361885 |
| T4.114 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · pearson · E7 | ci_lo | 0.008493053107129308 |
| T4.114 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · pearson · E7 | ci_hi | 0.017911599212571443 |
| T4.114 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · pearson · E7 | n_units | 175 |
| T4.114 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · pearson · E7 | seeds | ens |
| T4.115 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · dists · E7 | delta | 0.008545691626412527 |
| T4.115 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · dists · E7 | ci_lo | 0.006835542815072196 |
| T4.115 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · dists · E7 | ci_hi | 0.01022003757102149 |
| T4.115 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · dists · E7 | n_units | 175 |
| T4.115 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · dists · E7 | seeds | ens |
| T4.116 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · false_hot_per_img · E7 | delta | -0.8828125 |
| T4.116 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · false_hot_per_img · E7 | ci_lo | -1.1484375 |
| T4.116 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.625 |
| T4.116 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.116 | FMB-ALL · TG10 · fmb · R2-4 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.117 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.0502283105022831 |
| T4.117 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | 0.004924314888325601 |
| T4.117 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.09417463406379556 |
| T4.117 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 105 |
| T4.117 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.118 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.013808065088831263 |
| T4.118 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.009993047920851435 |
| T4.118 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.01761856889349564 |
| T4.118 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 175 |
| T4.118 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.119 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · dists · E7 | delta | 0.00016860621316092356 |
| T4.119 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | -0.0010709304213523865 |
| T4.119 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 0.001348413688795905 |
| T4.119 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 175 |
| T4.119 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.120 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.671875 |
| T4.120 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -0.9845703125 |
| T4.120 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.3515625 |
| T4.120 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.120 | FMB-ALL · TG10 · fmb · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.121 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · recall_person · E7 | delta | 0.0502283105022831 |
| T4.121 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_lo | 0.0 |
| T4.121 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_hi | 0.09617616033755262 |
| T4.121 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · recall_person · E7 | n_units | 105 |
| T4.121 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.122 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · pearson · E7 | delta | 0.02440948461697814 |
| T4.122 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_lo | 0.018857872378675936 |
| T4.122 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_hi | 0.030072484768521937 |
| T4.122 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · pearson · E7 | n_units | 175 |
| T4.122 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.123 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · dists · E7 | delta | 0.009808101654052735 |
| T4.123 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · dists · E7 | ci_lo | 0.007582521063940866 |
| T4.123 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · dists · E7 | ci_hi | 0.012010650839124403 |
| T4.123 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · dists · E7 | n_units | 175 |
| T4.123 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.124 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | delta | -1.609375 |
| T4.124 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.9765625 |
| T4.124 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -1.25 |
| T4.124 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.124 | FMB-ALL · TG10 · fmb · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.125 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · recall_person · E5 | delta | 0.1095890410958904 |
| T4.125 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · recall_person · E5 | ci_lo | 0.018770688648017137 |
| T4.125 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · recall_person · E5 | ci_hi | 0.20087489287026078 |
| T4.125 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · recall_person · E5 | n_units | 105 |
| T4.125 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.126 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · pearson · E5 | delta | 0.2356633804080425 |
| T4.126 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · pearson · E5 | ci_lo | 0.20653134700567086 |
| T4.126 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · pearson · E5 | ci_hi | 0.26516944286624305 |
| T4.126 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · pearson · E5 | n_units | 175 |
| T4.126 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.127 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · dists · E5 | delta | -0.004441581112997872 |
| T4.127 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · dists · E5 | ci_lo | -0.007531506163733347 |
| T4.127 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · dists · E5 | ci_hi | -0.001366290024348668 |
| T4.127 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · dists · E5 | n_units | 175 |
| T4.127 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.128 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · false_hot_per_img · E5 | delta | -1.671875 |
| T4.128 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -2.2658203125 |
| T4.128 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -1.109375 |
| T4.128 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · false_hot_per_img · E5 | n_units | 128 |
| T4.128 | FMB-ALL · TG10 · fmb · E5 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.129 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · recall_person · E5 | delta | 0.1506849315068493 |
| T4.129 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · recall_person · E5 | ci_lo | 0.06578792933036817 |
| T4.129 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · recall_person · E5 | ci_hi | 0.2318181818181818 |
| T4.129 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · recall_person · E5 | n_units | 105 |
| T4.129 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.130 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · pearson · E5 | delta | 0.23513747333854765 |
| T4.130 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · pearson · E5 | ci_lo | 0.20749410621678685 |
| T4.130 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · pearson · E5 | ci_hi | 0.2624636272327677 |
| T4.130 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · pearson · E5 | n_units | 175 |
| T4.130 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.131 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · dists · E5 | delta | -0.012230587005615235 |
| T4.131 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · dists · E5 | ci_lo | -0.014635215691157749 |
| T4.131 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · dists · E5 | ci_hi | -0.009874414128916606 |
| T4.131 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · dists · E5 | n_units | 175 |
| T4.131 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.132 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | delta | -1.4375 |
| T4.132 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -1.875 |
| T4.132 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -1.007617187500001 |
| T4.132 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | n_units | 128 |
| T4.132 | FMB-ALL · TG10 · fmb · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.133 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · recall_person · E7 | delta | 0.1506849315068493 |
| T4.133 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · recall_person · E7 | ci_lo | 0.06578792933036817 |
| T4.133 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · recall_person · E7 | ci_hi | 0.2318181818181818 |
| T4.133 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · recall_person · E7 | n_units | 105 |
| T4.133 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · recall_person · E7 | seeds | ens |
| T4.134 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · pearson · E7 | delta | 0.23513747333854765 |
| T4.134 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · pearson · E7 | ci_lo | 0.20749410621678685 |
| T4.134 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · pearson · E7 | ci_hi | 0.2624636272327677 |
| T4.134 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · pearson · E7 | n_units | 175 |
| T4.134 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · pearson · E7 | seeds | ens |
| T4.135 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · dists · E7 | delta | -0.012230587005615235 |
| T4.135 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · dists · E7 | ci_lo | -0.014635215691157749 |
| T4.135 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · dists · E7 | ci_hi | -0.009874414128916606 |
| T4.135 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · dists · E7 | n_units | 175 |
| T4.135 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · dists · E7 | seeds | ens |
| T4.136 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · false_hot_per_img · E7 | delta | -1.4375 |
| T4.136 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_lo | -1.875 |
| T4.136 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_hi | -1.007617187500001 |
| T4.136 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · false_hot_per_img · E7 | n_units | 128 |
| T4.136 | FMB-ALL · TG10 · fmb · R2-4 · TG-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.137 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · recall_person · E7 | delta | -0.0182648401826484 |
| T4.137 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · recall_person · E7 | ci_lo | -0.06880733944954129 |
| T4.137 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · recall_person · E7 | ci_hi | 0.03333333333333333 |
| T4.137 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · recall_person · E7 | n_units | 105 |
| T4.137 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · recall_person · E7 | seeds | ens |
| T4.138 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · pearson · E7 | delta | -0.08543980873808987 |
| T4.138 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · pearson · E7 | ci_lo | -0.10252270964199522 |
| T4.138 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · pearson · E7 | ci_hi | -0.0678933417821798 |
| T4.138 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · pearson · E7 | n_units | 175 |
| T4.138 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · pearson · E7 | seeds | ens |
| T4.139 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · dists · E7 | delta | 0.0031118318012782506 |
| T4.139 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · dists · E7 | ci_lo | 0.00017390788452965875 |
| T4.139 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · dists · E7 | ci_hi | 0.005749703475407191 |
| T4.139 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · dists · E7 | n_units | 175 |
| T4.139 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · dists · E7 | seeds | ens |
| T4.140 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | delta | -0.1640625 |
| T4.140 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_lo | -0.5859375 |
| T4.140 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_hi | 0.25019531249999893 |
| T4.140 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | n_units | 128 |
| T4.140 | FMB-ALL · TG10 · fmb · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.141 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · recall_person · E7 | delta | 0.0 |
| T4.141 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.04804020148624837 |
| T4.141 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.0514043760779752 |
| T4.141 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 105 |
| T4.141 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.142 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · pearson · E7 | delta | -0.08807779248698708 |
| T4.142 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | -0.10493907640253063 |
| T4.142 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | -0.0708524604795199 |
| T4.142 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 175 |
| T4.142 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.143 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · dists · E7 | delta | 0.0027157228333609443 |
| T4.143 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | -0.000305596547467368 |
| T4.143 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | 0.0054062089238848 |
| T4.143 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · dists · E7 | n_units | 175 |
| T4.143 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.144 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | 0.1640625 |
| T4.144 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -0.296875 |
| T4.144 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | 0.6328125 |
| T4.144 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.144 | FMB-ALL · TG10 · fmb · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.145 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · recall_person · E7 | delta | 0.1872146118721461 |
| T4.145 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | 0.10696730020068469 |
| T4.145 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | 0.26501007109004737 |
| T4.145 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 105 |
| T4.145 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.146 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · pearson · E7 | delta | 0.23992272905622503 |
| T4.146 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | 0.2121867901216268 |
| T4.146 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | 0.2667230397172307 |
| T4.146 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · pearson · E7 | n_units | 175 |
| T4.146 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.147 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · dists · E7 | delta | -0.012154526369912284 |
| T4.147 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · dists · E7 | ci_lo | -0.014585077072892869 |
| T4.147 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · dists · E7 | ci_hi | -0.009770735417093552 |
| T4.147 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · dists · E7 | n_units | 175 |
| T4.147 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.148 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.4453125 |
| T4.148 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.859375 |
| T4.148 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -1.0234375 |
| T4.148 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.148 | FMB-ALL · TG10 · fmb · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.149 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · recall_person · E7 | delta | 0.15135135135135136 |
| T4.149 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | 0.05945945945945946 |
| T4.149 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | 0.24876269035532977 |
| T4.149 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 87 |
| T4.149 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.150 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · pearson · E7 | delta | 0.23936440975996037 |
| T4.150 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | 0.2088013027250336 |
| T4.150 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | 0.26918301197360744 |
| T4.150 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · pearson · E7 | n_units | 146 |
| T4.150 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.151 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · dists · E7 | delta | -0.015020821192493178 |
| T4.151 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · dists · E7 | ci_lo | -0.017454784047113706 |
| T4.151 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · dists · E7 | ci_hi | -0.012632484478901512 |
| T4.151 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · dists · E7 | n_units | 146 |
| T4.151 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.152 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.2574257425742574 |
| T4.152 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.7725247524752474 |
| T4.152 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -0.7522277227722786 |
| T4.152 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.152 | FMB-ZS · TG10 · fmb_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.153 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | delta | -0.04864864864864865 |
| T4.153 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.09497206703910614 |
| T4.153 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | -0.00517744161220613 |
| T4.153 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 87 |
| T4.153 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.154 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · pearson · E7 | delta | -0.11268197469597474 |
| T4.154 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | -0.13378028302002998 |
| T4.154 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | -0.09218090348959249 |
| T4.154 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 146 |
| T4.154 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.155 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · dists · E7 | delta | -0.0005289018154144287 |
| T4.155 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.003945883598229657 |
| T4.155 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | 0.0028604980303000085 |
| T4.155 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · dists · E7 | n_units | 146 |
| T4.155 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.156 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | 0.5148514851485149 |
| T4.156 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -0.07945544554455444 |
| T4.156 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | 1.0891089108910892 |
| T4.156 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.156 | FMB-ZS · TG10 · fmb_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.157 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · recall_person · E5 | delta | -0.03783783783783784 |
| T4.157 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · recall_person · E5 | ci_lo | -0.09497276536312849 |
| T4.157 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · recall_person · E5 | ci_hi | 0.016485793212312538 |
| T4.157 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · recall_person · E5 | n_units | 87 |
| T4.157 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · recall_person · E5 | seeds | ens |
| T4.158 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · pearson · E5 | delta | -0.0009593737973809832 |
| T4.158 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · pearson · E5 | ci_lo | -0.019057274600270714 |
| T4.158 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · pearson · E5 | ci_hi | 0.01494566891495222 |
| T4.158 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · pearson · E5 | n_units | 146 |
| T4.158 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · pearson · E5 | seeds | ens |
| T4.159 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · dists · E5 | delta | 0.007134905008420552 |
| T4.159 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · dists · E5 | ci_lo | 0.005394359953599433 |
| T4.159 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · dists · E5 | ci_hi | 0.008924476557398494 |
| T4.159 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · dists · E5 | n_units | 146 |
| T4.159 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · dists · E5 | seeds | ens |
| T4.160 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · false_hot_per_img · E5 | delta | -0.25742574257425743 |
| T4.160 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · false_hot_per_img · E5 | ci_lo | -0.6336633663366337 |
| T4.160 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · false_hot_per_img · E5 | ci_hi | 0.1487623762376224 |
| T4.160 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · false_hot_per_img · E5 | n_units | 101 |
| T4.160 | FMB-ZS · TG10 · fmb_ZS · E5 · R2-K4 · false_hot_per_img · E5 | seeds | ens |
| T4.161 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · recall_person · E7 | delta | 0.04864864864864865 |
| T4.161 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · recall_person · E7 | ci_lo | 0.010048994974874373 |
| T4.161 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.0913978494623656 |
| T4.161 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · recall_person · E7 | n_units | 87 |
| T4.161 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.162 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · pearson · E7 | delta | 0.011755799569356832 |
| T4.162 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.007059886844163017 |
| T4.162 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.01733718435759908 |
| T4.162 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · pearson · E7 | n_units | 146 |
| T4.162 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.163 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · dists · E7 | delta | 0.004286334939198951 |
| T4.163 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · dists · E7 | ci_lo | 0.002762804915235467 |
| T4.163 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · dists · E7 | ci_hi | 0.005693728905426312 |
| T4.163 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · dists · E7 | n_units | 146 |
| T4.163 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.164 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.3069306930693069 |
| T4.164 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.6339108910891089 |
| T4.164 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | 0.0 |
| T4.164 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.164 | FMB-ZS · TG10 · fmb_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.165 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · recall_person · E7 | delta | 0.032432432432432434 |
| T4.165 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · recall_person · E7 | ci_lo | -0.01020408163265306 |
| T4.165 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · recall_person · E7 | ci_hi | 0.07429027355623098 |
| T4.165 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · recall_person · E7 | n_units | 87 |
| T4.165 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · recall_person · E7 | seeds | ens |
| T4.166 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · pearson · E7 | delta | 0.012793956962094812 |
| T4.166 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · pearson · E7 | ci_lo | 0.00745392762959502 |
| T4.166 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · pearson · E7 | ci_hi | 0.018164004238187023 |
| T4.166 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · pearson · E7 | n_units | 146 |
| T4.166 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · pearson · E7 | seeds | ens |
| T4.167 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · dists · E7 | delta | 0.007820036721556154 |
| T4.167 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · dists · E7 | ci_lo | 0.005821026933111557 |
| T4.167 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · dists · E7 | ci_hi | 0.009651067852973937 |
| T4.167 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · dists · E7 | n_units | 146 |
| T4.167 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · dists · E7 | seeds | ens |
| T4.168 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | delta | -0.8415841584158416 |
| T4.168 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | ci_lo | -1.1485148514851484 |
| T4.168 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.5346534653465347 |
| T4.168 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.168 | FMB-ZS · TG10 · fmb_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.169 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.05405405405405406 |
| T4.169 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | 0.005648924014473433 |
| T4.169 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.1027065637065637 |
| T4.169 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 87 |
| T4.169 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.170 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.012695950683683867 |
| T4.170 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.008236799085519836 |
| T4.170 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.017032476117920355 |
| T4.170 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 146 |
| T4.170 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.171 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | delta | 0.0001608096573450794 |
| T4.171 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | -0.001260295224516359 |
| T4.171 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 0.0014476108428550084 |
| T4.171 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 146 |
| T4.171 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.172 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.7425742574257426 |
| T4.172 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.1487623762376236 |
| T4.172 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.3564356435643564 |
| T4.172 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.172 | FMB-ZS · TG10 · fmb_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.173 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | delta | 0.05405405405405406 |
| T4.173 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_lo | -0.0053483123454660456 |
| T4.173 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_hi | 0.10990528808208358 |
| T4.173 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | n_units | 87 |
| T4.173 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.174 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | delta | 0.021923831949157372 |
| T4.174 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_lo | 0.015327762075538414 |
| T4.174 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_hi | 0.02807460380512035 |
| T4.174 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | n_units | 146 |
| T4.174 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.175 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | delta | 0.009423907488992769 |
| T4.175 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | ci_lo | 0.006848104849253615 |
| T4.175 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | ci_hi | 0.011741209693559225 |
| T4.175 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | n_units | 146 |
| T4.175 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.176 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | delta | -1.7623762376237624 |
| T4.176 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -2.227722772277228 |
| T4.176 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -1.3267326732673268 |
| T4.176 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.176 | FMB-ZS · TG10 · fmb_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.177 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · recall_person · E5 | delta | 0.11891891891891893 |
| T4.177 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · recall_person · E5 | ci_lo | 0.02060644848820314 |
| T4.177 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · recall_person · E5 | ci_hi | 0.2270457957957957 |
| T4.177 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · recall_person · E5 | n_units | 87 |
| T4.177 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.178 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · pearson · E5 | delta | 0.24501995202757784 |
| T4.178 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · pearson · E5 | ci_lo | 0.21275485402573857 |
| T4.178 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · pearson · E5 | ci_hi | 0.2784746454099408 |
| T4.178 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · pearson · E5 | n_units | 146 |
| T4.178 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.179 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · dists · E5 | delta | -0.003770205256057112 |
| T4.179 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · dists · E5 | ci_lo | -0.007207468182665028 |
| T4.179 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · dists · E5 | ci_hi | -0.00031986238613520977 |
| T4.179 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · dists · E5 | n_units | 146 |
| T4.179 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.180 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | delta | -1.7821782178217822 |
| T4.180 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -2.4554455445544554 |
| T4.180 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -1.1185643564356451 |
| T4.180 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | n_units | 101 |
| T4.180 | FMB-ZS · TG10 · fmb_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.181 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | delta | 0.15675675675675677 |
| T4.181 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | ci_lo | 0.06877401837928153 |
| T4.181 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | ci_hi | 0.25425890695261144 |
| T4.181 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | n_units | 87 |
| T4.181 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.182 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · pearson · E5 | delta | 0.24597932582495888 |
| T4.182 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · pearson · E5 | ci_lo | 0.21600561286937436 |
| T4.182 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · pearson · E5 | ci_hi | 0.27509331768962214 |
| T4.182 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · pearson · E5 | n_units | 146 |
| T4.182 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.183 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · dists · E5 | delta | -0.010905110264477665 |
| T4.183 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · dists · E5 | ci_lo | -0.013530877742865315 |
| T4.183 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · dists · E5 | ci_hi | -0.008382828145811004 |
| T4.183 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · dists · E5 | n_units | 146 |
| T4.183 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.184 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | delta | -1.5247524752475248 |
| T4.184 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -2.0495049504950495 |
| T4.184 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -1.0297029702970297 |
| T4.184 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | n_units | 101 |
| T4.184 | FMB-ZS · TG10 · fmb_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.185 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · recall_person · E7 | delta | 0.15675675675675677 |
| T4.185 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · recall_person · E7 | ci_lo | 0.06877401837928153 |
| T4.185 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · recall_person · E7 | ci_hi | 0.25425890695261144 |
| T4.185 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · recall_person · E7 | n_units | 87 |
| T4.185 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · recall_person · E7 | seeds | ens |
| T4.186 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · pearson · E7 | delta | 0.24597932582495888 |
| T4.186 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · pearson · E7 | ci_lo | 0.21600561286937436 |
| T4.186 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · pearson · E7 | ci_hi | 0.27509331768962214 |
| T4.186 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · pearson · E7 | n_units | 146 |
| T4.186 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · pearson · E7 | seeds | ens |
| T4.187 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · dists · E7 | delta | -0.010905110264477665 |
| T4.187 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · dists · E7 | ci_lo | -0.013530877742865315 |
| T4.187 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · dists · E7 | ci_hi | -0.008382828145811004 |
| T4.187 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · dists · E7 | n_units | 146 |
| T4.187 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · dists · E7 | seeds | ens |
| T4.188 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | delta | -1.5247524752475248 |
| T4.188 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_lo | -2.0495049504950495 |
| T4.188 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_hi | -1.0297029702970297 |
| T4.188 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | n_units | 101 |
| T4.188 | FMB-ZS · TG10 · fmb_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.189 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | delta | -0.021621621621621623 |
| T4.189 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | ci_lo | -0.07853403141361257 |
| T4.189 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | ci_hi | 0.03637077582103756 |
| T4.189 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | n_units | 87 |
| T4.189 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | seeds | ens |
| T4.190 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · pearson · E7 | delta | -0.09821127508646706 |
| T4.190 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · pearson · E7 | ci_lo | -0.11771600443109599 |
| T4.190 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · pearson · E7 | ci_hi | -0.07957232829421879 |
| T4.190 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · pearson · E7 | n_units | 146 |
| T4.190 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · pearson · E7 | seeds | ens |
| T4.191 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · dists · E7 | delta | 0.00434294098044095 |
| T4.191 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · dists · E7 | ci_lo | 0.0009383275492550576 |
| T4.191 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · dists · E7 | ci_hi | 0.007574266756642354 |
| T4.191 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · dists · E7 | n_units | 146 |
| T4.191 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · dists · E7 | seeds | ens |
| T4.192 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | delta | -0.10891089108910891 |
| T4.192 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_lo | -0.6141089108910891 |
| T4.192 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_hi | 0.36633663366336633 |
| T4.192 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | n_units | 101 |
| T4.192 | FMB-ZS · TG10 · fmb_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.193 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | delta | 0.0 |
| T4.193 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.05291005291005291 |
| T4.193 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.05465063974410232 |
| T4.193 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 87 |
| T4.193 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.194 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · pearson · E7 | delta | -0.1009261751266179 |
| T4.194 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | -0.12022836969877354 |
| T4.194 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | -0.08275835050444202 |
| T4.194 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 146 |
| T4.194 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.195 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · dists · E7 | delta | 0.0037574331237845227 |
| T4.195 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | 0.00035964662898076724 |
| T4.195 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | 0.006906772986666796 |
| T4.195 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · dists · E7 | n_units | 146 |
| T4.195 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.196 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | 0.2079207920792079 |
| T4.196 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -0.3564356435643564 |
| T4.196 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | 0.7326732673267327 |
| T4.196 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.196 | FMB-ZS · TG10 · fmb_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.197 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · recall_person · E7 | delta | 0.2 |
| T4.197 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | 0.11578491025250989 |
| T4.197 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | 0.28888888888888886 |
| T4.197 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 87 |
| T4.197 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.198 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · pearson · E7 | delta | 0.25112020932931717 |
| T4.198 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | 0.22095207289944196 |
| T4.198 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | 0.2809140674917603 |
| T4.198 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · pearson · E7 | n_units | 146 |
| T4.198 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.199 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · dists · E7 | delta | -0.010734486253294226 |
| T4.199 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · dists · E7 | ci_lo | -0.013366264400825108 |
| T4.199 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · dists · E7 | ci_hi | -0.008186787785324334 |
| T4.199 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · dists · E7 | n_units | 146 |
| T4.199 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.200 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.5643564356435644 |
| T4.200 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -2.0495049504950495 |
| T4.200 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -1.0891089108910892 |
| T4.200 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.200 | FMB-ZS · TG10 · fmb_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.201 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · recall_person · E7 | delta | 0.1050228310502283 |
| T4.201 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | 0.023696682464454975 |
| T4.201 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | 0.18026496185026225 |
| T4.201 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 105 |
| T4.201 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.202 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · pearson · E7 | delta | 0.039786801135288576 |
| T4.202 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | 0.02120041125643921 |
| T4.202 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | 0.05999108315278271 |
| T4.202 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · pearson · E7 | n_units | 175 |
| T4.202 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.203 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · dists · E7 | delta | -0.013637661593300956 |
| T4.203 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · dists · E7 | ci_lo | -0.017927798901285444 |
| T4.203 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · dists · E7 | ci_hi | -0.009033128006117686 |
| T4.203 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · dists · E7 | n_units | 175 |
| T4.203 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.204 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | -0.8984375 |
| T4.204 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.25 |
| T4.204 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -0.5859375 |
| T4.204 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.204 | FMB-ALL · TG7 · fmb7 · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.205 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · recall_person · E7 | delta | 0.0091324200913242 |
| T4.205 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.0312535033632287 |
| T4.205 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.05290396341463404 |
| T4.205 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 105 |
| T4.205 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.206 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · pearson · E7 | delta | 0.027206848773175935 |
| T4.206 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | 0.013190424829361941 |
| T4.206 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | 0.040987163137325 |
| T4.206 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 175 |
| T4.206 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.207 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · dists · E7 | delta | -0.023205317429133825 |
| T4.207 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.026871857115200588 |
| T4.207 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | -0.01946719310964857 |
| T4.207 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · dists · E7 | n_units | 175 |
| T4.207 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.208 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | -0.828125 |
| T4.208 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -1.21875 |
| T4.208 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -0.4609375 |
| T4.208 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.208 | FMB-ALL · TG7 · fmb7 · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.209 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · recall_person · E5 | delta | -0.0365296803652968 |
| T4.209 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · recall_person · E5 | ci_lo | -0.07327882790256247 |
| T4.209 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · recall_person · E5 | ci_hi | 0.004293719661900021 |
| T4.209 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · recall_person · E5 | n_units | 105 |
| T4.209 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · recall_person · E5 | seeds | ens |
| T4.210 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · pearson · E5 | delta | -0.011579926984967319 |
| T4.210 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · pearson · E5 | ci_lo | -0.019375533201470705 |
| T4.210 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · pearson · E5 | ci_hi | -0.004221341524617491 |
| T4.210 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · pearson · E5 | n_units | 175 |
| T4.210 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · pearson · E5 | seeds | ens |
| T4.211 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · dists · E5 | delta | 0.003975754124777658 |
| T4.211 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · dists · E5 | ci_lo | 0.002314617156982422 |
| T4.211 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · dists · E5 | ci_hi | 0.005568933955260684 |
| T4.211 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · dists · E5 | n_units | 175 |
| T4.211 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · dists · E5 | seeds | ens |
| T4.212 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · false_hot_per_img · E5 | delta | 0.2734375 |
| T4.212 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · false_hot_per_img · E5 | ci_lo | 0.1015625 |
| T4.212 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · false_hot_per_img · E5 | ci_hi | 0.453125 |
| T4.212 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · false_hot_per_img · E5 | n_units | 128 |
| T4.212 | FMB-ALL · TG7 · fmb7 · E5 · R2-K4 · false_hot_per_img · E5 | seeds | ens |
| T4.213 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · recall_person · E7 | delta | 0.0319634703196347 |
| T4.213 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · recall_person · E7 | ci_lo | -0.008734582088408794 |
| T4.213 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.07476635514018691 |
| T4.213 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · recall_person · E7 | n_units | 105 |
| T4.213 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.214 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · pearson · E7 | delta | 0.006110978737669177 |
| T4.214 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.0031024606854434247 |
| T4.214 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.009742365886305516 |
| T4.214 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · pearson · E7 | n_units | 175 |
| T4.214 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.215 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · dists · E7 | delta | 0.0052482060023716515 |
| T4.215 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · dists · E7 | ci_lo | 0.003667443539415087 |
| T4.215 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · dists · E7 | ci_hi | 0.00674326741695404 |
| T4.215 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · dists · E7 | n_units | 175 |
| T4.215 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.216 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.25 |
| T4.216 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.4453125 |
| T4.216 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.0625 |
| T4.216 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.216 | FMB-ALL · TG7 · fmb7 · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.217 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · recall_person · E7 | delta | 0.0502283105022831 |
| T4.217 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · recall_person · E7 | ci_lo | 0.008766306792622582 |
| T4.217 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · recall_person · E7 | ci_hi | 0.09569726874003188 |
| T4.217 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · recall_person · E7 | n_units | 105 |
| T4.217 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · recall_person · E7 | seeds | ens |
| T4.218 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · pearson · E7 | delta | 0.006296774304670756 |
| T4.218 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · pearson · E7 | ci_lo | 0.00282109595799406 |
| T4.218 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · pearson · E7 | ci_hi | 0.009619527238256213 |
| T4.218 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · pearson · E7 | n_units | 175 |
| T4.218 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · pearson · E7 | seeds | ens |
| T4.219 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · dists · E7 | delta | 0.01252915552684239 |
| T4.219 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · dists · E7 | ci_lo | 0.010460189214774542 |
| T4.219 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · dists · E7 | ci_hi | 0.014438220126288278 |
| T4.219 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · dists · E7 | n_units | 175 |
| T4.219 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · dists · E7 | seeds | ens |
| T4.220 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · false_hot_per_img · E7 | delta | -0.53125 |
| T4.220 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.7421875 |
| T4.220 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.3359375 |
| T4.220 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.220 | FMB-ALL · TG7 · fmb7 · R2-4 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.221 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.0319634703196347 |
| T4.221 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | -0.013334821428571429 |
| T4.221 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.07563523039547569 |
| T4.221 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 105 |
| T4.221 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.222 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.009489202698280807 |
| T4.222 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.005602510243180144 |
| T4.222 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.012640056437751436 |
| T4.222 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 175 |
| T4.222 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.223 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · dists · E7 | delta | 0.008242161273956298 |
| T4.223 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | 0.00648249866281237 |
| T4.223 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 0.01000493226732526 |
| T4.223 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 175 |
| T4.223 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.224 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.5859375 |
| T4.224 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -0.8828125 |
| T4.224 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.28886718750000107 |
| T4.224 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.224 | FMB-ALL · TG7 · fmb7 · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.225 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · recall_person · E7 | delta | 0.0730593607305936 |
| T4.225 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_lo | 0.017777777777777778 |
| T4.225 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_hi | 0.13080675473992592 |
| T4.225 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · recall_person · E7 | n_units | 105 |
| T4.225 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.226 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · pearson · E7 | delta | 0.016259769458232053 |
| T4.226 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_lo | 0.009923874256710123 |
| T4.226 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_hi | 0.02201393974448937 |
| T4.226 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · pearson · E7 | n_units | 175 |
| T4.226 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.227 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · dists · E7 | delta | 0.03954762731279646 |
| T4.227 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · dists · E7 | ci_lo | 0.03632325106859207 |
| T4.227 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · dists · E7 | ci_hi | 0.04261040792294911 |
| T4.227 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · dists · E7 | n_units | 175 |
| T4.227 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.228 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | delta | -1.3203125 |
| T4.228 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.65625 |
| T4.228 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -1.015625 |
| T4.228 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | n_units | 128 |
| T4.228 | FMB-ALL · TG7 · fmb7 · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.229 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · recall_person · E5 | delta | 0.1004566210045662 |
| T4.229 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · recall_person · E5 | ci_lo | 0.010246305418719213 |
| T4.229 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · recall_person · E5 | ci_hi | 0.18604902849088895 |
| T4.229 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · recall_person · E5 | n_units | 105 |
| T4.229 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.230 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · pearson · E5 | delta | 0.029443491223686766 |
| T4.230 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · pearson · E5 | ci_lo | 0.011508494134899138 |
| T4.230 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · pearson · E5 | ci_hi | 0.04916450123319841 |
| T4.230 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · pearson · E5 | n_units | 175 |
| T4.230 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.231 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · dists · E5 | delta | -0.011589689595358712 |
| T4.231 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · dists · E5 | ci_lo | -0.016837354864392962 |
| T4.231 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · dists · E5 | ci_hi | -0.006356916955539165 |
| T4.231 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · dists · E5 | n_units | 175 |
| T4.231 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.232 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · false_hot_per_img · E5 | delta | -0.6640625 |
| T4.232 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -0.9609375 |
| T4.232 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -0.375 |
| T4.232 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · false_hot_per_img · E5 | n_units | 128 |
| T4.232 | FMB-ALL · TG7 · fmb7 · E5 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.233 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · recall_person · E5 | delta | 0.136986301369863 |
| T4.233 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · recall_person · E5 | ci_lo | 0.05854087558633013 |
| T4.233 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · recall_person · E5 | ci_hi | 0.21226415094339623 |
| T4.233 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · recall_person · E5 | n_units | 105 |
| T4.233 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.234 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · pearson · E5 | delta | 0.04102341820865409 |
| T4.234 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · pearson · E5 | ci_lo | 0.022958800919297678 |
| T4.234 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · pearson · E5 | ci_hi | 0.06094030925721019 |
| T4.234 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · pearson · E5 | n_units | 175 |
| T4.234 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.235 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · dists · E5 | delta | -0.01556544372013637 |
| T4.235 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · dists · E5 | ci_lo | -0.020320003151893615 |
| T4.235 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · dists · E5 | ci_hi | -0.01060942601306098 |
| T4.235 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · dists · E5 | n_units | 175 |
| T4.235 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.236 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | delta | -0.9375 |
| T4.236 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -1.2111328125 |
| T4.236 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -0.6560546875000011 |
| T4.236 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | n_units | 128 |
| T4.236 | FMB-ALL · TG7 · fmb7 · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.237 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · recall_person · E7 | delta | 0.136986301369863 |
| T4.237 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · recall_person · E7 | ci_lo | 0.05854087558633013 |
| T4.237 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · recall_person · E7 | ci_hi | 0.21226415094339623 |
| T4.237 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · recall_person · E7 | n_units | 105 |
| T4.237 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · recall_person · E7 | seeds | ens |
| T4.238 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · pearson · E7 | delta | 0.04102341820865409 |
| T4.238 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · pearson · E7 | ci_lo | 0.022958800919297678 |
| T4.238 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · pearson · E7 | ci_hi | 0.06094030925721019 |
| T4.238 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · pearson · E7 | n_units | 175 |
| T4.238 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · pearson · E7 | seeds | ens |
| T4.239 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · dists · E7 | delta | -0.01556544372013637 |
| T4.239 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · dists · E7 | ci_lo | -0.020320003151893615 |
| T4.239 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · dists · E7 | ci_hi | -0.01060942601306098 |
| T4.239 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · dists · E7 | n_units | 175 |
| T4.239 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · dists · E7 | seeds | ens |
| T4.240 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · false_hot_per_img · E7 | delta | -0.9375 |
| T4.240 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_lo | -1.2111328125 |
| T4.240 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_hi | -0.6560546875000011 |
| T4.240 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · false_hot_per_img · E7 | n_units | 128 |
| T4.240 | FMB-ALL · TG7 · fmb7 · R2-4 · TG-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.241 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · recall_person · E7 | delta | 0.0502283105022831 |
| T4.241 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · recall_person · E7 | ci_lo | -0.004526443604964922 |
| T4.241 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · recall_person · E7 | ci_hi | 0.10138599733327094 |
| T4.241 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · recall_person · E7 | n_units | 105 |
| T4.241 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · recall_person · E7 | seeds | ens |
| T4.242 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · pearson · E7 | delta | 0.03363126167042332 |
| T4.242 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · pearson · E7 | ci_lo | 0.01962717319609056 |
| T4.242 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · pearson · E7 | ci_hi | 0.047402384928280604 |
| T4.242 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · pearson · E7 | n_units | 175 |
| T4.242 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · pearson · E7 | seeds | ens |
| T4.243 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · dists · E7 | delta | -0.013858391557421003 |
| T4.243 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · dists · E7 | ci_lo | -0.01775887370961053 |
| T4.243 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · dists · E7 | ci_hi | -0.010014932564326695 |
| T4.243 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · dists · E7 | n_units | 175 |
| T4.243 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · dists · E7 | seeds | ens |
| T4.244 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | delta | -1.203125 |
| T4.244 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_lo | -1.5861328125 |
| T4.244 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_hi | -0.8359375 |
| T4.244 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | n_units | 128 |
| T4.244 | FMB-ALL · TG7 · fmb7 · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.245 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · recall_person · E7 | delta | 0.0410958904109589 |
| T4.245 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.004525401069518717 |
| T4.245 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.08738929670850101 |
| T4.245 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 105 |
| T4.245 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.246 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · pearson · E7 | delta | 0.03331782751084511 |
| T4.246 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | 0.019679224831053284 |
| T4.246 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | 0.04663801011062266 |
| T4.246 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 175 |
| T4.246 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.247 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · dists · E7 | delta | -0.017957111426762172 |
| T4.247 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | -0.021924977251461572 |
| T4.247 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | -0.014096311960901534 |
| T4.247 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · dists · E7 | n_units | 175 |
| T4.247 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.248 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | -1.078125 |
| T4.248 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -1.5078125 |
| T4.248 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -0.6875 |
| T4.248 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.248 | FMB-ALL · TG7 · fmb7 · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.249 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · recall_person · E7 | delta | 0.136986301369863 |
| T4.249 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | 0.06519985974754558 |
| T4.249 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | 0.2073776193374489 |
| T4.249 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 105 |
| T4.249 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.250 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · pearson · E7 | delta | 0.045897779872957754 |
| T4.250 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | 0.02764247887187949 |
| T4.250 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | 0.06650842425851666 |
| T4.250 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · pearson · E7 | n_units | 175 |
| T4.250 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.251 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · dists · E7 | delta | -0.008389455590929304 |
| T4.251 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · dists · E7 | ci_lo | -0.01279189770562308 |
| T4.251 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · dists · E7 | ci_hi | -0.0037057719571249835 |
| T4.251 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · dists · E7 | n_units | 175 |
| T4.251 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.252 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.1484375 |
| T4.252 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.5078125 |
| T4.252 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -0.8125 |
| T4.252 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 128 |
| T4.252 | FMB-ALL · TG7 · fmb7 · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.253 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · recall_person · E7 | delta | 0.14054054054054055 |
| T4.253 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | 0.05454051383399209 |
| T4.253 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | 0.22905318901303537 |
| T4.253 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 87 |
| T4.253 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.254 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · pearson · E7 | delta | 0.05160324353243381 |
| T4.254 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | 0.030595592053386023 |
| T4.254 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | 0.07620258485253016 |
| T4.254 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · pearson · E7 | n_units | 146 |
| T4.254 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.255 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · dists · E7 | delta | -0.021055507333311317 |
| T4.255 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · dists · E7 | ci_lo | -0.025131143272331315 |
| T4.255 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · dists · E7 | ci_hi | -0.017029373153840028 |
| T4.255 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · dists · E7 | n_units | 146 |
| T4.255 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.256 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.1386138613861385 |
| T4.256 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.5148514851485149 |
| T4.256 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -0.7722772277227723 |
| T4.256 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.256 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.257 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | delta | 0.0 |
| T4.257 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.044444444444444446 |
| T4.257 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.046881135471204156 |
| T4.257 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 87 |
| T4.257 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.258 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · pearson · E7 | delta | 0.01692723883340278 |
| T4.258 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | 0.00017790139567457162 |
| T4.258 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | 0.03188574560226141 |
| T4.258 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 146 |
| T4.258 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.259 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · dists · E7 | delta | -0.020260916180806617 |
| T4.259 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.024184203719439572 |
| T4.259 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | -0.01629901352810534 |
| T4.259 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · dists · E7 | n_units | 146 |
| T4.259 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.260 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | -0.6831683168316832 |
| T4.260 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -1.1287128712871286 |
| T4.260 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -0.2376237623762376 |
| T4.260 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.260 | FMB-ZS · TG7 · fmb7_ZS · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.261 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · recall_person · E5 | delta | -0.032432432432432434 |
| T4.261 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · recall_person · E5 | ci_lo | -0.07471264367816093 |
| T4.261 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · recall_person · E5 | ci_hi | 0.011430213464696214 |
| T4.261 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · recall_person · E5 | n_units | 87 |
| T4.261 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · recall_person · E5 | seeds | ens |
| T4.262 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · pearson · E5 | delta | -0.01235162070251287 |
| T4.262 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · pearson · E5 | ci_lo | -0.02132753093853808 |
| T4.262 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · pearson · E5 | ci_hi | -0.003343229514478384 |
| T4.262 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · pearson · E5 | n_units | 146 |
| T4.262 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · pearson · E5 | seeds | ens |
| T4.263 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · dists · E5 | delta | 0.0029602254906745807 |
| T4.263 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · dists · E5 | ci_lo | 0.0012013694194898212 |
| T4.263 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · dists · E5 | ci_hi | 0.004784268691931685 |
| T4.263 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · dists · E5 | n_units | 146 |
| T4.263 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · dists · E5 | seeds | ens |
| T4.264 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · false_hot_per_img · E5 | delta | 0.31683168316831684 |
| T4.264 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · false_hot_per_img · E5 | ci_lo | 0.09900990099009901 |
| T4.264 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · false_hot_per_img · E5 | ci_hi | 0.5346534653465347 |
| T4.264 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · false_hot_per_img · E5 | n_units | 101 |
| T4.264 | FMB-ZS · TG7 · fmb7_ZS · E5 · R2-K4 · false_hot_per_img · E5 | seeds | ens |
| T4.265 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · recall_person · E7 | delta | 0.032432432432432434 |
| T4.265 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · recall_person · E7 | ci_lo | -0.012330837242872606 |
| T4.265 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.08140128144280966 |
| T4.265 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · recall_person · E7 | n_units | 87 |
| T4.265 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.266 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · pearson · E7 | delta | 0.0066677856658077395 |
| T4.266 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.0031337445620648204 |
| T4.266 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.011269336507081045 |
| T4.266 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · pearson · E7 | n_units | 146 |
| T4.266 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.267 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · dists · E7 | delta | 0.004523082138740853 |
| T4.267 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · dists · E7 | ci_lo | 0.0029433730326286736 |
| T4.267 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · dists · E7 | ci_hi | 0.006074818438046599 |
| T4.267 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · dists · E7 | n_units | 146 |
| T4.267 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.268 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.27722772277227725 |
| T4.268 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.5148514851485149 |
| T4.268 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.039603960396039604 |
| T4.268 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.268 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.269 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · recall_person · E7 | delta | 0.04864864864864865 |
| T4.269 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · recall_person · E7 | ci_lo | 0.0 |
| T4.269 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · recall_person · E7 | ci_hi | 0.0979381443298969 |
| T4.269 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · recall_person · E7 | n_units | 87 |
| T4.269 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · recall_person · E7 | seeds | ens |
| T4.270 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · pearson · E7 | delta | 0.006394701480724892 |
| T4.270 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · pearson · E7 | ci_lo | 0.0024168761640242305 |
| T4.270 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · pearson · E7 | ci_hi | 0.010502582302828082 |
| T4.270 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · pearson · E7 | n_units | 146 |
| T4.270 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · pearson · E7 | seeds | ens |
| T4.271 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · dists · E7 | delta | 0.010995548881896555 |
| T4.271 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · dists · E7 | ci_lo | 0.009123300740571872 |
| T4.271 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · dists · E7 | ci_hi | 0.01284979461398843 |
| T4.271 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · dists · E7 | n_units | 146 |
| T4.271 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · dists · E7 | seeds | ens |
| T4.272 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | delta | -0.6039603960396039 |
| T4.272 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.8613861386138614 |
| T4.272 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.3465346534653465 |
| T4.272 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.272 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.273 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.032432432432432434 |
| T4.273 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | -0.01926020408163265 |
| T4.273 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.08291234887737473 |
| T4.273 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 87 |
| T4.273 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.274 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.010083774266513933 |
| T4.274 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.005678712015070297 |
| T4.274 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.014212493118402576 |
| T4.274 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 146 |
| T4.274 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.275 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | delta | 0.008322464684917503 |
| T4.275 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | 0.00644311151684147 |
| T4.275 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 0.010354220213955392 |
| T4.275 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 146 |
| T4.275 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.276 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.6831683168316832 |
| T4.276 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.0198019801980198 |
| T4.276 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.31683168316831684 |
| T4.276 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.276 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.277 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | delta | 0.08108108108108109 |
| T4.277 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_lo | 0.017045454545454544 |
| T4.277 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_hi | 0.14660840776101008 |
| T4.277 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | n_units | 87 |
| T4.277 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.278 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | delta | 0.01705307701910457 |
| T4.278 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_lo | 0.009053656632217705 |
| T4.278 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_hi | 0.02386883997097103 |
| T4.278 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | n_units | 146 |
| T4.278 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.279 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | delta | 0.039352117335959655 |
| T4.279 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | ci_lo | 0.03609476608976926 |
| T4.279 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | ci_hi | 0.04248621776087643 |
| T4.279 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | n_units | 146 |
| T4.279 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.280 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | delta | -1.5742574257425743 |
| T4.280 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -1.9504950495049505 |
| T4.280 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -1.2079207920792079 |
| T4.280 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | n_units | 101 |
| T4.280 | FMB-ZS · TG7 · fmb7_ZS · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.281 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · recall_person · E5 | delta | 0.12972972972972974 |
| T4.281 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · recall_person · E5 | ci_lo | 0.03742325212913448 |
| T4.281 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · recall_person · E5 | ci_hi | 0.22842639593908629 |
| T4.281 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · recall_person · E5 | n_units | 87 |
| T4.281 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.282 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · pearson · E5 | delta | 0.040422454809764335 |
| T4.282 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · pearson · E5 | ci_lo | 0.019675129716932607 |
| T4.282 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · pearson · E5 | ci_hi | 0.06430867175893913 |
| T4.282 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · pearson · E5 | n_units | 146 |
| T4.282 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.283 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · dists · E5 | delta | -0.021285104833237114 |
| T4.283 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · dists · E5 | ci_lo | -0.0259609629846599 |
| T4.283 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · dists · E5 | ci_hi | -0.016602997981930434 |
| T4.283 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · dists · E5 | n_units | 146 |
| T4.283 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.284 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | delta | -0.8514851485148515 |
| T4.284 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -1.2079207920792079 |
| T4.284 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -0.504950495049505 |
| T4.284 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | n_units | 101 |
| T4.284 | FMB-ZS · TG7 · fmb7_ZS · E5 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.285 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | delta | 0.16216216216216217 |
| T4.285 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | ci_lo | 0.07821010824022347 |
| T4.285 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | ci_hi | 0.25 |
| T4.285 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | n_units | 87 |
| T4.285 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.286 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · pearson · E5 | delta | 0.0527740755122772 |
| T4.286 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · pearson · E5 | ci_lo | 0.03238460725061265 |
| T4.286 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · pearson · E5 | ci_hi | 0.0762575329067476 |
| T4.286 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · pearson · E5 | n_units | 146 |
| T4.286 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.287 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · dists · E5 | delta | -0.02424533032391169 |
| T4.287 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · dists · E5 | ci_lo | -0.028663989003390483 |
| T4.287 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · dists · E5 | ci_hi | -0.019752530039173283 |
| T4.287 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · dists · E5 | n_units | 146 |
| T4.287 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.288 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | delta | -1.1683168316831682 |
| T4.288 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -1.4952970297029702 |
| T4.288 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | -0.8217821782178217 |
| T4.288 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | n_units | 101 |
| T4.288 | FMB-ZS · TG7 · fmb7_ZS · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.289 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · recall_person · E7 | delta | 0.16216216216216217 |
| T4.289 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · recall_person · E7 | ci_lo | 0.07821010824022347 |
| T4.289 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · recall_person · E7 | ci_hi | 0.25 |
| T4.289 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · recall_person · E7 | n_units | 87 |
| T4.289 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · recall_person · E7 | seeds | ens |
| T4.290 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · pearson · E7 | delta | 0.0527740755122772 |
| T4.290 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · pearson · E7 | ci_lo | 0.03238460725061265 |
| T4.290 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · pearson · E7 | ci_hi | 0.0762575329067476 |
| T4.290 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · pearson · E7 | n_units | 146 |
| T4.290 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · pearson · E7 | seeds | ens |
| T4.291 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · dists · E7 | delta | -0.02424533032391169 |
| T4.291 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · dists · E7 | ci_lo | -0.028663989003390483 |
| T4.291 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · dists · E7 | ci_hi | -0.019752530039173283 |
| T4.291 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · dists · E7 | n_units | 146 |
| T4.291 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · dists · E7 | seeds | ens |
| T4.292 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | delta | -1.1683168316831682 |
| T4.292 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_lo | -1.4952970297029702 |
| T4.292 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_hi | -0.8217821782178217 |
| T4.292 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | n_units | 101 |
| T4.292 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · TG-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.293 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | delta | 0.03783783783783784 |
| T4.293 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | ci_lo | -0.02072538860103627 |
| T4.293 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | ci_hi | 0.09659960575139141 |
| T4.293 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | n_units | 87 |
| T4.293 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · recall_person · E7 | seeds | ens |
| T4.294 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · pearson · E7 | delta | 0.024142934477433566 |
| T4.294 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · pearson · E7 | ci_lo | 0.008187061081674543 |
| T4.294 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · pearson · E7 | ci_hi | 0.038343388681092376 |
| T4.294 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · pearson · E7 | n_units | 146 |
| T4.294 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · pearson · E7 | seeds | ens |
| T4.295 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · dists · E7 | delta | -0.011614935038840934 |
| T4.295 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · dists · E7 | ci_lo | -0.015672215492758032 |
| T4.295 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · dists · E7 | ci_hi | -0.00735231563448906 |
| T4.295 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · dists · E7 | n_units | 146 |
| T4.295 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · dists · E7 | seeds | ens |
| T4.296 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | delta | -1.0594059405940595 |
| T4.296 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_lo | -1.50519801980198 |
| T4.296 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_hi | -0.6237623762376238 |
| T4.296 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | n_units | 101 |
| T4.296 | FMB-ZS · TG7 · fmb7_ZS · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.297 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | delta | 0.032432432432432434 |
| T4.297 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.01971182266009852 |
| T4.297 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.08586265884652979 |
| T4.297 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 87 |
| T4.297 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.298 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · pearson · E7 | delta | 0.02359502449921052 |
| T4.298 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | 0.007574990459916038 |
| T4.298 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | 0.03755295906836444 |
| T4.298 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 146 |
| T4.298 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.299 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · dists · E7 | delta | -0.015737834042065763 |
| T4.299 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | -0.019871944505466175 |
| T4.299 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | -0.01146889365699194 |
| T4.299 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · dists · E7 | n_units | 146 |
| T4.299 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.300 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | -0.9603960396039604 |
| T4.300 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -1.4455445544554455 |
| T4.300 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -0.4752475247524752 |
| T4.300 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.300 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.301 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · recall_person · E7 | delta | 0.17297297297297298 |
| T4.301 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | 0.09391448711319163 |
| T4.301 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | 0.2572889085025007 |
| T4.301 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 87 |
| T4.301 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.302 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · pearson · E7 | delta | 0.058271029198241564 |
| T4.302 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | 0.037678197157214946 |
| T4.302 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | 0.08288530325296911 |
| T4.302 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · pearson · E7 | n_units | 146 |
| T4.302 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.303 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · dists · E7 | delta | -0.016532425194570464 |
| T4.303 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · dists · E7 | ci_lo | -0.020745264238690678 |
| T4.303 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · dists · E7 | ci_hi | -0.012538952227324655 |
| T4.303 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · dists · E7 | n_units | 146 |
| T4.303 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.304 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | -1.4158415841584158 |
| T4.304 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -1.8217821782178218 |
| T4.304 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | -1.0297029702970297 |
| T4.304 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 101 |
| T4.304 | FMB-ZS · TG7 · fmb7_ZS · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.305 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · recall_person · E7 | delta | -0.11224489795918367 |
| T4.305 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | -0.1588235294117647 |
| T4.305 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | -0.060106557377049195 |
| T4.305 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 29 |
| T4.305 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.306 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · pearson · E7 | delta | -0.02931608799184132 |
| T4.306 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | -0.03635961658875541 |
| T4.306 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | -0.02316805989394236 |
| T4.306 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · pearson · E7 | n_units | 34 |
| T4.306 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.307 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · dists · E7 | delta | 0.021932038260094912 |
| T4.307 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · dists · E7 | ci_lo | 0.0160669242368116 |
| T4.307 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · dists · E7 | ci_hi | 0.027504392640737743 |
| T4.307 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · dists · E7 | n_units | 34 |
| T4.307 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.308 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | 0.1 |
| T4.308 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -0.16673728813559321 |
| T4.308 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | 0.33347457627118565 |
| T4.308 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 24 |
| T4.308 | M3FD-N · m3fdN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.309 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · recall_person · E7 | delta | 0.25510204081632654 |
| T4.309 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | 0.14977673888938836 |
| T4.309 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.3544405879951 |
| T4.309 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 29 |
| T4.309 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.310 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · pearson · E7 | delta | 0.09398480336668698 |
| T4.310 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | 0.07718004368290514 |
| T4.310 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | 0.11343922504782636 |
| T4.310 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 34 |
| T4.310 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.311 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · dists · E7 | delta | -0.033369232842951645 |
| T4.311 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.03852115173018785 |
| T4.311 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | -0.028497656418217554 |
| T4.311 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · dists · E7 | n_units | 34 |
| T4.311 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.312 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | -2.5 |
| T4.312 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -3.2653401360544216 |
| T4.312 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -1.7817849223946787 |
| T4.312 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 24 |
| T4.312 | M3FD-N · m3fdN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.313 | M3FD-N · m3fdN · R2-2 · R2-1 · recall_person · E7 | delta | 0.02040816326530612 |
| T4.313 | M3FD-N · m3fdN · R2-2 · R2-1 · recall_person · E7 | ci_lo | -0.013513513513513514 |
| T4.313 | M3FD-N · m3fdN · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.05232634238402532 |
| T4.313 | M3FD-N · m3fdN · R2-2 · R2-1 · recall_person · E7 | n_units | 29 |
| T4.313 | M3FD-N · m3fdN · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.314 | M3FD-N · m3fdN · R2-2 · R2-1 · pearson · E7 | delta | 0.0033014374856238727 |
| T4.314 | M3FD-N · m3fdN · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.002634838832363002 |
| T4.314 | M3FD-N · m3fdN · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.003916965147769405 |
| T4.314 | M3FD-N · m3fdN · R2-2 · R2-1 · pearson · E7 | n_units | 34 |
| T4.314 | M3FD-N · m3fdN · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.315 | M3FD-N · m3fdN · R2-2 · R2-1 · dists · E7 | delta | 0.011760465892744654 |
| T4.315 | M3FD-N · m3fdN · R2-2 · R2-1 · dists · E7 | ci_lo | 0.009948019962792307 |
| T4.315 | M3FD-N · m3fdN · R2-2 · R2-1 · dists · E7 | ci_hi | 0.013601439293812622 |
| T4.315 | M3FD-N · m3fdN · R2-2 · R2-1 · dists · E7 | n_units | 34 |
| T4.315 | M3FD-N · m3fdN · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.316 | M3FD-N · m3fdN · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.14 |
| T4.316 | M3FD-N · m3fdN · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.3200188679245283 |
| T4.316 | M3FD-N · m3fdN · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | 0.019230769230769232 |
| T4.316 | M3FD-N · m3fdN · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 24 |
| T4.316 | M3FD-N · m3fdN · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.317 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.04591836734693878 |
| T4.317 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | 0.016216216216216217 |
| T4.317 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.07624122985817576 |
| T4.317 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 29 |
| T4.317 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.318 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.004693343754103224 |
| T4.318 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.0037514940822700807 |
| T4.318 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.005647740503163924 |
| T4.318 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 34 |
| T4.318 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.319 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · dists · E7 | delta | 0.010538987907362574 |
| T4.319 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | 0.00840322817454026 |
| T4.319 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 0.012895658827839036 |
| T4.319 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 34 |
| T4.319 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.320 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.14 |
| T4.320 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -0.37261029411764707 |
| T4.320 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | 0.10416666666666667 |
| T4.320 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 24 |
| T4.320 | M3FD-N · m3fdN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.321 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · recall_person · E7 | delta | 0.2755102040816326 |
| T4.321 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | 0.1719703134206908 |
| T4.321 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.3835059812760055 |
| T4.321 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 29 |
| T4.321 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.322 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · pearson · E7 | delta | 0.09728624085231086 |
| T4.322 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | 0.08048783990454376 |
| T4.322 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | 0.11706162879026331 |
| T4.322 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 34 |
| T4.322 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.323 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · dists · E7 | delta | -0.02160876695020699 |
| T4.323 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | -0.027113400246982604 |
| T4.323 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | -0.01617873844672553 |
| T4.323 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · dists · E7 | n_units | 34 |
| T4.323 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.324 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | -2.64 |
| T4.324 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -3.396320754716981 |
| T4.324 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -1.9318181818181819 |
| T4.324 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 24 |
| T4.324 | M3FD-N · m3fdN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.325 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · recall_person · E7 | delta | -0.09183673469387756 |
| T4.325 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | -0.12727487135506002 |
| T4.325 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | -0.056074766355140186 |
| T4.325 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 29 |
| T4.325 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.326 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · pearson · E7 | delta | -0.02601465050621744 |
| T4.326 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | -0.0330142600694661 |
| T4.326 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | -0.019773777810940165 |
| T4.326 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · pearson · E7 | n_units | 34 |
| T4.326 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.327 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · dists · E7 | delta | 0.033692504152839566 |
| T4.327 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · dists · E7 | ci_lo | 0.028403640592830223 |
| T4.327 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · dists · E7 | ci_hi | 0.038621364350797695 |
| T4.327 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · dists · E7 | n_units | 34 |
| T4.327 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.328 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | -0.04 |
| T4.328 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | -0.22916666666666666 |
| T4.328 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | 0.1276595744680851 |
| T4.328 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 24 |
| T4.328 | M3FD-N · m3fdN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.329 | KAIST-N · kaistN · R2-1 · TG-ens-2 · recall_person · E7 | delta | 0.12376237623762376 |
| T4.329 | KAIST-N · kaistN · R2-1 · TG-ens-2 · recall_person · E7 | ci_lo | 0.06778881147967142 |
| T4.329 | KAIST-N · kaistN · R2-1 · TG-ens-2 · recall_person · E7 | ci_hi | 0.1761974789915966 |
| T4.329 | KAIST-N · kaistN · R2-1 · TG-ens-2 · recall_person · E7 | n_units | 54 |
| T4.329 | KAIST-N · kaistN · R2-1 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.330 | KAIST-N · kaistN · R2-1 · TG-ens-2 · pearson · E7 | delta | 0.35719626113371267 |
| T4.330 | KAIST-N · kaistN · R2-1 · TG-ens-2 · pearson · E7 | ci_lo | 0.3282006154084199 |
| T4.330 | KAIST-N · kaistN · R2-1 · TG-ens-2 · pearson · E7 | ci_hi | 0.38590440635911943 |
| T4.330 | KAIST-N · kaistN · R2-1 · TG-ens-2 · pearson · E7 | n_units | 82 |
| T4.330 | KAIST-N · kaistN · R2-1 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.331 | KAIST-N · kaistN · R2-1 · TG-ens-2 · dists · E7 | delta | -0.04246588846047719 |
| T4.331 | KAIST-N · kaistN · R2-1 · TG-ens-2 · dists · E7 | ci_lo | -0.04573994909707947 |
| T4.331 | KAIST-N · kaistN · R2-1 · TG-ens-2 · dists · E7 | ci_hi | -0.03915929928587904 |
| T4.331 | KAIST-N · kaistN · R2-1 · TG-ens-2 · dists · E7 | n_units | 82 |
| T4.331 | KAIST-N · kaistN · R2-1 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.332 | KAIST-N · kaistN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | delta | 0.7330097087378641 |
| T4.332 | KAIST-N · kaistN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | 0.49762675938936385 |
| T4.332 | KAIST-N · kaistN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | 0.9693916399046928 |
| T4.332 | KAIST-N · kaistN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | n_units | 76 |
| T4.332 | KAIST-N · kaistN · R2-1 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.333 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · recall_person · E7 | delta | -0.0297029702970297 |
| T4.333 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.07734888845040779 |
| T4.333 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.02174210026134472 |
| T4.333 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · recall_person · E7 | n_units | 54 |
| T4.333 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.334 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · pearson · E7 | delta | -0.13538661922407294 |
| T4.334 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · pearson · E7 | ci_lo | -0.1560604374666019 |
| T4.334 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · pearson · E7 | ci_hi | -0.11456240822310879 |
| T4.334 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · pearson · E7 | n_units | 82 |
| T4.334 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.335 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · dists · E7 | delta | 0.0006769791245460511 |
| T4.335 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · dists · E7 | ci_lo | -0.003428529648117999 |
| T4.335 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · dists · E7 | ci_hi | 0.004957814192581614 |
| T4.335 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · dists · E7 | n_units | 82 |
| T4.335 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.336 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | delta | -1.6650485436893203 |
| T4.336 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -1.947134182464455 |
| T4.336 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -1.3853470919324578 |
| T4.336 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 76 |
| T4.336 | KAIST-N · kaistN · R2-1 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.337 | KAIST-N · kaistN · E5 · R2-K4 · recall_person · E5 | delta | -0.0297029702970297 |
| T4.337 | KAIST-N · kaistN · E5 · R2-K4 · recall_person · E5 | ci_lo | -0.06857282913165266 |
| T4.337 | KAIST-N · kaistN · E5 · R2-K4 · recall_person · E5 | ci_hi | 0.00990346534653464 |
| T4.337 | KAIST-N · kaistN · E5 · R2-K4 · recall_person · E5 | n_units | 54 |
| T4.337 | KAIST-N · kaistN · E5 · R2-K4 · recall_person · E5 | seeds | ens |
| T4.338 | KAIST-N · kaistN · E5 · R2-K4 · pearson · E5 | delta | -0.014985343903165974 |
| T4.338 | KAIST-N · kaistN · E5 · R2-K4 · pearson · E5 | ci_lo | -0.02999769585996727 |
| T4.338 | KAIST-N · kaistN · E5 · R2-K4 · pearson · E5 | ci_hi | 0.0003255878319040769 |
| T4.338 | KAIST-N · kaistN · E5 · R2-K4 · pearson · E5 | n_units | 82 |
| T4.338 | KAIST-N · kaistN · E5 · R2-K4 · pearson · E5 | seeds | ens |
| T4.339 | KAIST-N · kaistN · E5 · R2-K4 · dists · E5 | delta | 0.010157592346270878 |
| T4.339 | KAIST-N · kaistN · E5 · R2-K4 · dists · E5 | ci_lo | 0.007935455483674261 |
| T4.339 | KAIST-N · kaistN · E5 · R2-K4 · dists · E5 | ci_hi | 0.012493767206601045 |
| T4.339 | KAIST-N · kaistN · E5 · R2-K4 · dists · E5 | n_units | 82 |
| T4.339 | KAIST-N · kaistN · E5 · R2-K4 · dists · E5 | seeds | ens |
| T4.340 | KAIST-N · kaistN · E5 · R2-K4 · false_hot_per_img · E5 | delta | -0.4223300970873786 |
| T4.340 | KAIST-N · kaistN · E5 · R2-K4 · false_hot_per_img · E5 | ci_lo | -0.5700012077294685 |
| T4.340 | KAIST-N · kaistN · E5 · R2-K4 · false_hot_per_img · E5 | ci_hi | -0.2753502987842572 |
| T4.340 | KAIST-N · kaistN · E5 · R2-K4 · false_hot_per_img · E5 | n_units | 76 |
| T4.340 | KAIST-N · kaistN · E5 · R2-K4 · false_hot_per_img · E5 | seeds | ens |
| T4.341 | KAIST-N · kaistN · R2-2 · R2-1 · recall_person · E7 | delta | 0.0 |
| T4.341 | KAIST-N · kaistN · R2-2 · R2-1 · recall_person · E7 | ci_lo | -0.025255729887709584 |
| T4.341 | KAIST-N · kaistN · R2-2 · R2-1 · recall_person · E7 | ci_hi | 0.02283366846801557 |
| T4.341 | KAIST-N · kaistN · R2-2 · R2-1 · recall_person · E7 | n_units | 54 |
| T4.341 | KAIST-N · kaistN · R2-2 · R2-1 · recall_person · E7 | seeds | ens |
| T4.342 | KAIST-N · kaistN · R2-2 · R2-1 · pearson · E7 | delta | 0.0071113334717426875 |
| T4.342 | KAIST-N · kaistN · R2-2 · R2-1 · pearson · E7 | ci_lo | 0.00496084584813686 |
| T4.342 | KAIST-N · kaistN · R2-2 · R2-1 · pearson · E7 | ci_hi | 0.009152410396380142 |
| T4.342 | KAIST-N · kaistN · R2-2 · R2-1 · pearson · E7 | n_units | 82 |
| T4.342 | KAIST-N · kaistN · R2-2 · R2-1 · pearson · E7 | seeds | ens |
| T4.343 | KAIST-N · kaistN · R2-2 · R2-1 · dists · E7 | delta | 3.2100826501846313e-05 |
| T4.343 | KAIST-N · kaistN · R2-2 · R2-1 · dists · E7 | ci_lo | -0.0014694158049921194 |
| T4.343 | KAIST-N · kaistN · R2-2 · R2-1 · dists · E7 | ci_hi | 0.0015782277909167184 |
| T4.343 | KAIST-N · kaistN · R2-2 · R2-1 · dists · E7 | n_units | 82 |
| T4.343 | KAIST-N · kaistN · R2-2 · R2-1 · dists · E7 | seeds | ens |
| T4.344 | KAIST-N · kaistN · R2-2 · R2-1 · false_hot_per_img · E7 | delta | -0.18932038834951456 |
| T4.344 | KAIST-N · kaistN · R2-2 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.3256101772967995 |
| T4.344 | KAIST-N · kaistN · R2-2 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.049492816928751765 |
| T4.344 | KAIST-N · kaistN · R2-2 · R2-1 · false_hot_per_img · E7 | n_units | 76 |
| T4.344 | KAIST-N · kaistN · R2-2 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.345 | KAIST-N · kaistN · R2-4 · R2-1 · recall_person · E7 | delta | 0.0049504950495049506 |
| T4.345 | KAIST-N · kaistN · R2-4 · R2-1 · recall_person · E7 | ci_lo | -0.03529672045809474 |
| T4.345 | KAIST-N · kaistN · R2-4 · R2-1 · recall_person · E7 | ci_hi | 0.05232558139534884 |
| T4.345 | KAIST-N · kaistN · R2-4 · R2-1 · recall_person · E7 | n_units | 54 |
| T4.345 | KAIST-N · kaistN · R2-4 · R2-1 · recall_person · E7 | seeds | ens |
| T4.346 | KAIST-N · kaistN · R2-4 · R2-1 · pearson · E7 | delta | 0.011765522713385827 |
| T4.346 | KAIST-N · kaistN · R2-4 · R2-1 · pearson · E7 | ci_lo | 0.009571228580057068 |
| T4.346 | KAIST-N · kaistN · R2-4 · R2-1 · pearson · E7 | ci_hi | 0.014004930993995076 |
| T4.346 | KAIST-N · kaistN · R2-4 · R2-1 · pearson · E7 | n_units | 82 |
| T4.346 | KAIST-N · kaistN · R2-4 · R2-1 · pearson · E7 | seeds | ens |
| T4.347 | KAIST-N · kaistN · R2-4 · R2-1 · dists · E7 | delta | 0.006547368814547857 |
| T4.347 | KAIST-N · kaistN · R2-4 · R2-1 · dists · E7 | ci_lo | 0.004433013155138143 |
| T4.347 | KAIST-N · kaistN · R2-4 · R2-1 · dists · E7 | ci_hi | 0.008771460627143143 |
| T4.347 | KAIST-N · kaistN · R2-4 · R2-1 · dists · E7 | n_units | 82 |
| T4.347 | KAIST-N · kaistN · R2-4 · R2-1 · dists · E7 | seeds | ens |
| T4.348 | KAIST-N · kaistN · R2-4 · R2-1 · false_hot_per_img · E7 | delta | -0.21359223300970873 |
| T4.348 | KAIST-N · kaistN · R2-4 · R2-1 · false_hot_per_img · E7 | ci_lo | -0.37620600414078675 |
| T4.348 | KAIST-N · kaistN · R2-4 · R2-1 · false_hot_per_img · E7 | ci_hi | -0.05768540669856463 |
| T4.348 | KAIST-N · kaistN · R2-4 · R2-1 · false_hot_per_img · E7 | n_units | 76 |
| T4.348 | KAIST-N · kaistN · R2-4 · R2-1 · false_hot_per_img · E7 | seeds | ens |
| T4.349 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · recall_person · E7 | delta | 0.0297029702970297 |
| T4.349 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_lo | -0.012121212121212121 |
| T4.349 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · recall_person · E7 | ci_hi | 0.07239982949701619 |
| T4.349 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · recall_person · E7 | n_units | 54 |
| T4.349 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.350 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · pearson · E7 | delta | 0.005338378404774147 |
| T4.350 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_lo | 0.002757295893776575 |
| T4.350 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · pearson · E7 | ci_hi | 0.00829258599712391 |
| T4.350 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · pearson · E7 | n_units | 82 |
| T4.350 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.351 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · dists · E7 | delta | -0.0014431243141492208 |
| T4.351 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · dists · E7 | ci_lo | -0.002796671076598613 |
| T4.351 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · dists · E7 | ci_hi | 3.0021237578823896e-05 |
| T4.351 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · dists · E7 | n_units | 82 |
| T4.351 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.352 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.19902912621359223 |
| T4.352 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -0.31707903377110697 |
| T4.352 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.08419885921700809 |
| T4.352 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | n_units | 76 |
| T4.352 | KAIST-N · kaistN · TG-ens-2 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.353 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · recall_person · E7 | delta | 0.01485148514851485 |
| T4.353 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_lo | -0.04145617443868739 |
| T4.353 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · recall_person · E7 | ci_hi | 0.07186983499065211 |
| T4.353 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · recall_person · E7 | n_units | 54 |
| T4.353 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · recall_person · E7 | seeds | ens |
| T4.354 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · pearson · E7 | delta | 0.008352926591746135 |
| T4.354 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_lo | 0.0035573053726415393 |
| T4.354 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · pearson · E7 | ci_hi | 0.013518015248064383 |
| T4.354 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · pearson · E7 | n_units | 82 |
| T4.354 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · pearson · E7 | seeds | ens |
| T4.355 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · dists · E7 | delta | 0.006644148379564285 |
| T4.355 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · dists · E7 | ci_lo | 0.0036978057669111433 |
| T4.355 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · dists · E7 | ci_hi | 0.009838289188969963 |
| T4.355 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · dists · E7 | n_units | 82 |
| T4.355 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · dists · E7 | seeds | ens |
| T4.356 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | delta | -0.3932038834951456 |
| T4.356 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_lo | -0.5245098039215687 |
| T4.356 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | ci_hi | -0.2705216704443987 |
| T4.356 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | n_units | 76 |
| T4.356 | KAIST-N · kaistN · TG-ens-10 · TG-ens-1 · false_hot_per_img · E7 | seeds | ens |
| T4.357 | KAIST-N · kaistN · E5 · TG-ens-4 · recall_person · E5 | delta | 0.11386138613861387 |
| T4.357 | KAIST-N · kaistN · E5 · TG-ens-4 · recall_person · E5 | ci_lo | 0.05293976244343891 |
| T4.357 | KAIST-N · kaistN · E5 · TG-ens-4 · recall_person · E5 | ci_hi | 0.17828804347826072 |
| T4.357 | KAIST-N · kaistN · E5 · TG-ens-4 · recall_person · E5 | n_units | 54 |
| T4.357 | KAIST-N · kaistN · E5 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.358 | KAIST-N · kaistN · E5 · TG-ens-4 · pearson · E5 | delta | 0.35193062650494594 |
| T4.358 | KAIST-N · kaistN · E5 · TG-ens-4 · pearson · E5 | ci_lo | 0.3157001986800054 |
| T4.358 | KAIST-N · kaistN · E5 · TG-ens-4 · pearson · E5 | ci_hi | 0.38843224448522734 |
| T4.358 | KAIST-N · kaistN · E5 · TG-ens-4 · pearson · E5 | n_units | 82 |
| T4.358 | KAIST-N · kaistN · E5 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.359 | KAIST-N · kaistN · E5 · TG-ens-4 · dists · E5 | delta | -0.02789844572544098 |
| T4.359 | KAIST-N · kaistN · E5 · TG-ens-4 · dists · E5 | ci_lo | -0.03143690845118911 |
| T4.359 | KAIST-N · kaistN · E5 · TG-ens-4 · dists · E5 | ci_hi | -0.024484669453494364 |
| T4.359 | KAIST-N · kaistN · E5 · TG-ens-4 · dists · E5 | n_units | 82 |
| T4.359 | KAIST-N · kaistN · E5 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.360 | KAIST-N · kaistN · E5 · TG-ens-4 · false_hot_per_img · E5 | delta | 0.18932038834951456 |
| T4.360 | KAIST-N · kaistN · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | -0.0049261083743842365 |
| T4.360 | KAIST-N · kaistN · E5 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | 0.36097560975609755 |
| T4.360 | KAIST-N · kaistN · E5 · TG-ens-4 · false_hot_per_img · E5 | n_units | 76 |
| T4.360 | KAIST-N · kaistN · E5 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.361 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · recall_person · E5 | delta | 0.14356435643564355 |
| T4.361 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · recall_person · E5 | ci_lo | 0.0755813953488372 |
| T4.361 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · recall_person · E5 | ci_hi | 0.2087953091684435 |
| T4.361 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · recall_person · E5 | n_units | 54 |
| T4.361 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · recall_person · E5 | seeds | ens |
| T4.362 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · pearson · E5 | delta | 0.36691597040811186 |
| T4.362 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · pearson · E5 | ci_lo | 0.33794692063722315 |
| T4.362 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · pearson · E5 | ci_hi | 0.39581776508530214 |
| T4.362 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · pearson · E5 | n_units | 82 |
| T4.362 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · pearson · E5 | seeds | ens |
| T4.363 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · dists · E5 | delta | -0.03805603807171186 |
| T4.363 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · dists · E5 | ci_lo | -0.04165294113383119 |
| T4.363 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · dists · E5 | ci_hi | -0.03459207811638339 |
| T4.363 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · dists · E5 | n_units | 82 |
| T4.363 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · dists · E5 | seeds | ens |
| T4.364 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | delta | 0.6116504854368932 |
| T4.364 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_lo | 0.4182692307692308 |
| T4.364 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | ci_hi | 0.7952380952380952 |
| T4.364 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | n_units | 76 |
| T4.364 | KAIST-N · kaistN · R2-K4 · TG-ens-4 · false_hot_per_img · E5 | seeds | ens |
| T4.365 | KAIST-N · kaistN · R2-4 · TG-ens-4 · recall_person · E7 | delta | 0.14356435643564355 |
| T4.365 | KAIST-N · kaistN · R2-4 · TG-ens-4 · recall_person · E7 | ci_lo | 0.0755813953488372 |
| T4.365 | KAIST-N · kaistN · R2-4 · TG-ens-4 · recall_person · E7 | ci_hi | 0.2087953091684435 |
| T4.365 | KAIST-N · kaistN · R2-4 · TG-ens-4 · recall_person · E7 | n_units | 54 |
| T4.365 | KAIST-N · kaistN · R2-4 · TG-ens-4 · recall_person · E7 | seeds | ens |
| T4.366 | KAIST-N · kaistN · R2-4 · TG-ens-4 · pearson · E7 | delta | 0.36691597040811186 |
| T4.366 | KAIST-N · kaistN · R2-4 · TG-ens-4 · pearson · E7 | ci_lo | 0.33794692063722315 |
| T4.366 | KAIST-N · kaistN · R2-4 · TG-ens-4 · pearson · E7 | ci_hi | 0.39581776508530214 |
| T4.366 | KAIST-N · kaistN · R2-4 · TG-ens-4 · pearson · E7 | n_units | 82 |
| T4.366 | KAIST-N · kaistN · R2-4 · TG-ens-4 · pearson · E7 | seeds | ens |
| T4.367 | KAIST-N · kaistN · R2-4 · TG-ens-4 · dists · E7 | delta | -0.03805603807171186 |
| T4.367 | KAIST-N · kaistN · R2-4 · TG-ens-4 · dists · E7 | ci_lo | -0.04165294113383119 |
| T4.367 | KAIST-N · kaistN · R2-4 · TG-ens-4 · dists · E7 | ci_hi | -0.03459207811638339 |
| T4.367 | KAIST-N · kaistN · R2-4 · TG-ens-4 · dists · E7 | n_units | 82 |
| T4.367 | KAIST-N · kaistN · R2-4 · TG-ens-4 · dists · E7 | seeds | ens |
| T4.368 | KAIST-N · kaistN · R2-4 · TG-ens-4 · false_hot_per_img · E7 | delta | 0.6116504854368932 |
| T4.368 | KAIST-N · kaistN · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_lo | 0.4182692307692308 |
| T4.368 | KAIST-N · kaistN · R2-4 · TG-ens-4 · false_hot_per_img · E7 | ci_hi | 0.7952380952380952 |
| T4.368 | KAIST-N · kaistN · R2-4 · TG-ens-4 · false_hot_per_img · E7 | n_units | 76 |
| T4.368 | KAIST-N · kaistN · R2-4 · TG-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.369 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · recall_person · E7 | delta | -0.024752475247524754 |
| T4.369 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · recall_person · E7 | ci_lo | -0.07693452380952381 |
| T4.369 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · recall_person · E7 | ci_hi | 0.03448702628883576 |
| T4.369 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · recall_person · E7 | n_units | 54 |
| T4.369 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · recall_person · E7 | seeds | ens |
| T4.370 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · pearson · E7 | delta | -0.12938736648102578 |
| T4.370 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · pearson · E7 | ci_lo | -0.15018778865806492 |
| T4.370 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · pearson · E7 | ci_hi | -0.10913994482225696 |
| T4.370 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · pearson · E7 | n_units | 82 |
| T4.370 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · pearson · E7 | seeds | ens |
| T4.371 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · dists · E7 | delta | 0.0064402426282564795 |
| T4.371 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · dists · E7 | ci_lo | 0.002065226179880756 |
| T4.371 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · dists · E7 | ci_hi | 0.01100356953046402 |
| T4.371 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · dists · E7 | n_units | 82 |
| T4.371 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · dists · E7 | seeds | ens |
| T4.372 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | delta | -1.6699029126213591 |
| T4.372 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_lo | -1.9475 |
| T4.372 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | ci_hi | -1.3923398067360917 |
| T4.372 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | n_units | 76 |
| T4.372 | KAIST-N · kaistN · R2-4 · Bp-ens-4 · false_hot_per_img · E7 | seeds | ens |
| T4.373 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · recall_person · E7 | delta | -0.0297029702970297 |
| T4.373 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · recall_person · E7 | ci_lo | -0.07432668133249529 |
| T4.373 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · recall_person · E7 | ci_hi | 0.018650793650793557 |
| T4.373 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · recall_person · E7 | n_units | 54 |
| T4.373 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · recall_person · E7 | seeds | ens |
| T4.374 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · pearson · E7 | delta | -0.1282752857523303 |
| T4.374 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · pearson · E7 | ci_lo | -0.14892770893294355 |
| T4.374 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · pearson · E7 | ci_hi | -0.10793162212227021 |
| T4.374 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · pearson · E7 | n_units | 82 |
| T4.374 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · pearson · E7 | seeds | ens |
| T4.375 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · dists · E7 | delta | 0.0007090799510478974 |
| T4.375 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · dists · E7 | ci_lo | -0.003836234922911305 |
| T4.375 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · dists · E7 | ci_hi | 0.00566614755000378 |
| T4.375 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · dists · E7 | n_units | 82 |
| T4.375 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · dists · E7 | seeds | ens |
| T4.376 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | delta | -1.854368932038835 |
| T4.376 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_lo | -2.157648069652881 |
| T4.376 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | ci_hi | -1.532322533673098 |
| T4.376 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | n_units | 76 |
| T4.376 | KAIST-N · kaistN · R2-2 · Bp-ens-2 · false_hot_per_img · E7 | seeds | ens |
| T4.377 | KAIST-N · kaistN · R2-2 · TG-ens-2 · recall_person · E7 | delta | 0.12376237623762376 |
| T4.377 | KAIST-N · kaistN · R2-2 · TG-ens-2 · recall_person · E7 | ci_lo | 0.06450750388131792 |
| T4.377 | KAIST-N · kaistN · R2-2 · TG-ens-2 · recall_person · E7 | ci_hi | 0.17742402540789637 |
| T4.377 | KAIST-N · kaistN · R2-2 · TG-ens-2 · recall_person · E7 | n_units | 54 |
| T4.377 | KAIST-N · kaistN · R2-2 · TG-ens-2 · recall_person · E7 | seeds | ens |
| T4.378 | KAIST-N · kaistN · R2-2 · TG-ens-2 · pearson · E7 | delta | 0.3643075946054553 |
| T4.378 | KAIST-N · kaistN · R2-2 · TG-ens-2 · pearson · E7 | ci_lo | 0.33505795747456835 |
| T4.378 | KAIST-N · kaistN · R2-2 · TG-ens-2 · pearson · E7 | ci_hi | 0.39299765655931296 |
| T4.378 | KAIST-N · kaistN · R2-2 · TG-ens-2 · pearson · E7 | n_units | 82 |
| T4.378 | KAIST-N · kaistN · R2-2 · TG-ens-2 · pearson · E7 | seeds | ens |
| T4.379 | KAIST-N · kaistN · R2-2 · TG-ens-2 · dists · E7 | delta | -0.042433787633975345 |
| T4.379 | KAIST-N · kaistN · R2-2 · TG-ens-2 · dists · E7 | ci_lo | -0.04573890441920886 |
| T4.379 | KAIST-N · kaistN · R2-2 · TG-ens-2 · dists · E7 | ci_hi | -0.03907876139506698 |
| T4.379 | KAIST-N · kaistN · R2-2 · TG-ens-2 · dists · E7 | n_units | 82 |
| T4.379 | KAIST-N · kaistN · R2-2 · TG-ens-2 · dists · E7 | seeds | ens |
| T4.380 | KAIST-N · kaistN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | delta | 0.5436893203883495 |
| T4.380 | KAIST-N · kaistN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_lo | 0.35068697032661733 |
| T4.380 | KAIST-N · kaistN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | ci_hi | 0.7391570758738276 |
| T4.380 | KAIST-N · kaistN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | n_units | 76 |
| T4.380 | KAIST-N · kaistN · R2-2 · TG-ens-2 · false_hot_per_img · E7 | seeds | ens |

## T5_mechanism.csv (288 dòng)

Nguồn: P4/P7/stats_cp3/mech/<tag>/mech_survival.csv (survival, ci) + mech_survival_diff.csv (delta, ci)

| # | khóa | trường | giá trị |
|---|---|---|---|
| T5.1 | MSRS · survival · false · TG-only · R2 | survival | 0.3349240780911063 |
| T5.1 | MSRS · survival · false · TG-only · R2 | ci_lo | 0.2988181786662862 |
| T5.1 | MSRS · survival · false · TG-only · R2 | ci_hi | 0.36929012035471637 |
| T5.1 | MSRS · survival · false · TG-only · R2 | n_units | 2305 |
| T5.1 | MSRS · survival · false · TG-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.1 | MSRS · survival · false · TG-only · R2 | boot_unit | image |
| T5.2 | MSRS · survival · false · TG-only · E1_a0.3 | survival | 0.5813449023861171 |
| T5.2 | MSRS · survival · false · TG-only · E1_a0.3 | ci_lo | 0.5450191234514317 |
| T5.2 | MSRS · survival · false · TG-only · E1_a0.3 | ci_hi | 0.6159331073870489 |
| T5.2 | MSRS · survival · false · TG-only · E1_a0.3 | n_units | 2305 |
| T5.2 | MSRS · survival · false · TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.2 | MSRS · survival · false · TG-only · E1_a0.3 | boot_unit | image |
| T5.3 | MSRS · survival · false · TG-only · E1_a0.7 | survival | 0.13275488069414318 |
| T5.3 | MSRS · survival · false · TG-only · E1_a0.7 | ci_lo | 0.10818761649580615 |
| T5.3 | MSRS · survival · false · TG-only · E1_a0.7 | ci_hi | 0.15733957780369204 |
| T5.3 | MSRS · survival · false · TG-only · E1_a0.7 | n_units | 2305 |
| T5.3 | MSRS · survival · false · TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.3 | MSRS · survival · false · TG-only · E1_a0.7 | boot_unit | image |
| T5.4 | MSRS · survival · false · TG-only · E2c-R2 | survival | 0.2963123644251627 |
| T5.4 | MSRS · survival · false · TG-only · E2c-R2 | ci_lo | 0.26101958880098536 |
| T5.4 | MSRS · survival · false · TG-only · E2c-R2 | ci_hi | 0.3330454679657514 |
| T5.4 | MSRS · survival · false · TG-only · E2c-R2 | n_units | 2305 |
| T5.4 | MSRS · survival · false · TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.4 | MSRS · survival · false · TG-only · E2c-R2 | boot_unit | image |
| T5.5 | MSRS · survival · false · B-only · R2 | survival | 0.31943171402383136 |
| T5.5 | MSRS · survival · false · B-only · R2 | ci_lo | 0.28218443446723906 |
| T5.5 | MSRS · survival · false · B-only · R2 | ci_hi | 0.3582689108454591 |
| T5.5 | MSRS · survival · false · B-only · R2 | n_units | 4364 |
| T5.5 | MSRS · survival · false · B-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.5 | MSRS · survival · false · B-only · R2 | boot_unit | image |
| T5.6 | MSRS · survival · false · B-only · E1_a0.3 | survival | 0.096012832263978 |
| T5.6 | MSRS · survival · false · B-only · E1_a0.3 | ci_lo | 0.07947299465449334 |
| T5.6 | MSRS · survival · false · B-only · E1_a0.3 | ci_hi | 0.11313615608136154 |
| T5.6 | MSRS · survival · false · B-only · E1_a0.3 | n_units | 4364 |
| T5.6 | MSRS · survival · false · B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.6 | MSRS · survival · false · B-only · E1_a0.3 | boot_unit | image |
| T5.7 | MSRS · survival · false · B-only · E1_a0.7 | survival | 0.6118240146654446 |
| T5.7 | MSRS · survival · false · B-only · E1_a0.7 | ci_lo | 0.5795652473251646 |
| T5.7 | MSRS · survival · false · B-only · E1_a0.7 | ci_hi | 0.642617177471472 |
| T5.7 | MSRS · survival · false · B-only · E1_a0.7 | n_units | 4364 |
| T5.7 | MSRS · survival · false · B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.7 | MSRS · survival · false · B-only · E1_a0.7 | boot_unit | image |
| T5.8 | MSRS · survival · false · B-only · E2c-R2 | survival | 0.5025206232813932 |
| T5.8 | MSRS · survival · false · B-only · E2c-R2 | ci_lo | 0.4691370693824516 |
| T5.8 | MSRS · survival · false · B-only · E2c-R2 | ci_hi | 0.5357496442229222 |
| T5.8 | MSRS · survival · false · B-only · E2c-R2 | n_units | 4364 |
| T5.8 | MSRS · survival · false · B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.8 | MSRS · survival · false · B-only · E2c-R2 | boot_unit | image |
| T5.9 | MSRS · survival · false · both · R2 | survival | 0.8028571428571428 |
| T5.9 | MSRS · survival · false · both · R2 | ci_lo | 0.7544450626114908 |
| T5.9 | MSRS · survival · false · both · R2 | ci_hi | 0.8450952757433386 |
| T5.9 | MSRS · survival · false · both · R2 | n_units | 700 |
| T5.9 | MSRS · survival · false · both · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.9 | MSRS · survival · false · both · R2 | boot_unit | image |
| T5.10 | MSRS · survival · false · both · E1_a0.3 | survival | 0.8271428571428572 |
| T5.10 | MSRS · survival · false · both · E1_a0.3 | ci_lo | 0.7903457245951162 |
| T5.10 | MSRS · survival · false · both · E1_a0.3 | ci_hi | 0.8624210830653852 |
| T5.10 | MSRS · survival · false · both · E1_a0.3 | n_units | 700 |
| T5.10 | MSRS · survival · false · both · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.10 | MSRS · survival · false · both · E1_a0.3 | boot_unit | image |
| T5.11 | MSRS · survival · false · both · E1_a0.7 | survival | 0.8657142857142858 |
| T5.11 | MSRS · survival · false · both · E1_a0.7 | ci_lo | 0.8245462140198982 |
| T5.11 | MSRS · survival · false · both · E1_a0.7 | ci_hi | 0.9022841026455867 |
| T5.11 | MSRS · survival · false · both · E1_a0.7 | n_units | 700 |
| T5.11 | MSRS · survival · false · both · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.11 | MSRS · survival · false · both · E1_a0.7 | boot_unit | image |
| T5.12 | MSRS · survival · false · both · E2c-R2 | survival | 0.8285714285714286 |
| T5.12 | MSRS · survival · false · both · E2c-R2 | ci_lo | 0.7832897247760708 |
| T5.12 | MSRS · survival · false · both · E2c-R2 | ci_hi | 0.8686219481500126 |
| T5.12 | MSRS · survival · false · both · E2c-R2 | n_units | 700 |
| T5.12 | MSRS · survival · false · both · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.12 | MSRS · survival · false · both · E2c-R2 | boot_unit | image |
| T5.13 | MSRS · survival · real · TG-only · R2 | survival | 0.510250569476082 |
| T5.13 | MSRS · survival · real · TG-only · R2 | ci_lo | 0.4607793587235898 |
| T5.13 | MSRS · survival · real · TG-only · R2 | ci_hi | 0.5566797018448605 |
| T5.13 | MSRS · survival · real · TG-only · R2 | n_units | 2634 |
| T5.13 | MSRS · survival · real · TG-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.13 | MSRS · survival · real · TG-only · R2 | boot_unit | image |
| T5.14 | MSRS · survival · real · TG-only · E1_a0.3 | survival | 0.7266514806378133 |
| T5.14 | MSRS · survival · real · TG-only · E1_a0.3 | ci_lo | 0.6866711662210985 |
| T5.14 | MSRS · survival · real · TG-only · E1_a0.3 | ci_hi | 0.7587555886681631 |
| T5.14 | MSRS · survival · real · TG-only · E1_a0.3 | n_units | 2634 |
| T5.14 | MSRS · survival · real · TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.14 | MSRS · survival · real · TG-only · E1_a0.3 | boot_unit | image |
| T5.15 | MSRS · survival · real · TG-only · E1_a0.7 | survival | 0.2862566438876234 |
| T5.15 | MSRS · survival · real · TG-only · E1_a0.7 | ci_lo | 0.24426096619739582 |
| T5.15 | MSRS · survival · real · TG-only · E1_a0.7 | ci_hi | 0.3297944328907374 |
| T5.15 | MSRS · survival · real · TG-only · E1_a0.7 | n_units | 2634 |
| T5.15 | MSRS · survival · real · TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.15 | MSRS · survival · real · TG-only · E1_a0.7 | boot_unit | image |
| T5.16 | MSRS · survival · real · TG-only · E2c-R2 | survival | 0.4517843583902809 |
| T5.16 | MSRS · survival · real · TG-only · E2c-R2 | ci_lo | 0.405178657276893 |
| T5.16 | MSRS · survival · real · TG-only · E2c-R2 | ci_hi | 0.49866470530159385 |
| T5.16 | MSRS · survival · real · TG-only · E2c-R2 | n_units | 2634 |
| T5.16 | MSRS · survival · real · TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.16 | MSRS · survival · real · TG-only · E2c-R2 | boot_unit | image |
| T5.17 | MSRS · survival · real · B-only · R2 | survival | 0.5030720078643401 |
| T5.17 | MSRS · survival · real · B-only · R2 | ci_lo | 0.46557371108092155 |
| T5.17 | MSRS · survival · real · B-only · R2 | ci_hi | 0.5395259130952421 |
| T5.17 | MSRS · survival · real · B-only · R2 | n_units | 4069 |
| T5.17 | MSRS · survival · real · B-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.17 | MSRS · survival · real · B-only · R2 | boot_unit | image |
| T5.18 | MSRS · survival · real · B-only · E1_a0.3 | survival | 0.23715900712705826 |
| T5.18 | MSRS · survival · real · B-only · E1_a0.3 | ci_lo | 0.20728377838183562 |
| T5.18 | MSRS · survival · real · B-only · E1_a0.3 | ci_hi | 0.27049256789821385 |
| T5.18 | MSRS · survival · real · B-only · E1_a0.3 | n_units | 4069 |
| T5.18 | MSRS · survival · real · B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.18 | MSRS · survival · real · B-only · E1_a0.3 | boot_unit | image |
| T5.19 | MSRS · survival · real · B-only · E1_a0.7 | survival | 0.7594003440648808 |
| T5.19 | MSRS · survival · real · B-only · E1_a0.7 | ci_lo | 0.7333961890427932 |
| T5.19 | MSRS · survival · real · B-only · E1_a0.7 | ci_hi | 0.7852795459175054 |
| T5.19 | MSRS · survival · real · B-only · E1_a0.7 | n_units | 4069 |
| T5.19 | MSRS · survival · real · B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.19 | MSRS · survival · real · B-only · E1_a0.7 | boot_unit | image |
| T5.20 | MSRS · survival · real · B-only · E2c-R2 | survival | 0.6665028262472352 |
| T5.20 | MSRS · survival · real · B-only · E2c-R2 | ci_lo | 0.6317476210124264 |
| T5.20 | MSRS · survival · real · B-only · E2c-R2 | ci_hi | 0.6984193524970963 |
| T5.20 | MSRS · survival · real · B-only · E2c-R2 | n_units | 4069 |
| T5.20 | MSRS · survival · real · B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.20 | MSRS · survival · real · B-only · E2c-R2 | boot_unit | image |
| T5.21 | MSRS · survival · real · both · R2 | survival | 0.9797297297297297 |
| T5.21 | MSRS · survival · real · both · R2 | ci_lo | 0.9724980453205884 |
| T5.21 | MSRS · survival · real · both · R2 | ci_hi | 0.9863134657836644 |
| T5.21 | MSRS · survival · real · both · R2 | n_units | 2220 |
| T5.21 | MSRS · survival · real · both · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.21 | MSRS · survival · real · both · R2 | boot_unit | image |
| T5.22 | MSRS · survival · real · both · E1_a0.3 | survival | 0.9801801801801802 |
| T5.22 | MSRS · survival · real · both · E1_a0.3 | ci_lo | 0.9724997586872587 |
| T5.22 | MSRS · survival · real · both · E1_a0.3 | ci_hi | 0.9865992466477123 |
| T5.22 | MSRS · survival · real · both · E1_a0.3 | n_units | 2220 |
| T5.22 | MSRS · survival · real · both · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.22 | MSRS · survival · real · both · E1_a0.3 | boot_unit | image |
| T5.23 | MSRS · survival · real · both · E1_a0.7 | survival | 0.9837837837837838 |
| T5.23 | MSRS · survival · real · both · E1_a0.7 | ci_lo | 0.9770159799767515 |
| T5.23 | MSRS · survival · real · both · E1_a0.7 | ci_hi | 0.9899075786178251 |
| T5.23 | MSRS · survival · real · both · E1_a0.7 | n_units | 2220 |
| T5.23 | MSRS · survival · real · both · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.23 | MSRS · survival · real · both · E1_a0.7 | boot_unit | image |
| T5.24 | MSRS · survival · real · both · E2c-R2 | survival | 0.9833333333333333 |
| T5.24 | MSRS · survival · real · both · E2c-R2 | ci_lo | 0.9759472296582519 |
| T5.24 | MSRS · survival · real · both · E2c-R2 | ci_hi | 0.9893469625638435 |
| T5.24 | MSRS · survival · real · both · E2c-R2 | n_units | 2220 |
| T5.24 | MSRS · survival · real · both · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.24 | MSRS · survival · real · both · E2c-R2 | boot_unit | image |
| T5.25 | MSRS · diff both - TG-only · false · both - TG-only · R2 | survival | 0.4679330647660365 |
| T5.25 | MSRS · diff both - TG-only · false · both - TG-only · R2 | ci_lo | 0.42107397812999553 |
| T5.25 | MSRS · diff both - TG-only · false · both - TG-only · R2 | ci_hi | 0.5134644331200178 |
| T5.25 | MSRS · diff both - TG-only · false · both - TG-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.25 | MSRS · diff both - TG-only · false · both - TG-only · R2 | boot_unit | image |
| T5.26 | MSRS · diff both - B-only · false · both - B-only · R2 | survival | 0.48342542883331147 |
| T5.26 | MSRS · diff both - B-only · false · both - B-only · R2 | ci_lo | 0.4321961614523887 |
| T5.26 | MSRS · diff both - B-only · false · both - B-only · R2 | ci_hi | 0.5296707045182651 |
| T5.26 | MSRS · diff both - B-only · false · both - B-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.26 | MSRS · diff both - B-only · false · both - B-only · R2 | boot_unit | image |
| T5.27 | MSRS · diff both - single · false · both - single · R2 | survival | 0.478070818070818 |
| T5.27 | MSRS · diff both - single · false · both - single · R2 | ci_lo | 0.43217086864950016 |
| T5.27 | MSRS · diff both - single · false · both - single · R2 | ci_hi | 0.5180512771626173 |
| T5.27 | MSRS · diff both - single · false · both - single · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.27 | MSRS · diff both - single · false · both - single · R2 | boot_unit | image |
| T5.28 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.3 | survival | 0.24579795475674004 |
| T5.28 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_lo | 0.20467415601441338 |
| T5.28 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_hi | 0.2877098435654309 |
| T5.28 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.28 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.3 | boot_unit | image |
| T5.29 | MSRS · diff both - B-only · false · both - B-only · E1_a0.3 | survival | 0.7311300248788792 |
| T5.29 | MSRS · diff both - B-only · false · both - B-only · E1_a0.3 | ci_lo | 0.6941286496778825 |
| T5.29 | MSRS · diff both - B-only · false · both - B-only · E1_a0.3 | ci_hi | 0.7652513862743079 |
| T5.29 | MSRS · diff both - B-only · false · both - B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.29 | MSRS · diff both - B-only · false · both - B-only · E1_a0.3 | boot_unit | image |
| T5.30 | MSRS · diff both - single · false · both - single · E1_a0.3 | survival | 0.5633851723325408 |
| T5.30 | MSRS · diff both - single · false · both - single · E1_a0.3 | ci_lo | 0.5237586155838014 |
| T5.30 | MSRS · diff both - single · false · both - single · E1_a0.3 | ci_hi | 0.6007287774199843 |
| T5.30 | MSRS · diff both - single · false · both - single · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.30 | MSRS · diff both - single · false · both - single · E1_a0.3 | boot_unit | image |
| T5.31 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.7 | survival | 0.7329594050201426 |
| T5.31 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_lo | 0.6907899846116987 |
| T5.31 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_hi | 0.7719067493139832 |
| T5.31 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.31 | MSRS · diff both - TG-only · false · both - TG-only · E1_a0.7 | boot_unit | image |
| T5.32 | MSRS · diff both - B-only · false · both - B-only · E1_a0.7 | survival | 0.2538902710488412 |
| T5.32 | MSRS · diff both - B-only · false · both - B-only · E1_a0.7 | ci_lo | 0.21072017498850135 |
| T5.32 | MSRS · diff both - B-only · false · both - B-only · E1_a0.7 | ci_hi | 0.29419796882958626 |
| T5.32 | MSRS · diff both - B-only · false · both - B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.32 | MSRS · diff both - B-only · false · both - B-only · E1_a0.7 | boot_unit | image |
| T5.33 | MSRS · diff both - single · false · both - single · E1_a0.7 | survival | 0.4194704710494185 |
| T5.33 | MSRS · diff both - single · false · both - single · E1_a0.7 | ci_lo | 0.38091456531926493 |
| T5.33 | MSRS · diff both - single · false · both - single · E1_a0.7 | ci_hi | 0.45549611072804996 |
| T5.33 | MSRS · diff both - single · false · both - single · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.33 | MSRS · diff both - single · false · both - single · E1_a0.7 | boot_unit | image |
| T5.34 | MSRS · diff both - TG-only · false · both - TG-only · E2c-R2 | survival | 0.5322590641462659 |
| T5.34 | MSRS · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_lo | 0.48383659653165323 |
| T5.34 | MSRS · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_hi | 0.5778091217359137 |
| T5.34 | MSRS · diff both - TG-only · false · both - TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.34 | MSRS · diff both - TG-only · false · both - TG-only · E2c-R2 | boot_unit | image |
| T5.35 | MSRS · diff both - B-only · false · both - B-only · E2c-R2 | survival | 0.3260508052900354 |
| T5.35 | MSRS · diff both - B-only · false · both - B-only · E2c-R2 | ci_lo | 0.2792947540921918 |
| T5.35 | MSRS · diff both - B-only · false · both - B-only · E2c-R2 | ci_hi | 0.36910891747221786 |
| T5.35 | MSRS · diff both - B-only · false · both - B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.35 | MSRS · diff both - B-only · false · both - B-only · E2c-R2 | boot_unit | image |
| T5.36 | MSRS · diff both - single · false · both - single · E2c-R2 | survival | 0.39732236574341845 |
| T5.36 | MSRS · diff both - single · false · both - single · E2c-R2 | ci_lo | 0.3544979063612531 |
| T5.36 | MSRS · diff both - single · false · both - single · E2c-R2 | ci_hi | 0.43803238910144776 |
| T5.36 | MSRS · diff both - single · false · both - single · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.36 | MSRS · diff both - single · false · both - single · E2c-R2 | boot_unit | image |
| T5.37 | MSRS · diff both - TG-only · real · both - TG-only · R2 | survival | 0.46947916025364766 |
| T5.37 | MSRS · diff both - TG-only · real · both - TG-only · R2 | ci_lo | 0.42155364808452234 |
| T5.37 | MSRS · diff both - TG-only · real · both - TG-only · R2 | ci_hi | 0.5179683313889885 |
| T5.37 | MSRS · diff both - TG-only · real · both - TG-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.37 | MSRS · diff both - TG-only · real · both - TG-only · R2 | boot_unit | image |
| T5.38 | MSRS · diff both - B-only · real · both - B-only · R2 | survival | 0.47665772186538957 |
| T5.38 | MSRS · diff both - B-only · real · both - B-only · R2 | ci_lo | 0.44062774525245746 |
| T5.38 | MSRS · diff both - B-only · real · both - B-only · R2 | ci_hi | 0.5137799014847189 |
| T5.38 | MSRS · diff both - B-only · real · both - B-only · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.38 | MSRS · diff both - B-only · real · both - B-only · R2 | boot_unit | image |
| T5.39 | MSRS · diff both - single · real · both - single · R2 | survival | 0.4738368459463491 |
| T5.39 | MSRS · diff both - single · real · both - single · R2 | ci_lo | 0.44916629475821773 |
| T5.39 | MSRS · diff both - single · real · both - single · R2 | ci_hi | 0.49876405647136574 |
| T5.39 | MSRS · diff both - single · real · both - single · R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.39 | MSRS · diff both - single · real · both - single · R2 | boot_unit | image |
| T5.40 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.3 | survival | 0.2535286995423669 |
| T5.40 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_lo | 0.22001672449420845 |
| T5.40 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_hi | 0.2939190816949769 |
| T5.40 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.40 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.3 | boot_unit | image |
| T5.41 | MSRS · diff both - B-only · real · both - B-only · E1_a0.3 | survival | 0.7430211730531219 |
| T5.41 | MSRS · diff both - B-only · real · both - B-only · E1_a0.3 | ci_lo | 0.7086912648113135 |
| T5.41 | MSRS · diff both - B-only · real · both - B-only · E1_a0.3 | ci_hi | 0.7721743372305161 |
| T5.41 | MSRS · diff both - B-only · real · both - B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.41 | MSRS · diff both - B-only · real · both - B-only · E1_a0.3 | boot_unit | image |
| T5.42 | MSRS · diff both - single · real · both - single · E1_a0.3 | survival | 0.5506710051839099 |
| T5.42 | MSRS · diff both - single · real · both - single · E1_a0.3 | ci_lo | 0.5212849303169069 |
| T5.42 | MSRS · diff both - single · real · both - single · E1_a0.3 | ci_hi | 0.5799571050449891 |
| T5.42 | MSRS · diff both - single · real · both - single · E1_a0.3 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.42 | MSRS · diff both - single · real · both - single · E1_a0.3 | boot_unit | image |
| T5.43 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.7 | survival | 0.6975271398961604 |
| T5.43 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_lo | 0.6539680147586879 |
| T5.43 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_hi | 0.7393741278165646 |
| T5.43 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.43 | MSRS · diff both - TG-only · real · both - TG-only · E1_a0.7 | boot_unit | image |
| T5.44 | MSRS · diff both - B-only · real · both - B-only · E1_a0.7 | survival | 0.22438343971890307 |
| T5.44 | MSRS · diff both - B-only · real · both - B-only · E1_a0.7 | ci_lo | 0.19867547388690493 |
| T5.44 | MSRS · diff both - B-only · real · both - B-only · E1_a0.7 | ci_hi | 0.25018668337344374 |
| T5.44 | MSRS · diff both - B-only · real · both - B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.44 | MSRS · diff both - B-only · real · both - B-only · E1_a0.7 | boot_unit | image |
| T5.45 | MSRS · diff both - single · real · both - single · E1_a0.7 | survival | 0.4103092201555577 |
| T5.45 | MSRS · diff both - single · real · both - single · E1_a0.7 | ci_lo | 0.384210524059565 |
| T5.45 | MSRS · diff both - single · real · both - single · E1_a0.7 | ci_hi | 0.4376682659634275 |
| T5.45 | MSRS · diff both - single · real · both - single · E1_a0.7 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.45 | MSRS · diff both - single · real · both - single · E1_a0.7 | boot_unit | image |
| T5.46 | MSRS · diff both - TG-only · real · both - TG-only · E2c-R2 | survival | 0.5315489749430524 |
| T5.46 | MSRS · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_lo | 0.4859972388503169 |
| T5.46 | MSRS · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_hi | 0.576971163617162 |
| T5.46 | MSRS · diff both - TG-only · real · both - TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.46 | MSRS · diff both - TG-only · real · both - TG-only · E2c-R2 | boot_unit | image |
| T5.47 | MSRS · diff both - B-only · real · both - B-only · E2c-R2 | survival | 0.31683050708609806 |
| T5.47 | MSRS · diff both - B-only · real · both - B-only · E2c-R2 | ci_lo | 0.2843908849692525 |
| T5.47 | MSRS · diff both - B-only · real · both - B-only · E2c-R2 | ci_hi | 0.3513513919900654 |
| T5.47 | MSRS · diff both - B-only · real · both - B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.47 | MSRS · diff both - B-only · real · both - B-only · E2c-R2 | boot_unit | image |
| T5.48 | MSRS · diff both - single · real · both - single · E2c-R2 | survival | 0.40120592769406727 |
| T5.48 | MSRS · diff both - single · real · both - single · E2c-R2 | ci_lo | 0.3782477060811696 |
| T5.48 | MSRS · diff both - single · real · both - single · E2c-R2 | ci_hi | 0.4264613406734276 |
| T5.48 | MSRS · diff both - single · real · both - single · E2c-R2 | seeds | 42 43 44 45 46 47 48 49 50 51 |
| T5.48 | MSRS · diff both - single · real · both - single · E2c-R2 | boot_unit | image |
| T5.49 | FMB-ALL · TG10 · survival · false · TG-only · R2 | survival | 0.4338349766476388 |
| T5.49 | FMB-ALL · TG10 · survival · false · TG-only · R2 | ci_lo | 0.4076740059771782 |
| T5.49 | FMB-ALL · TG10 · survival · false · TG-only · R2 | ci_hi | 0.45963157604117233 |
| T5.49 | FMB-ALL · TG10 · survival · false · TG-only · R2 | n_units | 5781 |
| T5.49 | FMB-ALL · TG10 · survival · false · TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.49 | FMB-ALL · TG10 · survival · false · TG-only · R2 | boot_unit | image |
| T5.50 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.3 | survival | 0.6990140114167099 |
| T5.50 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.3 | ci_lo | 0.677278730445029 |
| T5.50 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.3 | ci_hi | 0.720074692771966 |
| T5.50 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.3 | n_units | 5781 |
| T5.50 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.50 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.3 | boot_unit | image |
| T5.51 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.7 | survival | 0.1702127659574468 |
| T5.51 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.7 | ci_lo | 0.1499021957840448 |
| T5.51 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.7 | ci_hi | 0.19138745727867598 |
| T5.51 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.7 | n_units | 5781 |
| T5.51 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.51 | FMB-ALL · TG10 · survival · false · TG-only · E1_a0.7 | boot_unit | image |
| T5.52 | FMB-ALL · TG10 · survival · false · TG-only · E2c-R2 | survival | 0.4262238367064522 |
| T5.52 | FMB-ALL · TG10 · survival · false · TG-only · E2c-R2 | ci_lo | 0.399614737329365 |
| T5.52 | FMB-ALL · TG10 · survival · false · TG-only · E2c-R2 | ci_hi | 0.4527182603678001 |
| T5.52 | FMB-ALL · TG10 · survival · false · TG-only · E2c-R2 | n_units | 5781 |
| T5.52 | FMB-ALL · TG10 · survival · false · TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.52 | FMB-ALL · TG10 · survival · false · TG-only · E2c-R2 | boot_unit | image |
| T5.53 | FMB-ALL · TG10 · survival · false · TG-only · E8_k3 | survival | 0.45147898287493515 |
| T5.53 | FMB-ALL · TG10 · survival · false · TG-only · E8_k3 | ci_lo | 0.42464346438171113 |
| T5.53 | FMB-ALL · TG10 · survival · false · TG-only · E8_k3 | ci_hi | 0.47695837865352186 |
| T5.53 | FMB-ALL · TG10 · survival · false · TG-only · E8_k3 | n_units | 5781 |
| T5.53 | FMB-ALL · TG10 · survival · false · TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.53 | FMB-ALL · TG10 · survival · false · TG-only · E8_k3 | boot_unit | image |
| T5.54 | FMB-ALL · TG10 · survival · false · B-only · R2 | survival | 0.12141992739007665 |
| T5.54 | FMB-ALL · TG10 · survival · false · B-only · R2 | ci_lo | 0.09431752114164904 |
| T5.54 | FMB-ALL · TG10 · survival · false · B-only · R2 | ci_hi | 0.15270560500846656 |
| T5.54 | FMB-ALL · TG10 · survival · false · B-only · R2 | n_units | 2479 |
| T5.54 | FMB-ALL · TG10 · survival · false · B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.54 | FMB-ALL · TG10 · survival · false · B-only · R2 | boot_unit | image |
| T5.55 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.3 | survival | 0.03670835014118596 |
| T5.55 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.3 | ci_lo | 0.026696137288334285 |
| T5.55 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.3 | ci_hi | 0.04726208359891827 |
| T5.55 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.3 | n_units | 2479 |
| T5.55 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.55 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.3 | boot_unit | image |
| T5.56 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.7 | survival | 0.3533682936668011 |
| T5.56 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.7 | ci_lo | 0.30923354427297667 |
| T5.56 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.7 | ci_hi | 0.39845571742591396 |
| T5.56 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.7 | n_units | 2479 |
| T5.56 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.56 | FMB-ALL · TG10 · survival · false · B-only · E1_a0.7 | boot_unit | image |
| T5.57 | FMB-ALL · TG10 · survival · false · B-only · E2c-R2 | survival | 0.35619201290843083 |
| T5.57 | FMB-ALL · TG10 · survival · false · B-only · E2c-R2 | ci_lo | 0.32345539115405214 |
| T5.57 | FMB-ALL · TG10 · survival · false · B-only · E2c-R2 | ci_hi | 0.3917235651918231 |
| T5.57 | FMB-ALL · TG10 · survival · false · B-only · E2c-R2 | n_units | 2479 |
| T5.57 | FMB-ALL · TG10 · survival · false · B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.57 | FMB-ALL · TG10 · survival · false · B-only · E2c-R2 | boot_unit | image |
| T5.58 | FMB-ALL · TG10 · survival · false · B-only · E8_k3 | survival | 0.15248083904800322 |
| T5.58 | FMB-ALL · TG10 · survival · false · B-only · E8_k3 | ci_lo | 0.12362713545153192 |
| T5.58 | FMB-ALL · TG10 · survival · false · B-only · E8_k3 | ci_hi | 0.18434263635671871 |
| T5.58 | FMB-ALL · TG10 · survival · false · B-only · E8_k3 | n_units | 2479 |
| T5.58 | FMB-ALL · TG10 · survival · false · B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.58 | FMB-ALL · TG10 · survival · false · B-only · E8_k3 | boot_unit | image |
| T5.59 | FMB-ALL · TG10 · survival · false · both · R2 | survival | 0.8533834586466166 |
| T5.59 | FMB-ALL · TG10 · survival · false · both · R2 | ci_lo | 0.8167423365270501 |
| T5.59 | FMB-ALL · TG10 · survival · false · both · R2 | ci_hi | 0.8865056604845812 |
| T5.59 | FMB-ALL · TG10 · survival · false · both · R2 | n_units | 798 |
| T5.59 | FMB-ALL · TG10 · survival · false · both · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.59 | FMB-ALL · TG10 · survival · false · both · R2 | boot_unit | image |
| T5.60 | FMB-ALL · TG10 · survival · false · both · E1_a0.3 | survival | 0.9273182957393483 |
| T5.60 | FMB-ALL · TG10 · survival · false · both · E1_a0.3 | ci_lo | 0.9018285486560005 |
| T5.60 | FMB-ALL · TG10 · survival · false · both · E1_a0.3 | ci_hi | 0.950186918786352 |
| T5.60 | FMB-ALL · TG10 · survival · false · both · E1_a0.3 | n_units | 798 |
| T5.60 | FMB-ALL · TG10 · survival · false · both · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.60 | FMB-ALL · TG10 · survival · false · both · E1_a0.3 | boot_unit | image |
| T5.61 | FMB-ALL · TG10 · survival · false · both · E1_a0.7 | survival | 0.8421052631578947 |
| T5.61 | FMB-ALL · TG10 · survival · false · both · E1_a0.7 | ci_lo | 0.8044898292443955 |
| T5.61 | FMB-ALL · TG10 · survival · false · both · E1_a0.7 | ci_hi | 0.8775744444313384 |
| T5.61 | FMB-ALL · TG10 · survival · false · both · E1_a0.7 | n_units | 798 |
| T5.61 | FMB-ALL · TG10 · survival · false · both · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.61 | FMB-ALL · TG10 · survival · false · both · E1_a0.7 | boot_unit | image |
| T5.62 | FMB-ALL · TG10 · survival · false · both · E2c-R2 | survival | 0.8759398496240601 |
| T5.62 | FMB-ALL · TG10 · survival · false · both · E2c-R2 | ci_lo | 0.8451347473547398 |
| T5.62 | FMB-ALL · TG10 · survival · false · both · E2c-R2 | ci_hi | 0.9050850223216227 |
| T5.62 | FMB-ALL · TG10 · survival · false · both · E2c-R2 | n_units | 798 |
| T5.62 | FMB-ALL · TG10 · survival · false · both · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.62 | FMB-ALL · TG10 · survival · false · both · E2c-R2 | boot_unit | image |
| T5.63 | FMB-ALL · TG10 · survival · false · both · E8_k3 | survival | 0.8521303258145363 |
| T5.63 | FMB-ALL · TG10 · survival · false · both · E8_k3 | ci_lo | 0.8156414675700305 |
| T5.63 | FMB-ALL · TG10 · survival · false · both · E8_k3 | ci_hi | 0.8839331050520566 |
| T5.63 | FMB-ALL · TG10 · survival · false · both · E8_k3 | n_units | 798 |
| T5.63 | FMB-ALL · TG10 · survival · false · both · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.63 | FMB-ALL · TG10 · survival · false · both · E8_k3 | boot_unit | image |
| T5.64 | FMB-ALL · TG10 · survival · real · TG-only · R2 | survival | 0.41537835638730675 |
| T5.64 | FMB-ALL · TG10 · survival · real · TG-only · R2 | ci_lo | 0.3737241509597708 |
| T5.64 | FMB-ALL · TG10 · survival · real · TG-only · R2 | ci_hi | 0.45213303494017426 |
| T5.64 | FMB-ALL · TG10 · survival · real · TG-only · R2 | n_units | 2458 |
| T5.64 | FMB-ALL · TG10 · survival · real · TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.64 | FMB-ALL · TG10 · survival · real · TG-only · R2 | boot_unit | image |
| T5.65 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.3 | survival | 0.661106590724166 |
| T5.65 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.3 | ci_lo | 0.6274049767988051 |
| T5.65 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.3 | ci_hi | 0.6924457274209164 |
| T5.65 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.3 | n_units | 2458 |
| T5.65 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.65 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.3 | boot_unit | image |
| T5.66 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.7 | survival | 0.1920260374288039 |
| T5.66 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.7 | ci_lo | 0.16125077258814263 |
| T5.66 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.7 | ci_hi | 0.22156673448361303 |
| T5.66 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.7 | n_units | 2458 |
| T5.66 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.66 | FMB-ALL · TG10 · survival · real · TG-only · E1_a0.7 | boot_unit | image |
| T5.67 | FMB-ALL · TG10 · survival · real · TG-only · E2c-R2 | survival | 0.403580146460537 |
| T5.67 | FMB-ALL · TG10 · survival · real · TG-only · E2c-R2 | ci_lo | 0.3632043815582548 |
| T5.67 | FMB-ALL · TG10 · survival · real · TG-only · E2c-R2 | ci_hi | 0.44184743736056453 |
| T5.67 | FMB-ALL · TG10 · survival · real · TG-only · E2c-R2 | n_units | 2458 |
| T5.67 | FMB-ALL · TG10 · survival · real · TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.67 | FMB-ALL · TG10 · survival · real · TG-only · E2c-R2 | boot_unit | image |
| T5.68 | FMB-ALL · TG10 · survival · real · TG-only · E8_k3 | survival | 0.43653376729048005 |
| T5.68 | FMB-ALL · TG10 · survival · real · TG-only · E8_k3 | ci_lo | 0.393508978869076 |
| T5.68 | FMB-ALL · TG10 · survival · real · TG-only · E8_k3 | ci_hi | 0.47445298478793124 |
| T5.68 | FMB-ALL · TG10 · survival · real · TG-only · E8_k3 | n_units | 2458 |
| T5.68 | FMB-ALL · TG10 · survival · real · TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.68 | FMB-ALL · TG10 · survival · real · TG-only · E8_k3 | boot_unit | image |
| T5.69 | FMB-ALL · TG10 · survival · real · B-only · R2 | survival | 0.1755150554675119 |
| T5.69 | FMB-ALL · TG10 · survival · real · B-only · R2 | ci_lo | 0.1432337906691937 |
| T5.69 | FMB-ALL · TG10 · survival · real · B-only · R2 | ci_hi | 0.20928780653891935 |
| T5.69 | FMB-ALL · TG10 · survival · real · B-only · R2 | n_units | 2524 |
| T5.69 | FMB-ALL · TG10 · survival · real · B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.69 | FMB-ALL · TG10 · survival · real · B-only · R2 | boot_unit | image |
| T5.70 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.3 | survival | 0.06854199683042789 |
| T5.70 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.3 | ci_lo | 0.05182365201021918 |
| T5.70 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.3 | ci_hi | 0.08692156728667706 |
| T5.70 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.3 | n_units | 2524 |
| T5.70 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.70 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.3 | boot_unit | image |
| T5.71 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.7 | survival | 0.47820919175911253 |
| T5.71 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.7 | ci_lo | 0.4327533761571231 |
| T5.71 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.7 | ci_hi | 0.5225829703130578 |
| T5.71 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.7 | n_units | 2524 |
| T5.71 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.71 | FMB-ALL · TG10 · survival · real · B-only · E1_a0.7 | boot_unit | image |
| T5.72 | FMB-ALL · TG10 · survival · real · B-only · E2c-R2 | survival | 0.3886687797147385 |
| T5.72 | FMB-ALL · TG10 · survival · real · B-only · E2c-R2 | ci_lo | 0.34755427161119934 |
| T5.72 | FMB-ALL · TG10 · survival · real · B-only · E2c-R2 | ci_hi | 0.42838443043411545 |
| T5.72 | FMB-ALL · TG10 · survival · real · B-only · E2c-R2 | n_units | 2524 |
| T5.72 | FMB-ALL · TG10 · survival · real · B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.72 | FMB-ALL · TG10 · survival · real · B-only · E2c-R2 | boot_unit | image |
| T5.73 | FMB-ALL · TG10 · survival · real · B-only · E8_k3 | survival | 0.21949286846275753 |
| T5.73 | FMB-ALL · TG10 · survival · real · B-only · E8_k3 | ci_lo | 0.1838167414360916 |
| T5.73 | FMB-ALL · TG10 · survival · real · B-only · E8_k3 | ci_hi | 0.25562676490083613 |
| T5.73 | FMB-ALL · TG10 · survival · real · B-only · E8_k3 | n_units | 2524 |
| T5.73 | FMB-ALL · TG10 · survival · real · B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.73 | FMB-ALL · TG10 · survival · real · B-only · E8_k3 | boot_unit | image |
| T5.74 | FMB-ALL · TG10 · survival · real · both · R2 | survival | 0.9169675090252708 |
| T5.74 | FMB-ALL · TG10 · survival · real · both · R2 | ci_lo | 0.8817997993604615 |
| T5.74 | FMB-ALL · TG10 · survival · real · both · R2 | ci_hi | 0.9432626987137488 |
| T5.74 | FMB-ALL · TG10 · survival · real · both · R2 | n_units | 554 |
| T5.74 | FMB-ALL · TG10 · survival · real · both · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.74 | FMB-ALL · TG10 · survival · real · both · R2 | boot_unit | image |
| T5.75 | FMB-ALL · TG10 · survival · real · both · E1_a0.3 | survival | 0.9223826714801444 |
| T5.75 | FMB-ALL · TG10 · survival · real · both · E1_a0.3 | ci_lo | 0.89045815383126 |
| T5.75 | FMB-ALL · TG10 · survival · real · both · E1_a0.3 | ci_hi | 0.9469039588295635 |
| T5.75 | FMB-ALL · TG10 · survival · real · both · E1_a0.3 | n_units | 554 |
| T5.75 | FMB-ALL · TG10 · survival · real · both · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.75 | FMB-ALL · TG10 · survival · real · both · E1_a0.3 | boot_unit | image |
| T5.76 | FMB-ALL · TG10 · survival · real · both · E1_a0.7 | survival | 0.9332129963898917 |
| T5.76 | FMB-ALL · TG10 · survival · real · both · E1_a0.7 | ci_lo | 0.9019865067466267 |
| T5.76 | FMB-ALL · TG10 · survival · real · both · E1_a0.7 | ci_hi | 0.9583423913043478 |
| T5.76 | FMB-ALL · TG10 · survival · real · both · E1_a0.7 | n_units | 554 |
| T5.76 | FMB-ALL · TG10 · survival · real · both · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.76 | FMB-ALL · TG10 · survival · real · both · E1_a0.7 | boot_unit | image |
| T5.77 | FMB-ALL · TG10 · survival · real · both · E2c-R2 | survival | 0.924187725631769 |
| T5.77 | FMB-ALL · TG10 · survival · real · both · E2c-R2 | ci_lo | 0.8932719570718826 |
| T5.77 | FMB-ALL · TG10 · survival · real · both · E2c-R2 | ci_hi | 0.9471854939158761 |
| T5.77 | FMB-ALL · TG10 · survival · real · both · E2c-R2 | n_units | 554 |
| T5.77 | FMB-ALL · TG10 · survival · real · both · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.77 | FMB-ALL · TG10 · survival · real · both · E2c-R2 | boot_unit | image |
| T5.78 | FMB-ALL · TG10 · survival · real · both · E8_k3 | survival | 0.9151624548736462 |
| T5.78 | FMB-ALL · TG10 · survival · real · both · E8_k3 | ci_lo | 0.8794650423728814 |
| T5.78 | FMB-ALL · TG10 · survival · real · both · E8_k3 | ci_hi | 0.9415944263564779 |
| T5.78 | FMB-ALL · TG10 · survival · real · both · E8_k3 | n_units | 554 |
| T5.78 | FMB-ALL · TG10 · survival · real · both · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.78 | FMB-ALL · TG10 · survival · real · both · E8_k3 | boot_unit | image |
| T5.79 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · R2 | survival | 0.41954848199897776 |
| T5.79 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · R2 | ci_lo | 0.377754505225487 |
| T5.79 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · R2 | ci_hi | 0.4573397313294979 |
| T5.79 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.79 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · R2 | boot_unit | image |
| T5.80 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · R2 | survival | 0.7319635312565399 |
| T5.80 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · R2 | ci_lo | 0.686519815031088 |
| T5.80 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · R2 | ci_hi | 0.7722064737132529 |
| T5.80 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.80 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · R2 | boot_unit | image |
| T5.81 | FMB-ALL · TG10 · diff both - single · false · both - single · R2 | survival | 0.513310819421435 |
| T5.81 | FMB-ALL · TG10 · diff both - single · false · both - single · R2 | ci_lo | 0.47456596483448643 |
| T5.81 | FMB-ALL · TG10 · diff both - single · false · both - single · R2 | ci_hi | 0.5484538485097225 |
| T5.81 | FMB-ALL · TG10 · diff both - single · false · both - single · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.81 | FMB-ALL · TG10 · diff both - single · false · both - single · R2 | boot_unit | image |
| T5.82 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.3 | survival | 0.22830428432263838 |
| T5.82 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_lo | 0.19636214157132928 |
| T5.82 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_hi | 0.2581478371554586 |
| T5.82 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.82 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.3 | boot_unit | image |
| T5.83 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.3 | survival | 0.8906099455981623 |
| T5.83 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.3 | ci_lo | 0.8641735256943566 |
| T5.83 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.3 | ci_hi | 0.9138088088312747 |
| T5.83 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.83 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.3 | boot_unit | image |
| T5.84 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.3 | survival | 0.427076164988743 |
| T5.84 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.3 | ci_lo | 0.39092727507492764 |
| T5.84 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.3 | ci_hi | 0.4592145329985676 |
| T5.84 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.84 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.3 | boot_unit | image |
| T5.85 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.7 | survival | 0.6718924972004479 |
| T5.85 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_lo | 0.6316934819271144 |
| T5.85 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_hi | 0.7096702879931039 |
| T5.85 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.85 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E1_a0.7 | boot_unit | image |
| T5.86 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.7 | survival | 0.4887369694910936 |
| T5.86 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.7 | ci_lo | 0.43017195591158974 |
| T5.86 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.7 | ci_hi | 0.5421769770254578 |
| T5.86 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.86 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E1_a0.7 | boot_unit | image |
| T5.87 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.7 | survival | 0.6169236650949407 |
| T5.87 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.7 | ci_lo | 0.5753594484124622 |
| T5.87 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.7 | ci_hi | 0.6542692075701936 |
| T5.87 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.87 | FMB-ALL · TG10 · diff both - single · false · both - single · E1_a0.7 | boot_unit | image |
| T5.88 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E2c-R2 | survival | 0.44971601291760793 |
| T5.88 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_lo | 0.4107205095930468 |
| T5.88 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_hi | 0.4845461427283388 |
| T5.88 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.88 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E2c-R2 | boot_unit | image |
| T5.89 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E2c-R2 | survival | 0.5197478367156293 |
| T5.89 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E2c-R2 | ci_lo | 0.4743546574821382 |
| T5.89 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E2c-R2 | ci_hi | 0.5628452818618561 |
| T5.89 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.89 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E2c-R2 | boot_unit | image |
| T5.90 | FMB-ALL · TG10 · diff both - single · false · both - single · E2c-R2 | survival | 0.4707340384860456 |
| T5.90 | FMB-ALL · TG10 · diff both - single · false · both - single · E2c-R2 | ci_lo | 0.43741921160198666 |
| T5.90 | FMB-ALL · TG10 · diff both - single · false · both - single · E2c-R2 | ci_hi | 0.5020844361609329 |
| T5.90 | FMB-ALL · TG10 · diff both - single · false · both - single · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.90 | FMB-ALL · TG10 · diff both - single · false · both - single · E2c-R2 | boot_unit | image |
| T5.91 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E8_k3 | survival | 0.40065134293960114 |
| T5.91 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E8_k3 | ci_lo | 0.35945116813780975 |
| T5.91 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E8_k3 | ci_hi | 0.4386889161548462 |
| T5.91 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.91 | FMB-ALL · TG10 · diff both - TG-only · false · both - TG-only · E8_k3 | boot_unit | image |
| T5.92 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E8_k3 | survival | 0.699649486766533 |
| T5.92 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E8_k3 | ci_lo | 0.6540375804391062 |
| T5.92 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E8_k3 | ci_hi | 0.7411244134644509 |
| T5.92 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.92 | FMB-ALL · TG10 · diff both - B-only · false · both - B-only · E8_k3 | boot_unit | image |
| T5.93 | FMB-ALL · TG10 · diff both - single · false · both - single · E8_k3 | survival | 0.4903869844101779 |
| T5.93 | FMB-ALL · TG10 · diff both - single · false · both - single · E8_k3 | ci_lo | 0.45236133088098585 |
| T5.93 | FMB-ALL · TG10 · diff both - single · false · both - single · E8_k3 | ci_hi | 0.52466602548622 |
| T5.93 | FMB-ALL · TG10 · diff both - single · false · both - single · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.93 | FMB-ALL · TG10 · diff both - single · false · both - single · E8_k3 | boot_unit | image |
| T5.94 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · R2 | survival | 0.5015891526379641 |
| T5.94 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · R2 | ci_lo | 0.45539154902646967 |
| T5.94 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · R2 | ci_hi | 0.548410521438243 |
| T5.94 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.94 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · R2 | boot_unit | image |
| T5.95 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · R2 | survival | 0.7414524535577589 |
| T5.95 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · R2 | ci_lo | 0.6965362476989542 |
| T5.95 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · R2 | ci_hi | 0.7819910191131563 |
| T5.95 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.95 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · R2 | boot_unit | image |
| T5.96 | FMB-ALL · TG10 · diff both - single · real · both - single · R2 | survival | 0.6231096206270372 |
| T5.96 | FMB-ALL · TG10 · diff both - single · real · both - single · R2 | ci_lo | 0.5838692815572086 |
| T5.96 | FMB-ALL · TG10 · diff both - single · real · both - single · R2 | ci_hi | 0.6567778025149861 |
| T5.96 | FMB-ALL · TG10 · diff both - single · real · both - single · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.96 | FMB-ALL · TG10 · diff both - single · real · both - single · R2 | boot_unit | image |
| T5.97 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.3 | survival | 0.2612760807559784 |
| T5.97 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_lo | 0.22120002791096172 |
| T5.97 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_hi | 0.30012618942579733 |
| T5.97 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.97 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.3 | boot_unit | image |
| T5.98 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.3 | survival | 0.8538406746497165 |
| T5.98 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.3 | ci_lo | 0.8179467926604762 |
| T5.98 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.3 | ci_hi | 0.8848591364901214 |
| T5.98 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.98 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.3 | boot_unit | image |
| T5.99 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.3 | survival | 0.5614834342260295 |
| T5.99 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.3 | ci_lo | 0.521495867273924 |
| T5.99 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.3 | ci_hi | 0.5992538326614648 |
| T5.99 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.99 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.3 | boot_unit | image |
| T5.100 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.7 | survival | 0.7411869589610879 |
| T5.100 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_lo | 0.6993156639728996 |
| T5.100 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_hi | 0.7812312568810731 |
| T5.100 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.100 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E1_a0.7 | boot_unit | image |
| T5.101 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.7 | survival | 0.4550038046307792 |
| T5.101 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.7 | ci_lo | 0.40405858102813547 |
| T5.101 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.7 | ci_hi | 0.5046179429384252 |
| T5.101 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.101 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E1_a0.7 | boot_unit | image |
| T5.102 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.7 | survival | 0.5961997486982016 |
| T5.102 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.7 | ci_lo | 0.5560323029821556 |
| T5.102 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.7 | ci_hi | 0.6357614195205948 |
| T5.102 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.102 | FMB-ALL · TG10 · diff both - single · real · both - single · E1_a0.7 | boot_unit | image |
| T5.103 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E2c-R2 | survival | 0.5206075791712319 |
| T5.103 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_lo | 0.47731028466400705 |
| T5.103 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_hi | 0.5653312225348988 |
| T5.103 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.103 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E2c-R2 | boot_unit | image |
| T5.104 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E2c-R2 | survival | 0.5355189459170304 |
| T5.104 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E2c-R2 | ci_lo | 0.49375962863839046 |
| T5.104 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E2c-R2 | ci_hi | 0.5787768611345753 |
| T5.104 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.104 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E2c-R2 | boot_unit | image |
| T5.105 | FMB-ALL · TG10 · diff both - single · real · both - single · E2c-R2 | survival | 0.5281620331387943 |
| T5.105 | FMB-ALL · TG10 · diff both - single · real · both - single · E2c-R2 | ci_lo | 0.49393936503710467 |
| T5.105 | FMB-ALL · TG10 · diff both - single · real · both - single · E2c-R2 | ci_hi | 0.5604773463489424 |
| T5.105 | FMB-ALL · TG10 · diff both - single · real · both - single · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.105 | FMB-ALL · TG10 · diff both - single · real · both - single · E2c-R2 | boot_unit | image |
| T5.106 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E8_k3 | survival | 0.4786286875831662 |
| T5.106 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E8_k3 | ci_lo | 0.43031635150389985 |
| T5.106 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E8_k3 | ci_hi | 0.5259817946839866 |
| T5.106 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.106 | FMB-ALL · TG10 · diff both - TG-only · real · both - TG-only · E8_k3 | boot_unit | image |
| T5.107 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E8_k3 | survival | 0.6956695864108887 |
| T5.107 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E8_k3 | ci_lo | 0.6496448858680975 |
| T5.107 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E8_k3 | ci_hi | 0.7385919999490423 |
| T5.107 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.107 | FMB-ALL · TG10 · diff both - B-only · real · both - B-only · E8_k3 | boot_unit | image |
| T5.108 | FMB-ALL · TG10 · diff both - single · real · both - single · E8_k3 | survival | 0.5885867824529316 |
| T5.108 | FMB-ALL · TG10 · diff both - single · real · both - single · E8_k3 | ci_lo | 0.5486393659692154 |
| T5.108 | FMB-ALL · TG10 · diff both - single · real · both - single · E8_k3 | ci_hi | 0.6237702079477194 |
| T5.108 | FMB-ALL · TG10 · diff both - single · real · both - single · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.108 | FMB-ALL · TG10 · diff both - single · real · both - single · E8_k3 | boot_unit | image |
| T5.109 | FMB-ALL · TG7 · survival · false · TG-only · R2 | survival | 0.22789843988987457 |
| T5.109 | FMB-ALL · TG7 · survival · false · TG-only · R2 | ci_lo | 0.19780816312568614 |
| T5.109 | FMB-ALL · TG7 · survival · false · TG-only · R2 | ci_hi | 0.26084887893766734 |
| T5.109 | FMB-ALL · TG7 · survival · false · TG-only · R2 | n_units | 3269 |
| T5.109 | FMB-ALL · TG7 · survival · false · TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.109 | FMB-ALL · TG7 · survival · false · TG-only · R2 | boot_unit | image |
| T5.110 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.3 | survival | 0.5472621596818599 |
| T5.110 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.3 | ci_lo | 0.515281411173835 |
| T5.110 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.3 | ci_hi | 0.5829465611083622 |
| T5.110 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.3 | n_units | 3269 |
| T5.110 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.110 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.3 | boot_unit | image |
| T5.111 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.7 | survival | 0.07525237075558275 |
| T5.111 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.7 | ci_lo | 0.060008367467175396 |
| T5.111 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.7 | ci_hi | 0.09199698194408405 |
| T5.111 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.7 | n_units | 3269 |
| T5.111 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.111 | FMB-ALL · TG7 · survival · false · TG-only · E1_a0.7 | boot_unit | image |
| T5.112 | FMB-ALL · TG7 · survival · false · TG-only · E2c-R2 | survival | 0.2190272254512083 |
| T5.112 | FMB-ALL · TG7 · survival · false · TG-only · E2c-R2 | ci_lo | 0.18850001966985433 |
| T5.112 | FMB-ALL · TG7 · survival · false · TG-only · E2c-R2 | ci_hi | 0.251554100499211 |
| T5.112 | FMB-ALL · TG7 · survival · false · TG-only · E2c-R2 | n_units | 3269 |
| T5.112 | FMB-ALL · TG7 · survival · false · TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.112 | FMB-ALL · TG7 · survival · false · TG-only · E2c-R2 | boot_unit | image |
| T5.113 | FMB-ALL · TG7 · survival · false · TG-only · E8_k3 | survival | 0.28173753441419397 |
| T5.113 | FMB-ALL · TG7 · survival · false · TG-only · E8_k3 | ci_lo | 0.25144332104719563 |
| T5.113 | FMB-ALL · TG7 · survival · false · TG-only · E8_k3 | ci_hi | 0.3138050774592305 |
| T5.113 | FMB-ALL · TG7 · survival · false · TG-only · E8_k3 | n_units | 3269 |
| T5.113 | FMB-ALL · TG7 · survival · false · TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.113 | FMB-ALL · TG7 · survival · false · TG-only · E8_k3 | boot_unit | image |
| T5.114 | FMB-ALL · TG7 · survival · false · B-only · R2 | survival | 0.11463308727746417 |
| T5.114 | FMB-ALL · TG7 · survival · false · B-only · R2 | ci_lo | 0.08889696387126046 |
| T5.114 | FMB-ALL · TG7 · survival · false · B-only · R2 | ci_hi | 0.14445063183459725 |
| T5.114 | FMB-ALL · TG7 · survival · false · B-only · R2 | n_units | 2303 |
| T5.114 | FMB-ALL · TG7 · survival · false · B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.114 | FMB-ALL · TG7 · survival · false · B-only · R2 | boot_unit | image |
| T5.115 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.3 | survival | 0.03734259661311333 |
| T5.115 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.3 | ci_lo | 0.026570816478864882 |
| T5.115 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.3 | ci_hi | 0.049320260517133 |
| T5.115 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.3 | n_units | 2303 |
| T5.115 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.115 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.3 | boot_unit | image |
| T5.116 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.7 | survival | 0.3287016934433348 |
| T5.116 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.7 | ci_lo | 0.28357587064676615 |
| T5.116 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.7 | ci_hi | 0.3743756771166358 |
| T5.116 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.7 | n_units | 2303 |
| T5.116 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.116 | FMB-ALL · TG7 · survival · false · B-only · E1_a0.7 | boot_unit | image |
| T5.117 | FMB-ALL · TG7 · survival · false · B-only · E2c-R2 | survival | 0.359965262700825 |
| T5.117 | FMB-ALL · TG7 · survival · false · B-only · E2c-R2 | ci_lo | 0.3245964133112634 |
| T5.117 | FMB-ALL · TG7 · survival · false · B-only · E2c-R2 | ci_hi | 0.3952147253884599 |
| T5.117 | FMB-ALL · TG7 · survival · false · B-only · E2c-R2 | n_units | 2303 |
| T5.117 | FMB-ALL · TG7 · survival · false · B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.117 | FMB-ALL · TG7 · survival · false · B-only · E2c-R2 | boot_unit | image |
| T5.118 | FMB-ALL · TG7 · survival · false · B-only · E8_k3 | survival | 0.1654363873208858 |
| T5.118 | FMB-ALL · TG7 · survival · false · B-only · E8_k3 | ci_lo | 0.13578147408953523 |
| T5.118 | FMB-ALL · TG7 · survival · false · B-only · E8_k3 | ci_hi | 0.19659759273799718 |
| T5.118 | FMB-ALL · TG7 · survival · false · B-only · E8_k3 | n_units | 2303 |
| T5.118 | FMB-ALL · TG7 · survival · false · B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.118 | FMB-ALL · TG7 · survival · false · B-only · E8_k3 | boot_unit | image |
| T5.119 | FMB-ALL · TG7 · survival · false · both · R2 | survival | 0.7515060240963856 |
| T5.119 | FMB-ALL · TG7 · survival · false · both · R2 | ci_lo | 0.6980648664542074 |
| T5.119 | FMB-ALL · TG7 · survival · false · both · R2 | ci_hi | 0.7991506153023007 |
| T5.119 | FMB-ALL · TG7 · survival · false · both · R2 | n_units | 664 |
| T5.119 | FMB-ALL · TG7 · survival · false · both · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.119 | FMB-ALL · TG7 · survival · false · both · R2 | boot_unit | image |
| T5.120 | FMB-ALL · TG7 · survival · false · both · E1_a0.3 | survival | 0.838855421686747 |
| T5.120 | FMB-ALL · TG7 · survival · false · both · E1_a0.3 | ci_lo | 0.7956391303962493 |
| T5.120 | FMB-ALL · TG7 · survival · false · both · E1_a0.3 | ci_hi | 0.8757222550177095 |
| T5.120 | FMB-ALL · TG7 · survival · false · both · E1_a0.3 | n_units | 664 |
| T5.120 | FMB-ALL · TG7 · survival · false · both · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.120 | FMB-ALL · TG7 · survival · false · both · E1_a0.3 | boot_unit | image |
| T5.121 | FMB-ALL · TG7 · survival · false · both · E1_a0.7 | survival | 0.7786144578313253 |
| T5.121 | FMB-ALL · TG7 · survival · false · both · E1_a0.7 | ci_lo | 0.7316545698924731 |
| T5.121 | FMB-ALL · TG7 · survival · false · both · E1_a0.7 | ci_hi | 0.8202901532772708 |
| T5.121 | FMB-ALL · TG7 · survival · false · both · E1_a0.7 | n_units | 664 |
| T5.121 | FMB-ALL · TG7 · survival · false · both · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.121 | FMB-ALL · TG7 · survival · false · both · E1_a0.7 | boot_unit | image |
| T5.122 | FMB-ALL · TG7 · survival · false · both · E2c-R2 | survival | 0.7801204819277109 |
| T5.122 | FMB-ALL · TG7 · survival · false · both · E2c-R2 | ci_lo | 0.7291319516015995 |
| T5.122 | FMB-ALL · TG7 · survival · false · both · E2c-R2 | ci_hi | 0.8241762672811059 |
| T5.122 | FMB-ALL · TG7 · survival · false · both · E2c-R2 | n_units | 664 |
| T5.122 | FMB-ALL · TG7 · survival · false · both · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.122 | FMB-ALL · TG7 · survival · false · both · E2c-R2 | boot_unit | image |
| T5.123 | FMB-ALL · TG7 · survival · false · both · E8_k3 | survival | 0.7515060240963856 |
| T5.123 | FMB-ALL · TG7 · survival · false · both · E8_k3 | ci_lo | 0.6980648664542074 |
| T5.123 | FMB-ALL · TG7 · survival · false · both · E8_k3 | ci_hi | 0.7991506153023007 |
| T5.123 | FMB-ALL · TG7 · survival · false · both · E8_k3 | n_units | 664 |
| T5.123 | FMB-ALL · TG7 · survival · false · both · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.123 | FMB-ALL · TG7 · survival · false · both · E8_k3 | boot_unit | image |
| T5.124 | FMB-ALL · TG7 · survival · real · TG-only · R2 | survival | 0.2701644479248238 |
| T5.124 | FMB-ALL · TG7 · survival · real · TG-only · R2 | ci_lo | 0.23114140651385676 |
| T5.124 | FMB-ALL · TG7 · survival · real · TG-only · R2 | ci_hi | 0.30650258770421696 |
| T5.124 | FMB-ALL · TG7 · survival · real · TG-only · R2 | n_units | 1277 |
| T5.124 | FMB-ALL · TG7 · survival · real · TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.124 | FMB-ALL · TG7 · survival · real · TG-only · R2 | boot_unit | image |
| T5.125 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.3 | survival | 0.5011746280344558 |
| T5.125 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.3 | ci_lo | 0.45958396214910174 |
| T5.125 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.3 | ci_hi | 0.5386097095176856 |
| T5.125 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.3 | n_units | 1277 |
| T5.125 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.125 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.3 | boot_unit | image |
| T5.126 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.7 | survival | 0.12685982772122162 |
| T5.126 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.7 | ci_lo | 0.09902438480907355 |
| T5.126 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.7 | ci_hi | 0.15361062620004937 |
| T5.126 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.7 | n_units | 1277 |
| T5.126 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.126 | FMB-ALL · TG7 · survival · real · TG-only · E1_a0.7 | boot_unit | image |
| T5.127 | FMB-ALL · TG7 · survival · real · TG-only · E2c-R2 | survival | 0.2505873140172279 |
| T5.127 | FMB-ALL · TG7 · survival · real · TG-only · E2c-R2 | ci_lo | 0.21477427915205313 |
| T5.127 | FMB-ALL · TG7 · survival · real · TG-only · E2c-R2 | ci_hi | 0.2877840901765523 |
| T5.127 | FMB-ALL · TG7 · survival · real · TG-only · E2c-R2 | n_units | 1277 |
| T5.127 | FMB-ALL · TG7 · survival · real · TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.127 | FMB-ALL · TG7 · survival · real · TG-only · E2c-R2 | boot_unit | image |
| T5.128 | FMB-ALL · TG7 · survival · real · TG-only · E8_k3 | survival | 0.33202819107282694 |
| T5.128 | FMB-ALL · TG7 · survival · real · TG-only · E8_k3 | ci_lo | 0.29424833038026443 |
| T5.128 | FMB-ALL · TG7 · survival · real · TG-only · E8_k3 | ci_hi | 0.3684690742186971 |
| T5.128 | FMB-ALL · TG7 · survival · real · TG-only · E8_k3 | n_units | 1277 |
| T5.128 | FMB-ALL · TG7 · survival · real · TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.128 | FMB-ALL · TG7 · survival · real · TG-only · E8_k3 | boot_unit | image |
| T5.129 | FMB-ALL · TG7 · survival · real · B-only · R2 | survival | 0.2198905109489051 |
| T5.129 | FMB-ALL · TG7 · survival · real · B-only · R2 | ci_lo | 0.16315806101193425 |
| T5.129 | FMB-ALL · TG7 · survival · real · B-only · R2 | ci_hi | 0.28869010751946395 |
| T5.129 | FMB-ALL · TG7 · survival · real · B-only · R2 | n_units | 2192 |
| T5.129 | FMB-ALL · TG7 · survival · real · B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.129 | FMB-ALL · TG7 · survival · real · B-only · R2 | boot_unit | image |
| T5.130 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.3 | survival | 0.09808394160583941 |
| T5.130 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.3 | ci_lo | 0.06648547389174655 |
| T5.130 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.3 | ci_hi | 0.13602453863044087 |
| T5.130 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.3 | n_units | 2192 |
| T5.130 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.130 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.3 | boot_unit | image |
| T5.131 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.7 | survival | 0.4762773722627737 |
| T5.131 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.7 | ci_lo | 0.41531233439321674 |
| T5.131 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.7 | ci_hi | 0.5345551397232792 |
| T5.131 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.7 | n_units | 2192 |
| T5.131 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.131 | FMB-ALL · TG7 · survival · real · B-only · E1_a0.7 | boot_unit | image |
| T5.132 | FMB-ALL · TG7 · survival · real · B-only · E2c-R2 | survival | 0.43156934306569344 |
| T5.132 | FMB-ALL · TG7 · survival · real · B-only · E2c-R2 | ci_lo | 0.3736547845530464 |
| T5.132 | FMB-ALL · TG7 · survival · real · B-only · E2c-R2 | ci_hi | 0.4910128174914392 |
| T5.132 | FMB-ALL · TG7 · survival · real · B-only · E2c-R2 | n_units | 2192 |
| T5.132 | FMB-ALL · TG7 · survival · real · B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.132 | FMB-ALL · TG7 · survival · real · B-only · E2c-R2 | boot_unit | image |
| T5.133 | FMB-ALL · TG7 · survival · real · B-only · E8_k3 | survival | 0.2937956204379562 |
| T5.133 | FMB-ALL · TG7 · survival · real · B-only · E8_k3 | ci_lo | 0.23813766774143444 |
| T5.133 | FMB-ALL · TG7 · survival · real · B-only · E8_k3 | ci_hi | 0.3581350621090022 |
| T5.133 | FMB-ALL · TG7 · survival · real · B-only · E8_k3 | n_units | 2192 |
| T5.133 | FMB-ALL · TG7 · survival · real · B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.133 | FMB-ALL · TG7 · survival · real · B-only · E8_k3 | boot_unit | image |
| T5.134 | FMB-ALL · TG7 · survival · real · both · R2 | survival | 0.889776357827476 |
| T5.134 | FMB-ALL · TG7 · survival · real · both · R2 | ci_lo | 0.853740402913577 |
| T5.134 | FMB-ALL · TG7 · survival · real · both · R2 | ci_hi | 0.9238660801237267 |
| T5.134 | FMB-ALL · TG7 · survival · real · both · R2 | n_units | 626 |
| T5.134 | FMB-ALL · TG7 · survival · real · both · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.134 | FMB-ALL · TG7 · survival · real · both · R2 | boot_unit | image |
| T5.135 | FMB-ALL · TG7 · survival · real · both · E1_a0.3 | survival | 0.8993610223642172 |
| T5.135 | FMB-ALL · TG7 · survival · real · both · E1_a0.3 | ci_lo | 0.864577582807571 |
| T5.135 | FMB-ALL · TG7 · survival · real · both · E1_a0.3 | ci_hi | 0.933442023018545 |
| T5.135 | FMB-ALL · TG7 · survival · real · both · E1_a0.3 | n_units | 626 |
| T5.135 | FMB-ALL · TG7 · survival · real · both · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.135 | FMB-ALL · TG7 · survival · real · both · E1_a0.3 | boot_unit | image |
| T5.136 | FMB-ALL · TG7 · survival · real · both · E1_a0.7 | survival | 0.9057507987220448 |
| T5.136 | FMB-ALL · TG7 · survival · real · both · E1_a0.7 | ci_lo | 0.8699155233739837 |
| T5.136 | FMB-ALL · TG7 · survival · real · both · E1_a0.7 | ci_hi | 0.9368101272989017 |
| T5.136 | FMB-ALL · TG7 · survival · real · both · E1_a0.7 | n_units | 626 |
| T5.136 | FMB-ALL · TG7 · survival · real · both · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.136 | FMB-ALL · TG7 · survival · real · both · E1_a0.7 | boot_unit | image |
| T5.137 | FMB-ALL · TG7 · survival · real · both · E2c-R2 | survival | 0.9297124600638977 |
| T5.137 | FMB-ALL · TG7 · survival · real · both · E2c-R2 | ci_lo | 0.9030950995987559 |
| T5.137 | FMB-ALL · TG7 · survival · real · both · E2c-R2 | ci_hi | 0.9522279752098534 |
| T5.137 | FMB-ALL · TG7 · survival · real · both · E2c-R2 | n_units | 626 |
| T5.137 | FMB-ALL · TG7 · survival · real · both · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.137 | FMB-ALL · TG7 · survival · real · both · E2c-R2 | boot_unit | image |
| T5.138 | FMB-ALL · TG7 · survival · real · both · E8_k3 | survival | 0.8881789137380192 |
| T5.138 | FMB-ALL · TG7 · survival · real · both · E8_k3 | ci_lo | 0.8510581625052624 |
| T5.138 | FMB-ALL · TG7 · survival · real · both · E8_k3 | ci_hi | 0.9224168285575522 |
| T5.138 | FMB-ALL · TG7 · survival · real · both · E8_k3 | n_units | 626 |
| T5.138 | FMB-ALL · TG7 · survival · real · both · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.138 | FMB-ALL · TG7 · survival · real · both · E8_k3 | boot_unit | image |
| T5.139 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · R2 | survival | 0.523607584206511 |
| T5.139 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · R2 | ci_lo | 0.4658644905095154 |
| T5.139 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · R2 | ci_hi | 0.5747937113919396 |
| T5.139 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.139 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · R2 | boot_unit | image |
| T5.140 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · R2 | survival | 0.6368729368189214 |
| T5.140 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · R2 | ci_lo | 0.5766536879075117 |
| T5.140 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · R2 | ci_hi | 0.6887436490368313 |
| T5.140 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.140 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · R2 | boot_unit | image |
| T5.141 | FMB-ALL · TG7 · diff both - single · false · both - single · R2 | survival | 0.5704220327108867 |
| T5.141 | FMB-ALL · TG7 · diff both - single · false · both - single · R2 | ci_lo | 0.5139650871550496 |
| T5.141 | FMB-ALL · TG7 · diff both - single · false · both - single · R2 | ci_hi | 0.6176088598372678 |
| T5.141 | FMB-ALL · TG7 · diff both - single · false · both - single · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.141 | FMB-ALL · TG7 · diff both - single · false · both - single · R2 | boot_unit | image |
| T5.142 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.3 | survival | 0.2915932620048871 |
| T5.142 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_lo | 0.2423119262497087 |
| T5.142 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_hi | 0.3394151941168554 |
| T5.142 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.142 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.3 | boot_unit | image |
| T5.143 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.3 | survival | 0.8015128250736336 |
| T5.143 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.3 | ci_lo | 0.7588385786441034 |
| T5.143 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.3 | ci_hi | 0.8393076852394135 |
| T5.143 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.143 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.3 | boot_unit | image |
| T5.144 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.3 | survival | 0.5023514733737535 |
| T5.144 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.3 | ci_lo | 0.4531600627726828 |
| T5.144 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.3 | ci_hi | 0.5469005462466419 |
| T5.144 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.144 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.3 | boot_unit | image |
| T5.145 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.7 | survival | 0.7033620870757425 |
| T5.145 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_lo | 0.6540153807710845 |
| T5.145 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_hi | 0.7459871094376743 |
| T5.145 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.145 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E1_a0.7 | boot_unit | image |
| T5.146 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.7 | survival | 0.44991276438799055 |
| T5.146 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.7 | ci_lo | 0.39146166869572163 |
| T5.146 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.7 | ci_hi | 0.5069557807232822 |
| T5.146 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.146 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E1_a0.7 | boot_unit | image |
| T5.147 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.7 | survival | 0.598607279080428 |
| T5.147 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.7 | ci_lo | 0.5496340185865247 |
| T5.147 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.7 | ci_hi | 0.6426645317072418 |
| T5.147 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.147 | FMB-ALL · TG7 · diff both - single · false · both - single · E1_a0.7 | boot_unit | image |
| T5.148 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E2c-R2 | survival | 0.5610932564765025 |
| T5.148 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_lo | 0.5070177887067069 |
| T5.148 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_hi | 0.6095889553613051 |
| T5.148 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.148 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E2c-R2 | boot_unit | image |
| T5.149 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E2c-R2 | survival | 0.42015521922688587 |
| T5.149 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E2c-R2 | ci_lo | 0.36423015706184103 |
| T5.149 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E2c-R2 | ci_hi | 0.4684617990882818 |
| T5.149 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.149 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E2c-R2 | boot_unit | image |
| T5.150 | FMB-ALL · TG7 · diff both - single · false · both - single · E2c-R2 | survival | 0.5028412285178042 |
| T5.150 | FMB-ALL · TG7 · diff both - single · false · both - single · E2c-R2 | ci_lo | 0.45050991206850277 |
| T5.150 | FMB-ALL · TG7 · diff both - single · false · both - single · E2c-R2 | ci_hi | 0.5480676242073051 |
| T5.150 | FMB-ALL · TG7 · diff both - single · false · both - single · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.150 | FMB-ALL · TG7 · diff both - single · false · both - single · E2c-R2 | boot_unit | image |
| T5.151 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E8_k3 | survival | 0.4697684896821916 |
| T5.151 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E8_k3 | ci_lo | 0.4103447899874746 |
| T5.151 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E8_k3 | ci_hi | 0.5222594171614593 |
| T5.151 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.151 | FMB-ALL · TG7 · diff both - TG-only · false · both - TG-only · E8_k3 | boot_unit | image |
| T5.152 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E8_k3 | survival | 0.5860696367754997 |
| T5.152 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E8_k3 | ci_lo | 0.5243578569658336 |
| T5.152 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E8_k3 | ci_hi | 0.6385938336994745 |
| T5.152 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.152 | FMB-ALL · TG7 · diff both - B-only · false · both - B-only · E8_k3 | boot_unit | image |
| T5.153 | FMB-ALL · TG7 · diff both - single · false · both - single · E8_k3 | survival | 0.5178376823878428 |
| T5.153 | FMB-ALL · TG7 · diff both - single · false · both - single · E8_k3 | ci_lo | 0.4601212567614833 |
| T5.153 | FMB-ALL · TG7 · diff both - single · false · both - single · E8_k3 | ci_hi | 0.566012199846509 |
| T5.153 | FMB-ALL · TG7 · diff both - single · false · both - single · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.153 | FMB-ALL · TG7 · diff both - single · false · both - single · E8_k3 | boot_unit | image |
| T5.154 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · R2 | survival | 0.6196119099026522 |
| T5.154 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · R2 | ci_lo | 0.5740237554666815 |
| T5.154 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · R2 | ci_hi | 0.6655414159587083 |
| T5.154 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.154 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · R2 | boot_unit | image |
| T5.155 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · R2 | survival | 0.6698858468785709 |
| T5.155 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · R2 | ci_lo | 0.5959504138350615 |
| T5.155 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · R2 | ci_hi | 0.7357355703046776 |
| T5.155 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.155 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · R2 | boot_unit | image |
| T5.156 | FMB-ALL · TG7 · diff both - single · real · both - single · R2 | survival | 0.6513791251955936 |
| T5.156 | FMB-ALL · TG7 · diff both - single · real · both - single · R2 | ci_lo | 0.5990167308833567 |
| T5.156 | FMB-ALL · TG7 · diff both - single · real · both - single · R2 | ci_hi | 0.702097660539365 |
| T5.156 | FMB-ALL · TG7 · diff both - single · real · both - single · R2 | seeds | 42 43 44 45 46 47 48 |
| T5.156 | FMB-ALL · TG7 · diff both - single · real · both - single · R2 | boot_unit | image |
| T5.157 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.3 | survival | 0.39818639432976144 |
| T5.157 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_lo | 0.3526503187234622 |
| T5.157 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_hi | 0.44667007481919996 |
| T5.157 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.157 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.3 | boot_unit | image |
| T5.158 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.3 | survival | 0.8012770807583778 |
| T5.158 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.3 | ci_lo | 0.7503419701114041 |
| T5.158 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.3 | ci_hi | 0.8503396048657739 |
| T5.158 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.158 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.3 | boot_unit | image |
| T5.159 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.3 | survival | 0.6528922993892965 |
| T5.159 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.3 | ci_lo | 0.6051752667359522 |
| T5.159 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.3 | ci_hi | 0.7012113275711466 |
| T5.159 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.3 | seeds | 42 43 44 45 46 47 48 |
| T5.159 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.3 | boot_unit | image |
| T5.160 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.7 | survival | 0.7788909710008232 |
| T5.160 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_lo | 0.7381435926141923 |
| T5.160 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_hi | 0.8173223990800954 |
| T5.160 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.160 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E1_a0.7 | boot_unit | image |
| T5.161 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.7 | survival | 0.42947342645927106 |
| T5.161 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.7 | ci_lo | 0.3651355006939485 |
| T5.161 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.7 | ci_hi | 0.4946569586905579 |
| T5.161 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.161 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E1_a0.7 | boot_unit | image |
| T5.162 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.7 | survival | 0.5581001789468935 |
| T5.162 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.7 | ci_lo | 0.5039235051846149 |
| T5.162 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.7 | ci_hi | 0.6108407722846624 |
| T5.162 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.7 | seeds | 42 43 44 45 46 47 48 |
| T5.162 | FMB-ALL · TG7 · diff both - single · real · both - single · E1_a0.7 | boot_unit | image |
| T5.163 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E2c-R2 | survival | 0.6791251460466698 |
| T5.163 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_lo | 0.634600069335075 |
| T5.163 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_hi | 0.7205530711036421 |
| T5.163 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.163 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E2c-R2 | boot_unit | image |
| T5.164 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E2c-R2 | survival | 0.4981431169982043 |
| T5.164 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E2c-R2 | ci_lo | 0.43806519227678536 |
| T5.164 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E2c-R2 | ci_hi | 0.5561920761677822 |
| T5.164 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.164 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E2c-R2 | boot_unit | image |
| T5.165 | FMB-ALL · TG7 · diff both - single · real · both - single · E2c-R2 | survival | 0.5647657895536642 |
| T5.165 | FMB-ALL · TG7 · diff both - single · real · both - single · E2c-R2 | ci_lo | 0.5169029099449999 |
| T5.165 | FMB-ALL · TG7 · diff both - single · real · both - single · E2c-R2 | ci_hi | 0.6092246758835346 |
| T5.165 | FMB-ALL · TG7 · diff both - single · real · both - single · E2c-R2 | seeds | 42 43 44 45 46 47 48 |
| T5.165 | FMB-ALL · TG7 · diff both - single · real · both - single · E2c-R2 | boot_unit | image |
| T5.166 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E8_k3 | survival | 0.5561507226651923 |
| T5.166 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E8_k3 | ci_lo | 0.5106622578630494 |
| T5.166 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E8_k3 | ci_hi | 0.6021583751050993 |
| T5.166 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.166 | FMB-ALL · TG7 · diff both - TG-only · real · both - TG-only · E8_k3 | boot_unit | image |
| T5.167 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E8_k3 | survival | 0.594383293300063 |
| T5.167 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E8_k3 | ci_lo | 0.5239077661644556 |
| T5.167 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E8_k3 | ci_hi | 0.6605323167261083 |
| T5.167 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.167 | FMB-ALL · TG7 · diff both - B-only · real · both - B-only · E8_k3 | boot_unit | image |
| T5.168 | FMB-ALL · TG7 · diff both - single · real · both - single · E8_k3 | survival | 0.5803092106535568 |
| T5.168 | FMB-ALL · TG7 · diff both - single · real · both - single · E8_k3 | ci_lo | 0.5279295411417781 |
| T5.168 | FMB-ALL · TG7 · diff both - single · real · both - single · E8_k3 | ci_hi | 0.6313677698119922 |
| T5.168 | FMB-ALL · TG7 · diff both - single · real · both - single · E8_k3 | seeds | 42 43 44 45 46 47 48 |
| T5.168 | FMB-ALL · TG7 · diff both - single · real · both - single · E8_k3 | boot_unit | image |
| T5.169 | M3FD-N · survival · false · TG-only · R2 | survival | 0.07692307692307693 |
| T5.169 | M3FD-N · survival · false · TG-only · R2 | ci_lo | 0.0 |
| T5.169 | M3FD-N · survival · false · TG-only · R2 | ci_hi | 0.30007575757575716 |
| T5.169 | M3FD-N · survival · false · TG-only · R2 | n_units | 26 |
| T5.169 | M3FD-N · survival · false · TG-only · R2 | seeds | 42 43 |
| T5.169 | M3FD-N · survival · false · TG-only · R2 | boot_unit | cluster |
| T5.170 | M3FD-N · survival · false · TG-only · E1_a0.3 | survival | 0.23076923076923078 |
| T5.170 | M3FD-N · survival · false · TG-only · E1_a0.3 | ci_lo | 0.055482456140350876 |
| T5.170 | M3FD-N · survival · false · TG-only · E1_a0.3 | ci_hi | 0.5385416666666663 |
| T5.170 | M3FD-N · survival · false · TG-only · E1_a0.3 | n_units | 26 |
| T5.170 | M3FD-N · survival · false · TG-only · E1_a0.3 | seeds | 42 43 |
| T5.170 | M3FD-N · survival · false · TG-only · E1_a0.3 | boot_unit | cluster |
| T5.171 | M3FD-N · survival · false · TG-only · E1_a0.7 | survival | 0.038461538461538464 |
| T5.171 | M3FD-N · survival · false · TG-only · E1_a0.7 | ci_lo | 0.0 |
| T5.171 | M3FD-N · survival · false · TG-only · E1_a0.7 | ci_hi | 0.1 |
| T5.171 | M3FD-N · survival · false · TG-only · E1_a0.7 | n_units | 26 |
| T5.171 | M3FD-N · survival · false · TG-only · E1_a0.7 | seeds | 42 43 |
| T5.171 | M3FD-N · survival · false · TG-only · E1_a0.7 | boot_unit | cluster |
| T5.172 | M3FD-N · survival · false · TG-only · E2c-R2 | survival | 0.15384615384615385 |
| T5.172 | M3FD-N · survival · false · TG-only · E2c-R2 | ci_lo | 0.0 |
| T5.172 | M3FD-N · survival · false · TG-only · E2c-R2 | ci_hi | 0.35294117647058826 |
| T5.172 | M3FD-N · survival · false · TG-only · E2c-R2 | n_units | 26 |
| T5.172 | M3FD-N · survival · false · TG-only · E2c-R2 | seeds | 42 43 |
| T5.172 | M3FD-N · survival · false · TG-only · E2c-R2 | boot_unit | cluster |
| T5.173 | M3FD-N · survival · false · TG-only · E8_k3 | survival | 0.07692307692307693 |
| T5.173 | M3FD-N · survival · false · TG-only · E8_k3 | ci_lo | 0.0 |
| T5.173 | M3FD-N · survival · false · TG-only · E8_k3 | ci_hi | 0.30007575757575716 |
| T5.173 | M3FD-N · survival · false · TG-only · E8_k3 | n_units | 26 |
| T5.173 | M3FD-N · survival · false · TG-only · E8_k3 | seeds | 42 43 |
| T5.173 | M3FD-N · survival · false · TG-only · E8_k3 | boot_unit | cluster |
| T5.174 | M3FD-N · survival · false · B-only · R2 | survival | 0.06896551724137931 |
| T5.174 | M3FD-N · survival · false · B-only · R2 | ci_lo | 0.03868760597710895 |
| T5.174 | M3FD-N · survival · false · B-only · R2 | ci_hi | 0.10000556792873048 |
| T5.174 | M3FD-N · survival · false · B-only · R2 | n_units | 377 |
| T5.174 | M3FD-N · survival · false · B-only · R2 | seeds | 42 43 |
| T5.174 | M3FD-N · survival · false · B-only · R2 | boot_unit | cluster |
| T5.175 | M3FD-N · survival · false · B-only · E1_a0.3 | survival | 0.021220159151193633 |
| T5.175 | M3FD-N · survival · false · B-only · E1_a0.3 | ci_lo | 0.005442550465045871 |
| T5.175 | M3FD-N · survival · false · B-only · E1_a0.3 | ci_hi | 0.0409386736636312 |
| T5.175 | M3FD-N · survival · false · B-only · E1_a0.3 | n_units | 377 |
| T5.175 | M3FD-N · survival · false · B-only · E1_a0.3 | seeds | 42 43 |
| T5.175 | M3FD-N · survival · false · B-only · E1_a0.3 | boot_unit | cluster |
| T5.176 | M3FD-N · survival · false · B-only · E1_a0.7 | survival | 0.29442970822281167 |
| T5.176 | M3FD-N · survival · false · B-only · E1_a0.7 | ci_lo | 0.21813254147812972 |
| T5.176 | M3FD-N · survival · false · B-only · E1_a0.7 | ci_hi | 0.3565288834456011 |
| T5.176 | M3FD-N · survival · false · B-only · E1_a0.7 | n_units | 377 |
| T5.176 | M3FD-N · survival · false · B-only · E1_a0.7 | seeds | 42 43 |
| T5.176 | M3FD-N · survival · false · B-only · E1_a0.7 | boot_unit | cluster |
| T5.177 | M3FD-N · survival · false · B-only · E2c-R2 | survival | 0.26790450928381965 |
| T5.177 | M3FD-N · survival · false · B-only · E2c-R2 | ci_lo | 0.20191587193460492 |
| T5.177 | M3FD-N · survival · false · B-only · E2c-R2 | ci_hi | 0.32882851445663003 |
| T5.177 | M3FD-N · survival · false · B-only · E2c-R2 | n_units | 377 |
| T5.177 | M3FD-N · survival · false · B-only · E2c-R2 | seeds | 42 43 |
| T5.177 | M3FD-N · survival · false · B-only · E2c-R2 | boot_unit | cluster |
| T5.178 | M3FD-N · survival · false · B-only · E8_k3 | survival | 0.08222811671087533 |
| T5.178 | M3FD-N · survival · false · B-only · E8_k3 | ci_lo | 0.04657374960178401 |
| T5.178 | M3FD-N · survival · false · B-only · E8_k3 | ci_hi | 0.12215644409937887 |
| T5.178 | M3FD-N · survival · false · B-only · E8_k3 | n_units | 377 |
| T5.178 | M3FD-N · survival · false · B-only · E8_k3 | seeds | 42 43 |
| T5.178 | M3FD-N · survival · false · B-only · E8_k3 | boot_unit | cluster |
| T5.179 | M3FD-N · survival · false · both · R2 | survival | 0.4166666666666667 |
| T5.179 | M3FD-N · survival · false · both · R2 | ci_lo | 0.16666666666666666 |
| T5.179 | M3FD-N · survival · false · both · R2 | ci_hi | 0.75 |
| T5.179 | M3FD-N · survival · false · both · R2 | n_units | 12 |
| T5.179 | M3FD-N · survival · false · both · R2 | seeds | 42 43 |
| T5.179 | M3FD-N · survival · false · both · R2 | boot_unit | cluster |
| T5.180 | M3FD-N · survival · false · both · E1_a0.3 | survival | 0.25 |
| T5.180 | M3FD-N · survival · false · both · E1_a0.3 | ci_lo | 0.0 |
| T5.180 | M3FD-N · survival · false · both · E1_a0.3 | ci_hi | 0.5 |
| T5.180 | M3FD-N · survival · false · both · E1_a0.3 | n_units | 12 |
| T5.180 | M3FD-N · survival · false · both · E1_a0.3 | seeds | 42 43 |
| T5.180 | M3FD-N · survival · false · both · E1_a0.3 | boot_unit | cluster |
| T5.181 | M3FD-N · survival · false · both · E1_a0.7 | survival | 0.5833333333333334 |
| T5.181 | M3FD-N · survival · false · both · E1_a0.7 | ci_lo | 0.2857142857142857 |
| T5.181 | M3FD-N · survival · false · both · E1_a0.7 | ci_hi | 0.875 |
| T5.181 | M3FD-N · survival · false · both · E1_a0.7 | n_units | 12 |
| T5.181 | M3FD-N · survival · false · both · E1_a0.7 | seeds | 42 43 |
| T5.181 | M3FD-N · survival · false · both · E1_a0.7 | boot_unit | cluster |
| T5.182 | M3FD-N · survival · false · both · E2c-R2 | survival | 0.75 |
| T5.182 | M3FD-N · survival · false · both · E2c-R2 | ci_lo | 0.4166666666666667 |
| T5.182 | M3FD-N · survival · false · both · E2c-R2 | ci_hi | 1.0 |
| T5.182 | M3FD-N · survival · false · both · E2c-R2 | n_units | 12 |
| T5.182 | M3FD-N · survival · false · both · E2c-R2 | seeds | 42 43 |
| T5.182 | M3FD-N · survival · false · both · E2c-R2 | boot_unit | cluster |
| T5.183 | M3FD-N · survival · false · both · E8_k3 | survival | 0.4166666666666667 |
| T5.183 | M3FD-N · survival · false · both · E8_k3 | ci_lo | 0.16666666666666666 |
| T5.183 | M3FD-N · survival · false · both · E8_k3 | ci_hi | 0.75 |
| T5.183 | M3FD-N · survival · false · both · E8_k3 | n_units | 12 |
| T5.183 | M3FD-N · survival · false · both · E8_k3 | seeds | 42 43 |
| T5.183 | M3FD-N · survival · false · both · E8_k3 | boot_unit | cluster |
| T5.184 | M3FD-N · survival · real · TG-only · R2 | survival | 0.17857142857142858 |
| T5.184 | M3FD-N · survival · real · TG-only · R2 | ci_lo | 0.10137768817204301 |
| T5.184 | M3FD-N · survival · real · TG-only · R2 | ci_hi | 0.2949475407935541 |
| T5.184 | M3FD-N · survival · real · TG-only · R2 | n_units | 196 |
| T5.184 | M3FD-N · survival · real · TG-only · R2 | seeds | 42 43 |
| T5.184 | M3FD-N · survival · real · TG-only · R2 | boot_unit | cluster |
| T5.185 | M3FD-N · survival · real · TG-only · E1_a0.3 | survival | 0.27040816326530615 |
| T5.185 | M3FD-N · survival · real · TG-only · E1_a0.3 | ci_lo | 0.17748168498168498 |
| T5.185 | M3FD-N · survival · real · TG-only · E1_a0.3 | ci_hi | 0.4088460996902279 |
| T5.185 | M3FD-N · survival · real · TG-only · E1_a0.3 | n_units | 196 |
| T5.185 | M3FD-N · survival · real · TG-only · E1_a0.3 | seeds | 42 43 |
| T5.185 | M3FD-N · survival · real · TG-only · E1_a0.3 | boot_unit | cluster |
| T5.186 | M3FD-N · survival · real · TG-only · E1_a0.7 | survival | 0.1326530612244898 |
| T5.186 | M3FD-N · survival · real · TG-only · E1_a0.7 | ci_lo | 0.06390777475603902 |
| T5.186 | M3FD-N · survival · real · TG-only · E1_a0.7 | ci_hi | 0.2361174242424242 |
| T5.186 | M3FD-N · survival · real · TG-only · E1_a0.7 | n_units | 196 |
| T5.186 | M3FD-N · survival · real · TG-only · E1_a0.7 | seeds | 42 43 |
| T5.186 | M3FD-N · survival · real · TG-only · E1_a0.7 | boot_unit | cluster |
| T5.187 | M3FD-N · survival · real · TG-only · E2c-R2 | survival | 0.12755102040816327 |
| T5.187 | M3FD-N · survival · real · TG-only · E2c-R2 | ci_lo | 0.05916868564506359 |
| T5.187 | M3FD-N · survival · real · TG-only · E2c-R2 | ci_hi | 0.2320011049723757 |
| T5.187 | M3FD-N · survival · real · TG-only · E2c-R2 | n_units | 196 |
| T5.187 | M3FD-N · survival · real · TG-only · E2c-R2 | seeds | 42 43 |
| T5.187 | M3FD-N · survival · real · TG-only · E2c-R2 | boot_unit | cluster |
| T5.188 | M3FD-N · survival · real · TG-only · E8_k3 | survival | 0.20918367346938777 |
| T5.188 | M3FD-N · survival · real · TG-only · E8_k3 | ci_lo | 0.13062116738587326 |
| T5.188 | M3FD-N · survival · real · TG-only · E8_k3 | ci_hi | 0.32487626903553296 |
| T5.188 | M3FD-N · survival · real · TG-only · E8_k3 | n_units | 196 |
| T5.188 | M3FD-N · survival · real · TG-only · E8_k3 | seeds | 42 43 |
| T5.188 | M3FD-N · survival · real · TG-only · E8_k3 | boot_unit | cluster |
| T5.189 | M3FD-N · survival · real · B-only · R2 | survival | 0.3669527896995708 |
| T5.189 | M3FD-N · survival · real · B-only · R2 | ci_lo | 0.26478506614524455 |
| T5.189 | M3FD-N · survival · real · B-only · R2 | ci_hi | 0.46521560969488784 |
| T5.189 | M3FD-N · survival · real · B-only · R2 | n_units | 466 |
| T5.189 | M3FD-N · survival · real · B-only · R2 | seeds | 42 43 |
| T5.189 | M3FD-N · survival · real · B-only · R2 | boot_unit | cluster |
| T5.190 | M3FD-N · survival · real · B-only · E1_a0.3 | survival | 0.19313304721030042 |
| T5.190 | M3FD-N · survival · real · B-only · E1_a0.3 | ci_lo | 0.10103329847411703 |
| T5.190 | M3FD-N · survival · real · B-only · E1_a0.3 | ci_hi | 0.29673117041157804 |
| T5.190 | M3FD-N · survival · real · B-only · E1_a0.3 | n_units | 466 |
| T5.190 | M3FD-N · survival · real · B-only · E1_a0.3 | seeds | 42 43 |
| T5.190 | M3FD-N · survival · real · B-only · E1_a0.3 | boot_unit | cluster |
| T5.191 | M3FD-N · survival · real · B-only · E1_a0.7 | survival | 0.6030042918454935 |
| T5.191 | M3FD-N · survival · real · B-only · E1_a0.7 | ci_lo | 0.512466881489438 |
| T5.191 | M3FD-N · survival · real · B-only · E1_a0.7 | ci_hi | 0.6834279380862077 |
| T5.191 | M3FD-N · survival · real · B-only · E1_a0.7 | n_units | 466 |
| T5.191 | M3FD-N · survival · real · B-only · E1_a0.7 | seeds | 42 43 |
| T5.191 | M3FD-N · survival · real · B-only · E1_a0.7 | boot_unit | cluster |
| T5.192 | M3FD-N · survival · real · B-only · E2c-R2 | survival | 0.7896995708154506 |
| T5.192 | M3FD-N · survival · real · B-only · E2c-R2 | ci_lo | 0.7217007340197777 |
| T5.192 | M3FD-N · survival · real · B-only · E2c-R2 | ci_hi | 0.8559473330139541 |
| T5.192 | M3FD-N · survival · real · B-only · E2c-R2 | n_units | 466 |
| T5.192 | M3FD-N · survival · real · B-only · E2c-R2 | seeds | 42 43 |
| T5.192 | M3FD-N · survival · real · B-only · E2c-R2 | boot_unit | cluster |
| T5.193 | M3FD-N · survival · real · B-only · E8_k3 | survival | 0.3927038626609442 |
| T5.193 | M3FD-N · survival · real · B-only · E8_k3 | ci_lo | 0.29284986296676946 |
| T5.193 | M3FD-N · survival · real · B-only · E8_k3 | ci_hi | 0.4860117359330151 |
| T5.193 | M3FD-N · survival · real · B-only · E8_k3 | n_units | 466 |
| T5.193 | M3FD-N · survival · real · B-only · E8_k3 | seeds | 42 43 |
| T5.193 | M3FD-N · survival · real · B-only · E8_k3 | boot_unit | cluster |
| T5.194 | M3FD-N · survival · real · both · R2 | survival | 0.9416342412451362 |
| T5.194 | M3FD-N · survival · real · both · R2 | ci_lo | 0.9057961529706351 |
| T5.194 | M3FD-N · survival · real · both · R2 | ci_hi | 0.9713287250384024 |
| T5.194 | M3FD-N · survival · real · both · R2 | n_units | 257 |
| T5.194 | M3FD-N · survival · real · both · R2 | seeds | 42 43 |
| T5.194 | M3FD-N · survival · real · both · R2 | boot_unit | cluster |
| T5.195 | M3FD-N · survival · real · both · E1_a0.3 | survival | 0.9416342412451362 |
| T5.195 | M3FD-N · survival · real · both · E1_a0.3 | ci_lo | 0.9008523655826115 |
| T5.195 | M3FD-N · survival · real · both · E1_a0.3 | ci_hi | 0.9751572024690882 |
| T5.195 | M3FD-N · survival · real · both · E1_a0.3 | n_units | 257 |
| T5.195 | M3FD-N · survival · real · both · E1_a0.3 | seeds | 42 43 |
| T5.195 | M3FD-N · survival · real · both · E1_a0.3 | boot_unit | cluster |
| T5.196 | M3FD-N · survival · real · both · E1_a0.7 | survival | 0.9610894941634242 |
| T5.196 | M3FD-N · survival · real · both · E1_a0.7 | ci_lo | 0.9321259985475672 |
| T5.196 | M3FD-N · survival · real · both · E1_a0.7 | ci_hi | 0.9816205848777867 |
| T5.196 | M3FD-N · survival · real · both · E1_a0.7 | n_units | 257 |
| T5.196 | M3FD-N · survival · real · both · E1_a0.7 | seeds | 42 43 |
| T5.196 | M3FD-N · survival · real · both · E1_a0.7 | boot_unit | cluster |
| T5.197 | M3FD-N · survival · real · both · E2c-R2 | survival | 0.980544747081712 |
| T5.197 | M3FD-N · survival · real · both · E2c-R2 | ci_lo | 0.9603940751217979 |
| T5.197 | M3FD-N · survival · real · both · E2c-R2 | ci_hi | 0.9961393673893674 |
| T5.197 | M3FD-N · survival · real · both · E2c-R2 | n_units | 257 |
| T5.197 | M3FD-N · survival · real · both · E2c-R2 | seeds | 42 43 |
| T5.197 | M3FD-N · survival · real · both · E2c-R2 | boot_unit | cluster |
| T5.198 | M3FD-N · survival · real · both · E8_k3 | survival | 0.9416342412451362 |
| T5.198 | M3FD-N · survival · real · both · E8_k3 | ci_lo | 0.9057961529706351 |
| T5.198 | M3FD-N · survival · real · both · E8_k3 | ci_hi | 0.9713287250384024 |
| T5.198 | M3FD-N · survival · real · both · E8_k3 | n_units | 257 |
| T5.198 | M3FD-N · survival · real · both · E8_k3 | seeds | 42 43 |
| T5.198 | M3FD-N · survival · real · both · E8_k3 | boot_unit | cluster |
| T5.199 | M3FD-N · diff both - TG-only · false · both - TG-only · R2 | survival | 0.33974358974358976 |
| T5.199 | M3FD-N · diff both - TG-only · false · both - TG-only · R2 | ci_lo | 0.0 |
| T5.199 | M3FD-N · diff both - TG-only · false · both - TG-only · R2 | ci_hi | 0.6644252873563214 |
| T5.199 | M3FD-N · diff both - TG-only · false · both - TG-only · R2 | seeds | 42 43 |
| T5.199 | M3FD-N · diff both - TG-only · false · both - TG-only · R2 | boot_unit | cluster |
| T5.200 | M3FD-N · diff both - B-only · false · both - B-only · R2 | survival | 0.3477011494252874 |
| T5.200 | M3FD-N · diff both - B-only · false · both - B-only · R2 | ci_lo | 0.1118218478614016 |
| T5.200 | M3FD-N · diff both - B-only · false · both - B-only · R2 | ci_hi | 0.6607882718304713 |
| T5.200 | M3FD-N · diff both - B-only · false · both - B-only · R2 | seeds | 42 43 |
| T5.200 | M3FD-N · diff both - B-only · false · both - B-only · R2 | boot_unit | cluster |
| T5.201 | M3FD-N · diff both - single · false · both - single · R2 | survival | 0.3471877584780811 |
| T5.201 | M3FD-N · diff both - single · false · both - single · R2 | ci_lo | 0.1127439309056956 |
| T5.201 | M3FD-N · diff both - single · false · both - single · R2 | ci_hi | 0.6594011868198536 |
| T5.201 | M3FD-N · diff both - single · false · both - single · R2 | seeds | 42 43 |
| T5.201 | M3FD-N · diff both - single · false · both - single · R2 | boot_unit | cluster |
| T5.202 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | survival | 0.019230769230769218 |
| T5.202 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_lo | -0.36009090909090913 |
| T5.202 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_hi | 0.307738095238095 |
| T5.202 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | seeds | 42 43 |
| T5.202 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | boot_unit | cluster |
| T5.203 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.3 | survival | 0.22877984084880637 |
| T5.203 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.3 | ci_lo | -0.017487150658528752 |
| T5.203 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.3 | ci_hi | 0.4830928470754052 |
| T5.203 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.3 | seeds | 42 43 |
| T5.203 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.3 | boot_unit | cluster |
| T5.204 | M3FD-N · diff both - single · false · both - single · E1_a0.3 | survival | 0.2152605459057072 |
| T5.204 | M3FD-N · diff both - single · false · both - single · E1_a0.3 | ci_lo | -0.03491291612239243 |
| T5.204 | M3FD-N · diff both - single · false · both - single · E1_a0.3 | ci_hi | 0.4666155803845872 |
| T5.204 | M3FD-N · diff both - single · false · both - single · E1_a0.3 | seeds | 42 43 |
| T5.204 | M3FD-N · diff both - single · false · both - single · E1_a0.3 | boot_unit | cluster |
| T5.205 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | survival | 0.5448717948717949 |
| T5.205 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_lo | 0.2857142857142857 |
| T5.205 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_hi | 0.8250189393939392 |
| T5.205 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | seeds | 42 43 |
| T5.205 | M3FD-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | boot_unit | cluster |
| T5.206 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.7 | survival | 0.2889036251105217 |
| T5.206 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.7 | ci_lo | 0.0117758604920073 |
| T5.206 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.7 | ci_hi | 0.5874424723312704 |
| T5.206 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.7 | seeds | 42 43 |
| T5.206 | M3FD-N · diff both - B-only · false · both - B-only · E1_a0.7 | boot_unit | cluster |
| T5.207 | M3FD-N · diff both - single · false · both - single · E1_a0.7 | survival | 0.3054177005789909 |
| T5.207 | M3FD-N · diff both - single · false · both - single · E1_a0.7 | ci_lo | 0.027298568424639423 |
| T5.207 | M3FD-N · diff both - single · false · both - single · E1_a0.7 | ci_hi | 0.6034154216687385 |
| T5.207 | M3FD-N · diff both - single · false · both - single · E1_a0.7 | seeds | 42 43 |
| T5.207 | M3FD-N · diff both - single · false · both - single · E1_a0.7 | boot_unit | cluster |
| T5.208 | M3FD-N · diff both - TG-only · false · both - TG-only · E2c-R2 | survival | 0.5961538461538461 |
| T5.208 | M3FD-N · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_lo | 0.26430623973727424 |
| T5.208 | M3FD-N · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_hi | 0.8717948717948718 |
| T5.208 | M3FD-N · diff both - TG-only · false · both - TG-only · E2c-R2 | seeds | 42 43 |
| T5.208 | M3FD-N · diff both - TG-only · false · both - TG-only · E2c-R2 | boot_unit | cluster |
| T5.209 | M3FD-N · diff both - B-only · false · both - B-only · E2c-R2 | survival | 0.48209549071618035 |
| T5.209 | M3FD-N · diff both - B-only · false · both - B-only · E2c-R2 | ci_lo | 0.1458765388477703 |
| T5.209 | M3FD-N · diff both - B-only · false · both - B-only · E2c-R2 | ci_hi | 0.769912543105239 |
| T5.209 | M3FD-N · diff both - B-only · false · both - B-only · E2c-R2 | seeds | 42 43 |
| T5.209 | M3FD-N · diff both - B-only · false · both - B-only · E2c-R2 | boot_unit | cluster |
| T5.210 | M3FD-N · diff both - single · false · both - single · E2c-R2 | survival | 0.48945409429280395 |
| T5.210 | M3FD-N · diff both - single · false · both - single · E2c-R2 | ci_lo | 0.15410852713178297 |
| T5.210 | M3FD-N · diff both - single · false · both - single · E2c-R2 | ci_hi | 0.771599520727511 |
| T5.210 | M3FD-N · diff both - single · false · both - single · E2c-R2 | seeds | 42 43 |
| T5.210 | M3FD-N · diff both - single · false · both - single · E2c-R2 | boot_unit | cluster |
| T5.211 | M3FD-N · diff both - TG-only · false · both - TG-only · E8_k3 | survival | 0.33974358974358976 |
| T5.211 | M3FD-N · diff both - TG-only · false · both - TG-only · E8_k3 | ci_lo | 0.0 |
| T5.211 | M3FD-N · diff both - TG-only · false · both - TG-only · E8_k3 | ci_hi | 0.6644252873563214 |
| T5.211 | M3FD-N · diff both - TG-only · false · both - TG-only · E8_k3 | seeds | 42 43 |
| T5.211 | M3FD-N · diff both - TG-only · false · both - TG-only · E8_k3 | boot_unit | cluster |
| T5.212 | M3FD-N · diff both - B-only · false · both - B-only · E8_k3 | survival | 0.33443854995579136 |
| T5.212 | M3FD-N · diff both - B-only · false · both - B-only · E8_k3 | ci_lo | 0.09378186697335633 |
| T5.212 | M3FD-N · diff both - B-only · false · both - B-only · E8_k3 | ci_hi | 0.6474397590361446 |
| T5.212 | M3FD-N · diff both - B-only · false · both - B-only · E8_k3 | seeds | 42 43 |
| T5.212 | M3FD-N · diff both - B-only · false · both - B-only · E8_k3 | boot_unit | cluster |
| T5.213 | M3FD-N · diff both - single · false · both - single · E8_k3 | survival | 0.3347808105872622 |
| T5.213 | M3FD-N · diff both - single · false · both - single · E8_k3 | ci_lo | 0.09415946938004371 |
| T5.213 | M3FD-N · diff both - single · false · both - single · E8_k3 | ci_hi | 0.641433083300434 |
| T5.213 | M3FD-N · diff both - single · false · both - single · E8_k3 | seeds | 42 43 |
| T5.213 | M3FD-N · diff both - single · false · both - single · E8_k3 | boot_unit | cluster |
| T5.214 | M3FD-N · diff both - TG-only · real · both - TG-only · R2 | survival | 0.7630628126737076 |
| T5.214 | M3FD-N · diff both - TG-only · real · both - TG-only · R2 | ci_lo | 0.6533862303106411 |
| T5.214 | M3FD-N · diff both - TG-only · real · both - TG-only · R2 | ci_hi | 0.8356859736606571 |
| T5.214 | M3FD-N · diff both - TG-only · real · both - TG-only · R2 | seeds | 42 43 |
| T5.214 | M3FD-N · diff both - TG-only · real · both - TG-only · R2 | boot_unit | cluster |
| T5.215 | M3FD-N · diff both - B-only · real · both - B-only · R2 | survival | 0.5746814515455654 |
| T5.215 | M3FD-N · diff both - B-only · real · both - B-only · R2 | ci_lo | 0.48731034243672716 |
| T5.215 | M3FD-N · diff both - B-only · real · both - B-only · R2 | ci_hi | 0.6672262155597501 |
| T5.215 | M3FD-N · diff both - B-only · real · both - B-only · R2 | seeds | 42 43 |
| T5.215 | M3FD-N · diff both - B-only · real · both - B-only · R2 | boot_unit | cluster |
| T5.216 | M3FD-N · diff both - single · real · both - single · R2 | survival | 0.6304559935109972 |
| T5.216 | M3FD-N · diff both - single · real · both - single · R2 | ci_lo | 0.544879436616681 |
| T5.216 | M3FD-N · diff both - single · real · both - single · R2 | ci_hi | 0.7119221844121958 |
| T5.216 | M3FD-N · diff both - single · real · both - single · R2 | seeds | 42 43 |
| T5.216 | M3FD-N · diff both - single · real · both - single · R2 | boot_unit | cluster |
| T5.217 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | survival | 0.67122607797983 |
| T5.217 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_lo | 0.5479197114978457 |
| T5.217 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_hi | 0.7605709845755565 |
| T5.217 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | seeds | 42 43 |
| T5.217 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | boot_unit | cluster |
| T5.218 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.3 | survival | 0.7485011940348357 |
| T5.218 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.3 | ci_lo | 0.6562267467578333 |
| T5.218 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.3 | ci_hi | 0.8290587514236146 |
| T5.218 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.3 | seeds | 42 43 |
| T5.218 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.3 | boot_unit | cluster |
| T5.219 | M3FD-N · diff both - single · real · both - single · E1_a0.3 | survival | 0.7256221566529911 |
| T5.219 | M3FD-N · diff both - single · real · both - single · E1_a0.3 | ci_lo | 0.6443515842820955 |
| T5.219 | M3FD-N · diff both - single · real · both - single · E1_a0.3 | ci_hi | 0.7926726594373875 |
| T5.219 | M3FD-N · diff both - single · real · both - single · E1_a0.3 | seeds | 42 43 |
| T5.219 | M3FD-N · diff both - single · real · both - single · E1_a0.3 | boot_unit | cluster |
| T5.220 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | survival | 0.8284364329389343 |
| T5.220 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_lo | 0.7350388246215078 |
| T5.220 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_hi | 0.8923031673147418 |
| T5.220 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | seeds | 42 43 |
| T5.220 | M3FD-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | boot_unit | cluster |
| T5.221 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.7 | survival | 0.3580852023179306 |
| T5.221 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.7 | ci_lo | 0.2790727100764546 |
| T5.221 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.7 | ci_hi | 0.44830813734485014 |
| T5.221 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.7 | seeds | 42 43 |
| T5.221 | M3FD-N · diff both - B-only · real · both - B-only · E1_a0.7 | boot_unit | cluster |
| T5.222 | M3FD-N · diff both - single · real · both - single · E1_a0.7 | survival | 0.49734327059846944 |
| T5.222 | M3FD-N · diff both - single · real · both - single · E1_a0.7 | ci_lo | 0.41300255692022697 |
| T5.222 | M3FD-N · diff both - single · real · both - single · E1_a0.7 | ci_hi | 0.5839760392013412 |
| T5.222 | M3FD-N · diff both - single · real · both - single · E1_a0.7 | seeds | 42 43 |
| T5.222 | M3FD-N · diff both - single · real · both - single · E1_a0.7 | boot_unit | cluster |
| T5.223 | M3FD-N · diff both - TG-only · real · both - TG-only · E2c-R2 | survival | 0.8529937266735488 |
| T5.223 | M3FD-N · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_lo | 0.7469406964642467 |
| T5.223 | M3FD-N · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_hi | 0.925503118202961 |
| T5.223 | M3FD-N · diff both - TG-only · real · both - TG-only · E2c-R2 | seeds | 42 43 |
| T5.223 | M3FD-N · diff both - TG-only · real · both - TG-only · E2c-R2 | boot_unit | cluster |
| T5.224 | M3FD-N · diff both - B-only · real · both - B-only · E2c-R2 | survival | 0.1908451762662614 |
| T5.224 | M3FD-N · diff both - B-only · real · both - B-only · E2c-R2 | ci_lo | 0.12764839443373754 |
| T5.224 | M3FD-N · diff both - B-only · real · both - B-only · E2c-R2 | ci_hi | 0.25476814857568086 |
| T5.224 | M3FD-N · diff both - B-only · real · both - B-only · E2c-R2 | seeds | 42 43 |
| T5.224 | M3FD-N · diff both - B-only · real · both - B-only · E2c-R2 | boot_unit | cluster |
| T5.225 | M3FD-N · diff both - single · real · both - single · E2c-R2 | survival | 0.38688915795784495 |
| T5.225 | M3FD-N · diff both - single · real · both - single · E2c-R2 | ci_lo | 0.290205909818694 |
| T5.225 | M3FD-N · diff both - single · real · both - single · E2c-R2 | ci_hi | 0.49150102344778834 |
| T5.225 | M3FD-N · diff both - single · real · both - single · E2c-R2 | seeds | 42 43 |
| T5.225 | M3FD-N · diff both - single · real · both - single · E2c-R2 | boot_unit | cluster |
| T5.226 | M3FD-N · diff both - TG-only · real · both - TG-only · E8_k3 | survival | 0.7324505677757485 |
| T5.226 | M3FD-N · diff both - TG-only · real · both - TG-only · E8_k3 | ci_lo | 0.6242003042100966 |
| T5.226 | M3FD-N · diff both - TG-only · real · both - TG-only · E8_k3 | ci_hi | 0.8088311140562326 |
| T5.226 | M3FD-N · diff both - TG-only · real · both - TG-only · E8_k3 | seeds | 42 43 |
| T5.226 | M3FD-N · diff both - TG-only · real · both - TG-only · E8_k3 | boot_unit | cluster |
| T5.227 | M3FD-N · diff both - B-only · real · both - B-only · E8_k3 | survival | 0.5489303785841919 |
| T5.227 | M3FD-N · diff both - B-only · real · both - B-only · E8_k3 | ci_lo | 0.4666282204331025 |
| T5.227 | M3FD-N · diff both - B-only · real · both - B-only · E8_k3 | ci_hi | 0.6384425206511399 |
| T5.227 | M3FD-N · diff both - B-only · real · both - B-only · E8_k3 | seeds | 42 43 |
| T5.227 | M3FD-N · diff both - B-only · real · both - B-only · E8_k3 | boot_unit | cluster |
| T5.228 | M3FD-N · diff both - single · real · both - single · E8_k3 | survival | 0.6032656611847131 |
| T5.228 | M3FD-N · diff both - single · real · both - single · E8_k3 | ci_lo | 0.5260491195671698 |
| T5.228 | M3FD-N · diff both - single · real · both - single · E8_k3 | ci_hi | 0.6794589545912033 |
| T5.228 | M3FD-N · diff both - single · real · both - single · E8_k3 | seeds | 42 43 |
| T5.228 | M3FD-N · diff both - single · real · both - single · E8_k3 | boot_unit | cluster |
| T5.229 | KAIST-N · survival · false · TG-only · R2 | survival | 0.19776119402985073 |
| T5.229 | KAIST-N · survival · false · TG-only · R2 | ci_lo | 0.14512255283792908 |
| T5.229 | KAIST-N · survival · false · TG-only · R2 | ci_hi | 0.2427631015000974 |
| T5.229 | KAIST-N · survival · false · TG-only · R2 | n_units | 536 |
| T5.229 | KAIST-N · survival · false · TG-only · R2 | seeds | 42 43 44 45 |
| T5.229 | KAIST-N · survival · false · TG-only · R2 | boot_unit | cluster |
| T5.230 | KAIST-N · survival · false · TG-only · E1_a0.3 | survival | 0.5522388059701493 |
| T5.230 | KAIST-N · survival · false · TG-only · E1_a0.3 | ci_lo | 0.4763760868753965 |
| T5.230 | KAIST-N · survival · false · TG-only · E1_a0.3 | ci_hi | 0.6137624870264659 |
| T5.230 | KAIST-N · survival · false · TG-only · E1_a0.3 | n_units | 536 |
| T5.230 | KAIST-N · survival · false · TG-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.230 | KAIST-N · survival · false · TG-only · E1_a0.3 | boot_unit | cluster |
| T5.231 | KAIST-N · survival · false · TG-only · E1_a0.7 | survival | 0.048507462686567165 |
| T5.231 | KAIST-N · survival · false · TG-only · E1_a0.7 | ci_lo | 0.018456032016723512 |
| T5.231 | KAIST-N · survival · false · TG-only · E1_a0.7 | ci_hi | 0.08260214382198725 |
| T5.231 | KAIST-N · survival · false · TG-only · E1_a0.7 | n_units | 536 |
| T5.231 | KAIST-N · survival · false · TG-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.231 | KAIST-N · survival · false · TG-only · E1_a0.7 | boot_unit | cluster |
| T5.232 | KAIST-N · survival · false · TG-only · E2c-R2 | survival | 0.19029850746268656 |
| T5.232 | KAIST-N · survival · false · TG-only · E2c-R2 | ci_lo | 0.1394313189756777 |
| T5.232 | KAIST-N · survival · false · TG-only · E2c-R2 | ci_hi | 0.23228199174406602 |
| T5.232 | KAIST-N · survival · false · TG-only · E2c-R2 | n_units | 536 |
| T5.232 | KAIST-N · survival · false · TG-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.232 | KAIST-N · survival · false · TG-only · E2c-R2 | boot_unit | cluster |
| T5.233 | KAIST-N · survival · false · TG-only · E8_k3 | survival | 0.21641791044776118 |
| T5.233 | KAIST-N · survival · false · TG-only · E8_k3 | ci_lo | 0.16702819956616052 |
| T5.233 | KAIST-N · survival · false · TG-only · E8_k3 | ci_hi | 0.26087154871469376 |
| T5.233 | KAIST-N · survival · false · TG-only · E8_k3 | n_units | 536 |
| T5.233 | KAIST-N · survival · false · TG-only · E8_k3 | seeds | 42 43 44 45 |
| T5.233 | KAIST-N · survival · false · TG-only · E8_k3 | boot_unit | cluster |
| T5.234 | KAIST-N · survival · false · B-only · R2 | survival | 0.2892271662763466 |
| T5.234 | KAIST-N · survival · false · B-only · R2 | ci_lo | 0.2553413650014902 |
| T5.234 | KAIST-N · survival · false · B-only · R2 | ci_hi | 0.3205265691647226 |
| T5.234 | KAIST-N · survival · false · B-only · R2 | n_units | 2562 |
| T5.234 | KAIST-N · survival · false · B-only · R2 | seeds | 42 43 44 45 |
| T5.234 | KAIST-N · survival · false · B-only · R2 | boot_unit | cluster |
| T5.235 | KAIST-N · survival · false · B-only · E1_a0.3 | survival | 0.03669008587041374 |
| T5.235 | KAIST-N · survival · false · B-only · E1_a0.3 | ci_lo | 0.026110495497432547 |
| T5.235 | KAIST-N · survival · false · B-only · E1_a0.3 | ci_hi | 0.04936759880681459 |
| T5.235 | KAIST-N · survival · false · B-only · E1_a0.3 | n_units | 2562 |
| T5.235 | KAIST-N · survival · false · B-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.235 | KAIST-N · survival · false · B-only · E1_a0.3 | boot_unit | cluster |
| T5.236 | KAIST-N · survival · false · B-only · E1_a0.7 | survival | 0.6416861826697893 |
| T5.236 | KAIST-N · survival · false · B-only · E1_a0.7 | ci_lo | 0.6058612778389714 |
| T5.236 | KAIST-N · survival · false · B-only · E1_a0.7 | ci_hi | 0.6745838933482328 |
| T5.236 | KAIST-N · survival · false · B-only · E1_a0.7 | n_units | 2562 |
| T5.236 | KAIST-N · survival · false · B-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.236 | KAIST-N · survival · false · B-only · E1_a0.7 | boot_unit | cluster |
| T5.237 | KAIST-N · survival · false · B-only · E2c-R2 | survival | 0.3485558157689305 |
| T5.237 | KAIST-N · survival · false · B-only · E2c-R2 | ci_lo | 0.3134459824899734 |
| T5.237 | KAIST-N · survival · false · B-only · E2c-R2 | ci_hi | 0.3829460997939259 |
| T5.237 | KAIST-N · survival · false · B-only · E2c-R2 | n_units | 2562 |
| T5.237 | KAIST-N · survival · false · B-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.237 | KAIST-N · survival · false · B-only · E2c-R2 | boot_unit | cluster |
| T5.238 | KAIST-N · survival · false · B-only · E8_k3 | survival | 0.37236533957845436 |
| T5.238 | KAIST-N · survival · false · B-only · E8_k3 | ci_lo | 0.33816951788044447 |
| T5.238 | KAIST-N · survival · false · B-only · E8_k3 | ci_hi | 0.4081380517930625 |
| T5.238 | KAIST-N · survival · false · B-only · E8_k3 | n_units | 2562 |
| T5.238 | KAIST-N · survival · false · B-only · E8_k3 | seeds | 42 43 44 45 |
| T5.238 | KAIST-N · survival · false · B-only · E8_k3 | boot_unit | cluster |
| T5.239 | KAIST-N · survival · false · both · R2 | survival | 0.8 |
| T5.239 | KAIST-N · survival · false · both · R2 | ci_lo | 0.6399722222222223 |
| T5.239 | KAIST-N · survival · false · both · R2 | ci_hi | 0.9047843665768193 |
| T5.239 | KAIST-N · survival · false · both · R2 | n_units | 45 |
| T5.239 | KAIST-N · survival · false · both · R2 | seeds | 42 43 44 45 |
| T5.239 | KAIST-N · survival · false · both · R2 | boot_unit | cluster |
| T5.240 | KAIST-N · survival · false · both · E1_a0.3 | survival | 0.8888888888888888 |
| T5.240 | KAIST-N · survival · false · both · E1_a0.3 | ci_lo | 0.7368421052631579 |
| T5.240 | KAIST-N · survival · false · both · E1_a0.3 | ci_hi | 0.9811320754716981 |
| T5.240 | KAIST-N · survival · false · both · E1_a0.3 | n_units | 45 |
| T5.240 | KAIST-N · survival · false · both · E1_a0.3 | seeds | 42 43 44 45 |
| T5.240 | KAIST-N · survival · false · both · E1_a0.3 | boot_unit | cluster |
| T5.241 | KAIST-N · survival · false · both · E1_a0.7 | survival | 0.8444444444444444 |
| T5.241 | KAIST-N · survival · false · both · E1_a0.7 | ci_lo | 0.7142857142857143 |
| T5.241 | KAIST-N · survival · false · both · E1_a0.7 | ci_hi | 0.9310344827586207 |
| T5.241 | KAIST-N · survival · false · both · E1_a0.7 | n_units | 45 |
| T5.241 | KAIST-N · survival · false · both · E1_a0.7 | seeds | 42 43 44 45 |
| T5.241 | KAIST-N · survival · false · both · E1_a0.7 | boot_unit | cluster |
| T5.242 | KAIST-N · survival · false · both · E2c-R2 | survival | 0.8 |
| T5.242 | KAIST-N · survival · false · both · E2c-R2 | ci_lo | 0.6399722222222223 |
| T5.242 | KAIST-N · survival · false · both · E2c-R2 | ci_hi | 0.9047843665768193 |
| T5.242 | KAIST-N · survival · false · both · E2c-R2 | n_units | 45 |
| T5.242 | KAIST-N · survival · false · both · E2c-R2 | seeds | 42 43 44 45 |
| T5.242 | KAIST-N · survival · false · both · E2c-R2 | boot_unit | cluster |
| T5.243 | KAIST-N · survival · false · both · E8_k3 | survival | 0.8 |
| T5.243 | KAIST-N · survival · false · both · E8_k3 | ci_lo | 0.6399722222222223 |
| T5.243 | KAIST-N · survival · false · both · E8_k3 | ci_hi | 0.9047843665768193 |
| T5.243 | KAIST-N · survival · false · both · E8_k3 | n_units | 45 |
| T5.243 | KAIST-N · survival · false · both · E8_k3 | seeds | 42 43 44 45 |
| T5.243 | KAIST-N · survival · false · both · E8_k3 | boot_unit | cluster |
| T5.244 | KAIST-N · survival · real · TG-only · R2 | survival | 0.21014492753623187 |
| T5.244 | KAIST-N · survival · real · TG-only · R2 | ci_lo | 0.1417306430446194 |
| T5.244 | KAIST-N · survival · real · TG-only · R2 | ci_hi | 0.28025598340088786 |
| T5.244 | KAIST-N · survival · real · TG-only · R2 | n_units | 138 |
| T5.244 | KAIST-N · survival · real · TG-only · R2 | seeds | 42 43 44 45 |
| T5.244 | KAIST-N · survival · real · TG-only · R2 | boot_unit | cluster |
| T5.245 | KAIST-N · survival · real · TG-only · E1_a0.3 | survival | 0.5072463768115942 |
| T5.245 | KAIST-N · survival · real · TG-only · E1_a0.3 | ci_lo | 0.4010714285714286 |
| T5.245 | KAIST-N · survival · real · TG-only · E1_a0.3 | ci_hi | 0.6242237261146495 |
| T5.245 | KAIST-N · survival · real · TG-only · E1_a0.3 | n_units | 138 |
| T5.245 | KAIST-N · survival · real · TG-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.245 | KAIST-N · survival · real · TG-only · E1_a0.3 | boot_unit | cluster |
| T5.246 | KAIST-N · survival · real · TG-only · E1_a0.7 | survival | 0.07971014492753623 |
| T5.246 | KAIST-N · survival · real · TG-only · E1_a0.7 | ci_lo | 0.0357079533941236 |
| T5.246 | KAIST-N · survival · real · TG-only · E1_a0.7 | ci_hi | 0.12698631938963428 |
| T5.246 | KAIST-N · survival · real · TG-only · E1_a0.7 | n_units | 138 |
| T5.246 | KAIST-N · survival · real · TG-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.246 | KAIST-N · survival · real · TG-only · E1_a0.7 | boot_unit | cluster |
| T5.247 | KAIST-N · survival · real · TG-only · E2c-R2 | survival | 0.2028985507246377 |
| T5.247 | KAIST-N · survival · real · TG-only · E2c-R2 | ci_lo | 0.13861005331302362 |
| T5.247 | KAIST-N · survival · real · TG-only · E2c-R2 | ci_hi | 0.2698437043529068 |
| T5.247 | KAIST-N · survival · real · TG-only · E2c-R2 | n_units | 138 |
| T5.247 | KAIST-N · survival · real · TG-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.247 | KAIST-N · survival · real · TG-only · E2c-R2 | boot_unit | cluster |
| T5.248 | KAIST-N · survival · real · TG-only · E8_k3 | survival | 0.2463768115942029 |
| T5.248 | KAIST-N · survival · real · TG-only · E8_k3 | ci_lo | 0.17777412280701754 |
| T5.248 | KAIST-N · survival · real · TG-only · E8_k3 | ci_hi | 0.31819187449718417 |
| T5.248 | KAIST-N · survival · real · TG-only · E8_k3 | n_units | 138 |
| T5.248 | KAIST-N · survival · real · TG-only · E8_k3 | seeds | 42 43 44 45 |
| T5.248 | KAIST-N · survival · real · TG-only · E8_k3 | boot_unit | cluster |
| T5.249 | KAIST-N · survival · real · B-only · R2 | survival | 0.3071104387291982 |
| T5.249 | KAIST-N · survival · real · B-only · R2 | ci_lo | 0.269569817655485 |
| T5.249 | KAIST-N · survival · real · B-only · R2 | ci_hi | 0.3435253033475158 |
| T5.249 | KAIST-N · survival · real · B-only · R2 | n_units | 3305 |
| T5.249 | KAIST-N · survival · real · B-only · R2 | seeds | 42 43 44 45 |
| T5.249 | KAIST-N · survival · real · B-only · R2 | boot_unit | cluster |
| T5.250 | KAIST-N · survival · real · B-only · E1_a0.3 | survival | 0.0529500756429652 |
| T5.250 | KAIST-N · survival · real · B-only · E1_a0.3 | ci_lo | 0.0409300140282115 |
| T5.250 | KAIST-N · survival · real · B-only · E1_a0.3 | ci_hi | 0.06689692614748866 |
| T5.250 | KAIST-N · survival · real · B-only · E1_a0.3 | n_units | 3305 |
| T5.250 | KAIST-N · survival · real · B-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.250 | KAIST-N · survival · real · B-only · E1_a0.3 | boot_unit | cluster |
| T5.251 | KAIST-N · survival · real · B-only · E1_a0.7 | survival | 0.6438729198184568 |
| T5.251 | KAIST-N · survival · real · B-only · E1_a0.7 | ci_lo | 0.607666862245811 |
| T5.251 | KAIST-N · survival · real · B-only · E1_a0.7 | ci_hi | 0.6792031767412191 |
| T5.251 | KAIST-N · survival · real · B-only · E1_a0.7 | n_units | 3305 |
| T5.251 | KAIST-N · survival · real · B-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.251 | KAIST-N · survival · real · B-only · E1_a0.7 | boot_unit | cluster |
| T5.252 | KAIST-N · survival · real · B-only · E2c-R2 | survival | 0.3588502269288956 |
| T5.252 | KAIST-N · survival · real · B-only · E2c-R2 | ci_lo | 0.32298859866782814 |
| T5.252 | KAIST-N · survival · real · B-only · E2c-R2 | ci_hi | 0.39184183476667633 |
| T5.252 | KAIST-N · survival · real · B-only · E2c-R2 | n_units | 3305 |
| T5.252 | KAIST-N · survival · real · B-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.252 | KAIST-N · survival · real · B-only · E2c-R2 | boot_unit | cluster |
| T5.253 | KAIST-N · survival · real · B-only · E8_k3 | survival | 0.38608169440242057 |
| T5.253 | KAIST-N · survival · real · B-only · E8_k3 | ci_lo | 0.3489537849522935 |
| T5.253 | KAIST-N · survival · real · B-only · E8_k3 | ci_hi | 0.42215101640806163 |
| T5.253 | KAIST-N · survival · real · B-only · E8_k3 | n_units | 3305 |
| T5.253 | KAIST-N · survival · real · B-only · E8_k3 | seeds | 42 43 44 45 |
| T5.253 | KAIST-N · survival · real · B-only · E8_k3 | boot_unit | cluster |
| T5.254 | KAIST-N · survival · real · both · R2 | survival | 0.88 |
| T5.254 | KAIST-N · survival · real · both · R2 | ci_lo | 0.7082720588235295 |
| T5.254 | KAIST-N · survival · real · both · R2 | ci_hi | 1.0 |
| T5.254 | KAIST-N · survival · real · both · R2 | n_units | 25 |
| T5.254 | KAIST-N · survival · real · both · R2 | seeds | 42 43 44 45 |
| T5.254 | KAIST-N · survival · real · both · R2 | boot_unit | cluster |
| T5.255 | KAIST-N · survival · real · both · E1_a0.3 | survival | 0.88 |
| T5.255 | KAIST-N · survival · real · both · E1_a0.3 | ci_lo | 0.7333333333333333 |
| T5.255 | KAIST-N · survival · real · both · E1_a0.3 | ci_hi | 1.0 |
| T5.255 | KAIST-N · survival · real · both · E1_a0.3 | n_units | 25 |
| T5.255 | KAIST-N · survival · real · both · E1_a0.3 | seeds | 42 43 44 45 |
| T5.255 | KAIST-N · survival · real · both · E1_a0.3 | boot_unit | cluster |
| T5.256 | KAIST-N · survival · real · both · E1_a0.7 | survival | 0.92 |
| T5.256 | KAIST-N · survival · real · both · E1_a0.7 | ci_lo | 0.76 |
| T5.256 | KAIST-N · survival · real · both · E1_a0.7 | ci_hi | 1.0 |
| T5.256 | KAIST-N · survival · real · both · E1_a0.7 | n_units | 25 |
| T5.256 | KAIST-N · survival · real · both · E1_a0.7 | seeds | 42 43 44 45 |
| T5.256 | KAIST-N · survival · real · both · E1_a0.7 | boot_unit | cluster |
| T5.257 | KAIST-N · survival · real · both · E2c-R2 | survival | 0.88 |
| T5.257 | KAIST-N · survival · real · both · E2c-R2 | ci_lo | 0.7082720588235295 |
| T5.257 | KAIST-N · survival · real · both · E2c-R2 | ci_hi | 1.0 |
| T5.257 | KAIST-N · survival · real · both · E2c-R2 | n_units | 25 |
| T5.257 | KAIST-N · survival · real · both · E2c-R2 | seeds | 42 43 44 45 |
| T5.257 | KAIST-N · survival · real · both · E2c-R2 | boot_unit | cluster |
| T5.258 | KAIST-N · survival · real · both · E8_k3 | survival | 0.88 |
| T5.258 | KAIST-N · survival · real · both · E8_k3 | ci_lo | 0.7082720588235295 |
| T5.258 | KAIST-N · survival · real · both · E8_k3 | ci_hi | 1.0 |
| T5.258 | KAIST-N · survival · real · both · E8_k3 | n_units | 25 |
| T5.258 | KAIST-N · survival · real · both · E8_k3 | seeds | 42 43 44 45 |
| T5.258 | KAIST-N · survival · real · both · E8_k3 | boot_unit | cluster |
| T5.259 | KAIST-N · diff both - TG-only · false · both - TG-only · R2 | survival | 0.6022388059701493 |
| T5.259 | KAIST-N · diff both - TG-only · false · both - TG-only · R2 | ci_lo | 0.4503986888571184 |
| T5.259 | KAIST-N · diff both - TG-only · false · both - TG-only · R2 | ci_hi | 0.7134005274393145 |
| T5.259 | KAIST-N · diff both - TG-only · false · both - TG-only · R2 | seeds | 42 43 44 45 |
| T5.259 | KAIST-N · diff both - TG-only · false · both - TG-only · R2 | boot_unit | cluster |
| T5.260 | KAIST-N · diff both - B-only · false · both - B-only · R2 | survival | 0.5107728337236535 |
| T5.260 | KAIST-N · diff both - B-only · false · both - B-only · R2 | ci_lo | 0.35384137915942576 |
| T5.260 | KAIST-N · diff both - B-only · false · both - B-only · R2 | ci_hi | 0.6217037563360123 |
| T5.260 | KAIST-N · diff both - B-only · false · both - B-only · R2 | seeds | 42 43 44 45 |
| T5.260 | KAIST-N · diff both - B-only · false · both - B-only · R2 | boot_unit | cluster |
| T5.261 | KAIST-N · diff both - single · false · both - single · R2 | survival | 0.5265978050355069 |
| T5.261 | KAIST-N · diff both - single · false · both - single · R2 | ci_lo | 0.3707668728386661 |
| T5.261 | KAIST-N · diff both - single · false · both - single · R2 | ci_hi | 0.6362023955268556 |
| T5.261 | KAIST-N · diff both - single · false · both - single · R2 | seeds | 42 43 44 45 |
| T5.261 | KAIST-N · diff both - single · false · both - single · R2 | boot_unit | cluster |
| T5.262 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | survival | 0.33665008291873955 |
| T5.262 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_lo | 0.19802162247474744 |
| T5.262 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | ci_hi | 0.4458161363333777 |
| T5.262 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.262 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.3 | boot_unit | cluster |
| T5.263 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.3 | survival | 0.8521988030184751 |
| T5.263 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.3 | ci_lo | 0.6992707240145796 |
| T5.263 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.3 | ci_hi | 0.9472731562120967 |
| T5.263 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.263 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.3 | boot_unit | cluster |
| T5.264 | KAIST-N · diff both - single · false · both - single · E1_a0.3 | survival | 0.7630012194247184 |
| T5.264 | KAIST-N · diff both - single · false · both - single · E1_a0.3 | ci_lo | 0.618886165577342 |
| T5.264 | KAIST-N · diff both - single · false · both - single · E1_a0.3 | ci_hi | 0.8563005648604272 |
| T5.264 | KAIST-N · diff both - single · false · both - single · E1_a0.3 | seeds | 42 43 44 45 |
| T5.264 | KAIST-N · diff both - single · false · both - single · E1_a0.3 | boot_unit | cluster |
| T5.265 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | survival | 0.7959369817578773 |
| T5.265 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_lo | 0.674705164592391 |
| T5.265 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | ci_hi | 0.8900773244781783 |
| T5.265 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.265 | KAIST-N · diff both - TG-only · false · both - TG-only · E1_a0.7 | boot_unit | cluster |
| T5.266 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.7 | survival | 0.20275826177465517 |
| T5.266 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.7 | ci_lo | 0.07896541052856383 |
| T5.266 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.7 | ci_hi | 0.2969482723403623 |
| T5.266 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.266 | KAIST-N · diff both - B-only · false · both - B-only · E1_a0.7 | boot_unit | cluster |
| T5.267 | KAIST-N · diff both - single · false · both - single · E1_a0.7 | survival | 0.30538698802094544 |
| T5.267 | KAIST-N · diff both - single · false · both - single · E1_a0.7 | ci_lo | 0.1781941550111997 |
| T5.267 | KAIST-N · diff both - single · false · both - single · E1_a0.7 | ci_hi | 0.40055293892331123 |
| T5.267 | KAIST-N · diff both - single · false · both - single · E1_a0.7 | seeds | 42 43 44 45 |
| T5.267 | KAIST-N · diff both - single · false · both - single · E1_a0.7 | boot_unit | cluster |
| T5.268 | KAIST-N · diff both - TG-only · false · both - TG-only · E2c-R2 | survival | 0.6097014925373134 |
| T5.268 | KAIST-N · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_lo | 0.4592566974088713 |
| T5.268 | KAIST-N · diff both - TG-only · false · both - TG-only · E2c-R2 | ci_hi | 0.7195952808741567 |
| T5.268 | KAIST-N · diff both - TG-only · false · both - TG-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.268 | KAIST-N · diff both - TG-only · false · both - TG-only · E2c-R2 | boot_unit | cluster |
| T5.269 | KAIST-N · diff both - B-only · false · both - B-only · E2c-R2 | survival | 0.4514441842310695 |
| T5.269 | KAIST-N · diff both - B-only · false · both - B-only · E2c-R2 | ci_lo | 0.2903455564043799 |
| T5.269 | KAIST-N · diff both - B-only · false · both - B-only · E2c-R2 | ci_hi | 0.5619916254359834 |
| T5.269 | KAIST-N · diff both - B-only · false · both - B-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.269 | KAIST-N · diff both - B-only · false · both - B-only · E2c-R2 | boot_unit | cluster |
| T5.270 | KAIST-N · diff both - single · false · both - single · E2c-R2 | survival | 0.47882504841833445 |
| T5.270 | KAIST-N · diff both - single · false · both - single · E2c-R2 | ci_lo | 0.3193156054790508 |
| T5.270 | KAIST-N · diff both - single · false · both - single · E2c-R2 | ci_hi | 0.5882699132533841 |
| T5.270 | KAIST-N · diff both - single · false · both - single · E2c-R2 | seeds | 42 43 44 45 |
| T5.270 | KAIST-N · diff both - single · false · both - single · E2c-R2 | boot_unit | cluster |
| T5.271 | KAIST-N · diff both - TG-only · false · both - TG-only · E8_k3 | survival | 0.5835820895522389 |
| T5.271 | KAIST-N · diff both - TG-only · false · both - TG-only · E8_k3 | ci_lo | 0.4269662921348314 |
| T5.271 | KAIST-N · diff both - TG-only · false · both - TG-only · E8_k3 | ci_hi | 0.6947668340920194 |
| T5.271 | KAIST-N · diff both - TG-only · false · both - TG-only · E8_k3 | seeds | 42 43 44 45 |
| T5.271 | KAIST-N · diff both - TG-only · false · both - TG-only · E8_k3 | boot_unit | cluster |
| T5.272 | KAIST-N · diff both - B-only · false · both - B-only · E8_k3 | survival | 0.4276346604215457 |
| T5.272 | KAIST-N · diff both - B-only · false · both - B-only · E8_k3 | ci_lo | 0.2669751655351742 |
| T5.272 | KAIST-N · diff both - B-only · false · both - B-only · E8_k3 | ci_hi | 0.5388420659026484 |
| T5.272 | KAIST-N · diff both - B-only · false · both - B-only · E8_k3 | seeds | 42 43 44 45 |
| T5.272 | KAIST-N · diff both - B-only · false · both - B-only · E8_k3 | boot_unit | cluster |
| T5.273 | KAIST-N · diff both - single · false · both - single · E8_k3 | survival | 0.4546158812136863 |
| T5.273 | KAIST-N · diff both - single · false · both - single · E8_k3 | ci_lo | 0.2941705555738372 |
| T5.273 | KAIST-N · diff both - single · false · both - single · E8_k3 | ci_hi | 0.5655717734885124 |
| T5.273 | KAIST-N · diff both - single · false · both - single · E8_k3 | seeds | 42 43 44 45 |
| T5.273 | KAIST-N · diff both - single · false · both - single · E8_k3 | boot_unit | cluster |
| T5.274 | KAIST-N · diff both - TG-only · real · both - TG-only · R2 | survival | 0.6698550724637682 |
| T5.274 | KAIST-N · diff both - TG-only · real · both - TG-only · R2 | ci_lo | 0.49239801591633214 |
| T5.274 | KAIST-N · diff both - TG-only · real · both - TG-only · R2 | ci_hi | 0.819878597122302 |
| T5.274 | KAIST-N · diff both - TG-only · real · both - TG-only · R2 | seeds | 42 43 44 45 |
| T5.274 | KAIST-N · diff both - TG-only · real · both - TG-only · R2 | boot_unit | cluster |
| T5.275 | KAIST-N · diff both - B-only · real · both - B-only · R2 | survival | 0.5728895612708018 |
| T5.275 | KAIST-N · diff both - B-only · real · both - B-only · R2 | ci_lo | 0.3971426336424383 |
| T5.275 | KAIST-N · diff both - B-only · real · both - B-only · R2 | ci_hi | 0.7133304939440981 |
| T5.275 | KAIST-N · diff both - B-only · real · both - B-only · R2 | seeds | 42 43 44 45 |
| T5.275 | KAIST-N · diff both - B-only · real · both - B-only · R2 | boot_unit | cluster |
| T5.276 | KAIST-N · diff both - single · real · both - single · R2 | survival | 0.5767760673830962 |
| T5.276 | KAIST-N · diff both - single · real · both - single · R2 | ci_lo | 0.40028844977602085 |
| T5.276 | KAIST-N · diff both - single · real · both - single · R2 | ci_hi | 0.7157599597339583 |
| T5.276 | KAIST-N · diff both - single · real · both - single · R2 | seeds | 42 43 44 45 |
| T5.276 | KAIST-N · diff both - single · real · both - single · R2 | boot_unit | cluster |
| T5.277 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | survival | 0.37275362318840577 |
| T5.277 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_lo | 0.21552522165104954 |
| T5.277 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | ci_hi | 0.5185285285285286 |
| T5.277 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.277 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.3 | boot_unit | cluster |
| T5.278 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.3 | survival | 0.8270499243570348 |
| T5.278 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.3 | ci_lo | 0.677296838449074 |
| T5.278 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.3 | ci_hi | 0.9473859699879393 |
| T5.278 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.3 | seeds | 42 43 44 45 |
| T5.278 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.3 | boot_unit | cluster |
| T5.279 | KAIST-N · diff both - single · real · both - single · E1_a0.3 | survival | 0.808841126924194 |
| T5.279 | KAIST-N · diff both - single · real · both - single · E1_a0.3 | ci_lo | 0.660293233844027 |
| T5.279 | KAIST-N · diff both - single · real · both - single · E1_a0.3 | ci_hi | 0.9300061818730563 |
| T5.279 | KAIST-N · diff both - single · real · both - single · E1_a0.3 | seeds | 42 43 44 45 |
| T5.279 | KAIST-N · diff both - single · real · both - single · E1_a0.3 | boot_unit | cluster |
| T5.280 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | survival | 0.8402898550724638 |
| T5.280 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_lo | 0.6783622425198099 |
| T5.280 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | ci_hi | 0.9527703412073489 |
| T5.280 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.280 | KAIST-N · diff both - TG-only · real · both - TG-only · E1_a0.7 | boot_unit | cluster |
| T5.281 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.7 | survival | 0.2761270801815432 |
| T5.281 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.7 | ci_lo | 0.11927371379558575 |
| T5.281 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.7 | ci_hi | 0.3827028047011519 |
| T5.281 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.7 | seeds | 42 43 44 45 |
| T5.281 | KAIST-N · diff both - B-only · real · both - B-only · E1_a0.7 | boot_unit | cluster |
| T5.282 | KAIST-N · diff both - single · real · both - single · E1_a0.7 | survival | 0.2987394713912286 |
| T5.282 | KAIST-N · diff both - single · real · both - single · E1_a0.7 | ci_lo | 0.14127468812299623 |
| T5.282 | KAIST-N · diff both - single · real · both - single · E1_a0.7 | ci_hi | 0.4045641443308131 |
| T5.282 | KAIST-N · diff both - single · real · both - single · E1_a0.7 | seeds | 42 43 44 45 |
| T5.282 | KAIST-N · diff both - single · real · both - single · E1_a0.7 | boot_unit | cluster |
| T5.283 | KAIST-N · diff both - TG-only · real · both - TG-only · E2c-R2 | survival | 0.6771014492753623 |
| T5.283 | KAIST-N · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_lo | 0.48913813459268 |
| T5.283 | KAIST-N · diff both - TG-only · real · both - TG-only · E2c-R2 | ci_hi | 0.8306541176883223 |
| T5.283 | KAIST-N · diff both - TG-only · real · both - TG-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.283 | KAIST-N · diff both - TG-only · real · both - TG-only · E2c-R2 | boot_unit | cluster |
| T5.284 | KAIST-N · diff both - B-only · real · both - B-only · E2c-R2 | survival | 0.5211497730711043 |
| T5.284 | KAIST-N · diff both - B-only · real · both - B-only · E2c-R2 | ci_lo | 0.3424407761098458 |
| T5.284 | KAIST-N · diff both - B-only · real · both - B-only · E2c-R2 | ci_hi | 0.6614740255236216 |
| T5.284 | KAIST-N · diff both - B-only · real · both - B-only · E2c-R2 | seeds | 42 43 44 45 |
| T5.284 | KAIST-N · diff both - B-only · real · both - B-only · E2c-R2 | boot_unit | cluster |
| T5.285 | KAIST-N · diff both - single · real · both - single · E2c-R2 | survival | 0.5274005227998838 |
| T5.285 | KAIST-N · diff both - single · real · both - single · E2c-R2 | ci_lo | 0.3481533914291931 |
| T5.285 | KAIST-N · diff both - single · real · both - single · E2c-R2 | ci_hi | 0.6659944809958415 |
| T5.285 | KAIST-N · diff both - single · real · both - single · E2c-R2 | seeds | 42 43 44 45 |
| T5.285 | KAIST-N · diff both - single · real · both - single · E2c-R2 | boot_unit | cluster |
| T5.286 | KAIST-N · diff both - TG-only · real · both - TG-only · E8_k3 | survival | 0.6336231884057971 |
| T5.286 | KAIST-N · diff both - TG-only · real · both - TG-only · E8_k3 | ci_lo | 0.4550344236633324 |
| T5.286 | KAIST-N · diff both - TG-only · real · both - TG-only · E8_k3 | ci_hi | 0.7817738355774638 |
| T5.286 | KAIST-N · diff both - TG-only · real · both - TG-only · E8_k3 | seeds | 42 43 44 45 |
| T5.286 | KAIST-N · diff both - TG-only · real · both - TG-only · E8_k3 | boot_unit | cluster |
| T5.287 | KAIST-N · diff both - B-only · real · both - B-only · E8_k3 | survival | 0.49391830559757943 |
| T5.287 | KAIST-N · diff both - B-only · real · both - B-only · E8_k3 | ci_lo | 0.31851973760701274 |
| T5.287 | KAIST-N · diff both - B-only · real · both - B-only · E8_k3 | ci_hi | 0.6324553951787537 |
| T5.287 | KAIST-N · diff both - B-only · real · both - B-only · E8_k3 | seeds | 42 43 44 45 |
| T5.287 | KAIST-N · diff both - B-only · real · both - B-only · E8_k3 | boot_unit | cluster |
| T5.288 | KAIST-N · diff both - single · real · both - single · E8_k3 | survival | 0.4995178623293639 |
| T5.288 | KAIST-N · diff both - single · real · both - single · E8_k3 | ci_lo | 0.3256442213194486 |
| T5.288 | KAIST-N · diff both - single · real · both - single · E8_k3 | ci_hi | 0.636450797817085 |
| T5.288 | KAIST-N · diff both - single · real · both - single · E8_k3 | seeds | 42 43 44 45 |
| T5.288 | KAIST-N · diff both - single · real · both - single · E8_k3 | boot_unit | cluster |

## T6_hypotheses.csv (6 dòng)

Nguồn: P4/P7/stats_cp3/kaistN/{deltas,criteria}.csv + stats_cp3/mech/kaistN/mech_survival_diff.csv (cp3_hyp.py)

| # | khóa | trường | giá trị |
|---|---|---|---|
| T6.1 | R2 đạt tiêu chí 1–4 so với TG · H1 | verdict | ĐẠT |
| T6.1 | R2 đạt tiêu chí 1–4 so với TG · H1 | numbers | tiêu chí 1–4 = True/True/True/True; Δrecall người +0.145 [+0.087; +0.197], Δpearson +0.362 [+0.334; +0.390], ΔDISTS -0.044 [-0.047; -0.041], Δfalse_hot +0.620 [+0.437; +0.807] |
| T6.1 | R2 đạt tiêu chí 1–4 so với TG · H1 | seeds | 42 43 44 45 |
| T6.2 | không luật vùng/trọng số nào đạt tiêu chí 5 so với R2; Δfalse_hot(E2c-R2 − R2) > 0 (ước lượng điểm) · H2 | verdict | ĐẠT |
| T6.2 | không luật vùng/trọng số nào đạt tiêu chí 5 so với R2; Δfalse_hot(E2c-R2 − R2) > 0 (ước lượng điểm) · H2 | numbers | luật đạt tiêu chí 5: không có; Δfalse_hot(E2c-R2 − R2) +0.136 [+0.087; +0.186] |
| T6.2 | không luật vùng/trọng số nào đạt tiêu chí 5 so với R2; Δfalse_hot(E2c-R2 − R2) > 0 (ước lượng điểm) · H2 | seeds | 42 43 44 45 |
| T6.3 | Δ sống(both − nhóm đơn nguồn) ≥ 0,2 và CI dưới > 0 cho cả TG-only và B-only; CI trên < 0,2 ở một nhóm → KHÔNG ĐẠT · H3 | verdict | ĐẠT |
| T6.3 | Δ sống(both − nhóm đơn nguồn) ≥ 0,2 và CI dưới > 0 cho cả TG-only và B-only; CI trên < 0,2 ở một nhóm → KHÔNG ĐẠT · H3 | numbers | both − TG-only +0.602 [+0.450; +0.713]; both − B-only +0.511 [+0.354; +0.622]; gộp +0.527 [+0.371; +0.636] (bootstrap theo cụm, seed 42 43 44 45) |
| T6.3 | Δ sống(both − nhóm đơn nguồn) ≥ 0,2 và CI dưới > 0 cho cả TG-only và B-only; CI trên < 0,2 ở một nhóm → KHÔNG ĐẠT · H3 | seeds | 42 43 44 45 |
| T6.4 | theo nhánh |g| (TEST_LOG #35) · H4 | verdict | ĐẠT |
| T6.4 | theo nhánh |g| (TEST_LOG #35) · H4 | numbers | g = pearson(B) − pearson(TG) = +0.490 [+0.444; +0.538]; nguồn tốt hơn = B; pearson(R2) − pearson(B) = -0.128 [-0.149; -0.108]; |g| > 0,10 → dự đoán R2 < nguồn tốt hơn |
| T6.4 | theo nhánh |g| (TEST_LOG #35) · H4 | seeds | 42 43 44 45 |
| T6.5 | CI dưới Δrecall(R2-1 − TG-ens-2) > 0 · H5 | verdict | ĐẠT |
| T6.5 | CI dưới Δrecall(R2-1 − TG-ens-2) > 0 · H5 | numbers | recall người R2-1 − TG-ens-2 = +0.124 [+0.068; +0.176]; thêm: R2-1 − B′-ens-2 = -0.030 [-0.077; +0.022] |
| T6.5 | CI dưới Δrecall(R2-1 − TG-ens-2) > 0 · H5 | seeds | ens |
| T6.6 | E8 (κ*) đạt tiêu chí 5 so với R2 · H6 | verdict | KHÔNG ĐẠT |
| T6.6 | E8 (κ*) đạt tiêu chí 5 so với R2 · H6 | numbers | κ* = ∞ (D29: không κ nào thỏa ràng buộc trên MSRS) → E8 ≡ R2 giống từng bit → không thể đạt tiêu chí 5. Khám phá E8_k3: tiêu chí 5 (i) False (ii) True; Δrecall người +0.002 [+0.000; +0.009], Δfalse_hot +0.260 [+0.199; +0.323] |
| T6.6 | E8 (κ*) đạt tiêu chí 5 so với R2 · H6 | seeds | 42 43 44 45 |

## Quyết định D20–D29 (tiêu đề trong P4\P6\DECISIONS.md)

- D20: Fusion theo vùng ThermalGen + TherA (không fine-tune), ĐĂNG KÝ TRƯỚC (ghi 2026-12-11 02:3x, TRƯỚC khi sinh ảnh ghép)
- D21 — Biến thiên theo seed (12/12/2026)
- D22 — Quy tắc chuẩn bị dữ liệu FMB/M3FD (12/12/2026)
- D23 — Dữ liệu đa domain và đường ảnh vào mô hình (13/12/2026)
- D24 — Đặc tả luật fusion E0–E7 (13/12/2026)
- D25 — Kế hoạch phân tích (13/12/2026)
- D26 — TG style TARDAL (7) cho FMB, phân tích độ nhạy (13/12/2026)
- D27 — Phân tích cơ chế và biến thể khám phá (13/12/2026)
- D28 — KAIST-N, domain xác nhận chưa chạm (13–14/12/2026)
- D29 — Luật E8 "phục hồi có cổng" (13–14/12/2026)

## TEST_LOG #28–#37 (P4\P6\TEST_LOG.md)

- #28 (2026-12-11 02:20– (CPU, diag_eval_v2 + fusion_region.py + p6_objects_v2/paired, không GPU)): **night152 = report** — Fusion theo vùng (không fine-tune, D20): (0) Bước 0: diag_eval_v2 256 px tol 2 lại cho ThermalGen, NIGHT + dk, VLM night + dk, so với `P5\results\night152_hotpr
- #29 (2026-12-12 (12/12/2026), CP0+ G3/E): clean98 (TherA-B); night152 (TG) — TEST_LOG #29 (12/12/2026): Chạm clean98 (và night152 cho TG) để đo biến thiên theo seed theo D21. Cấu hình D20 giữ nguyên, không dò, không chọn tham số. Kết quả
- #30 (2026-12-13 (13/12/2026), CP1 Pha C (CPU, cp1_eval.py, ≤ 4 tiến trình 1 luồng, IDLE)): clean98 (MSRS) — TEST_LOG #30 (13/12/2026): Chạm MSRS clean98, seed 42–51, để đánh giá luật E0–E7 theo D24/D25. Không chọn tham số nào. (Trước khi ghi dòng này đã chạy thử evalu
- #31 (2026-12-13 (13/12/2026), CP1 Pha C trên domain xác nhận): M3FD-N (81), FMB (175; ZS 146) — TEST_LOG #31 (13/12/2026): Chạm các domain xác nhận (M3FD-N, FMB; KAIST-N không dùng) để đánh giá mốc và luật theo D24/D25. Ghi trước khi đánh giá ảnh đầu tiên.
- #32 (2026-12-13 (13/12/2026), CP2 C3 (CPU, cp2_eval.py, ≤ 4 tiến trình 1 luồng, IDLE)): FMB (175; ZS 146) — TEST_LOG #32 (13/12/2026): FMB với TG style 7 (D26). Chạm FMB để chạy lại toàn bộ luật D24 với TG7 làm nguồn TG (B′ = tone_match(B, TG7)), cộng R2-sym. Phân tíc
- #33 (2026-12-13 (13/12/2026), CP2 C1/C2 (CPU)): clean98 (MSRS) — TEST_LOG #33 (13/12/2026): MSRS, phân tích cơ chế và biến thể D27 (R2-sym, E1 α 0,4). Khám phá, 10 seed. Ghi trước khi đánh giá ảnh đầu tiên.
- #34 (2026-12-13 (13/12/2026), CP2 C2/C4 (CPU)): FMB (175; ZS 146), M3FD-N (81) — TEST_LOG #34 (13/12/2026): FMB và M3FD-N, biến thể D27 (khám phá); FMB thêm seed TherA-B 44/45 (C4). Ghi trước khi đánh giá ảnh đầu tiên.
- #37 (2026-12-13 (13/12/2026, 23:55), CP3 C1/C4 (CPU, cp3_eval.py e8grid, ≤ 5 tiến trình 1 luồng, IDLE)): clean98 (MSRS) — TEST_LOG #37 (13/12/2026): MSRS, dò κ cho luật E8 "phục hồi có cổng" (D29) và phân tích vật sát ngưỡng (khám phá). Lưới κ ∈ {0,5; 0,75; 1,0; 1,25; 1,5; 2,0; 3,0
- #35 (2026-12-14 (13/12/2026 23:5x), CP3 C2 (CPU, cp3_eval.py, ≤ 5 tiến trình 1 luồng, IDLE; GPU K1/K2)): KAIST-N (240 ảnh, 82 cụm; D28) — TEST_LOG #35: KAIST-N, kiểm định xác nhận H1–H6 (D28). Mốc TG, B, R2; mọi luật D24, R2-sym, E1 α 0,4, E8 (κ* = ∞ ≡ R2) và E8_k3 (khám phá); E7 (R2-1 so với TG-e
- #36 (2026-12-14 (13/12/2026 23:5x), CP3 C3 (CPU)): FMB (175; ZS 146), M3FD-N (81), MSRS (cơ chế) — TEST_LOG #36: FMB thêm seed TherA-B (s46 trở đi, TG10 s46+ ghép cặp, TG7 s42–51 có sẵn); cập nhật mọi bảng FMB (TG10, TG7); cơ chế C1-CP2 (tỉ lệ còn sống theo n
