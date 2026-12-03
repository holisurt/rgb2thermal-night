# papers — danh mục bài báo

Đổi tên ngày 2026-12-03 theo mẫu `<năm>_<tác giả đầu>_<tên ngắn>.pdf`. Tên bài và tác giả được đọc từ metadata PDF, hoặc từ chữ trên trang đầu sau khi giải nén content stream. Riêng 4 bài có ghi chú † được nhận diện qua nội dung trang đầu (hình, tên mục) cộng với mã arXiv.

| File | Mã | Tên bài | Tác giả (đầu) | Nơi công bố | Vai trò trong dự án |
|---|---|---|---|---|---|
| `2025_Xiao_ThermalGen.pdf` | arXiv 2509.24878 | ThermalGen: Style-Disentangled Flow-Based Generative Models for RGB-to-Thermal Image Translation | Jiuhong Xiao, Roshan Nayak, Ning Zhang, Daniel Tortei, Giuseppe Loianno | NeurIPS 2025 | **Baseline chính** (Phase 0–4) |
| `2026_Lee_TherA.pdf` | arXiv 2602.19430 | TherA: Thermal-Aware Visual-Language Prompting for Controllable RGB-to-Thermal Infrared Translation | Dong-Guw Lee, Tai Hyoung Rhee, Hyunsoo Jang, Young-Sik Shin, Ukcheol Shin, Ayoung Kim | CVPR 2026 | Model so sánh (Phase 4), được chẩn đoán (P5) và fine-tune LoRA (P6) |
| `2025_Bansal_ThermalDiffusion.pdf` | arXiv 2506.20969 | ThermalDiffusion: Visual-to-Thermal Image-to-Image Translation for Autonomous Navigation | Shruti Bansal, Wenshan Wang, Yifei Liu, Parv Maheshwari, … | arXiv 2025 | Tham khảo (diffusion RGB→thermal) |
| `2025_Bhagat_ConditionalConsistencyTranslation.pdf` | arXiv 2501.01223 | Conditional Consistency Guided Image Translation and Enhancement | Amil Bhagat, Milind Jain, A. V. Subramanyam (IIIT Delhi) | arXiv 2025 | Tham khảo (consistency model, visible→IR + tăng sáng). ⚠ Gói review ChatGPT Phase 1 (`artifacts\…\05_REFERENCE_PAPER\ThermalGen_arXiv_2501.01223v2.pdf`) đặt **nhầm tên** file này là "ThermalGen" |
| `2018_Kniaz_ThermalGAN.pdf` | ECCVW 2018 | ThermalGAN: Multimodal Color-to-Thermal Image Translation for Person Re-Identification in Multispectral Dataset | Vladimir V. Kniaz, Vladimir A. Knyaz, Jiri Hladuvka, Walter G. Kropatsch, Vladimir Mizginov | ECCV Workshops 2018 | Tham khảo (GAN color→thermal) |
| `2026_Diykh_DroneRGB2Thermal_CropMonitoring.pdf` | doi 10.1016/j.eswa.2026.132061 | Drone-based RGB to thermal image translation: a novel approach for non-destructive crop monitoring | Mohammed Diykh, … | Expert Systems with Applications 2026 | Tham khảo (ứng dụng UAV/nông nghiệp) |
| `2017_Isola_pix2pix.pdf` † | arXiv 1611.07004 | Image-to-Image Translation with Conditional Adversarial Networks (pix2pix) | Phillip Isola, … | CVPR 2017 | Baseline GAN cổ điển (paired) |
| `2017_Zhu_CycleGAN.pdf` † | arXiv 1703.10593 | Unpaired Image-to-Image Translation using Cycle-Consistent Adversarial Networks (CycleGAN) | Jun-Yan Zhu, … | ICCV 2017 | Baseline GAN cổ điển (unpaired) |
| `2021_Liang_SwinIR.pdf` † | arXiv 2108.10257 | SwinIR: Image Restoration Using Swin Transformer | Jingyun Liang, … | ICCVW 2021 | Chưa xác định |
| `2024_Yang_DepthAnythingV2.pdf` † | arXiv 2406.09414 | Depth Anything V2 | Lihe Yang, … | NeurIPS 2024 | Chưa xác định |
| `2025_Ding_SAM2Long.pdf` | arXiv 2410.16268 | SAM2Long: Enhancing SAM 2 for Long Video Segmentation with a Training-Free Memory Tree | Shuangrui Ding, Rui Qian, Xiaoyi Dong, … | ICCV 2025 | Tham khảo cho đánh giá ổn định cấu trúc qua khung liên tiếp bằng segmentation (dự kiến) |

PDF không đưa lên repo GitHub (bản quyền). Repo chỉ chứa bản sao của danh mục này: `docs/papers_INDEX.md`.
