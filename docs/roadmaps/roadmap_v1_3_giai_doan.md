# Lộ Trình Nghiên Cứu & Đánh Giá Toàn Diện RGB-to-Thermal (Step-by-Step)

Tài liệu này hướng dẫn chi tiết từng bước thực hiện nghiên cứu theo lộ trình 3 giai đoạn:
1. **Giai đoạn 1 (Hướng 2):** Khảo sát ảnh hưởng của Classifier-Free Guidance (CFG scale) trên ThermalGen.
2. **Giai đoạn 2 (Hướng 3):** Thử nghiệm trên ảnh thực tế tùy ý (In-the-wild / Custom Images) & Đánh giá khả năng tổng quát hóa.
3. **Giai đoạn 3 (Hướng 1):** Triển khai và so sánh trực tiếp với mô hình của bài báo thứ hai — **TherA (CVPR 2026)**.

---

# GIAI ĐOẠN 1: Khảo Sát Classifier-Free Guidance (CFG Ablation)

### Mục tiêu:
Tìm hiểu sự biến đổi của chất lượng ảnh nhiệt sinh ra và các chỉ số đo lường (PSNR, SSIM, FID, LPIPS) khi thay đổi hệ số khuếch đại hướng dẫn phong cách:
- `CFG = 1.0`: Mặc định (Unconditional / Không khuếch đại nhãn phong cách).
- `CFG = 2.0`: Khuếch đại vừa phải, cân bằng giữa màu nền và đặc trưng nhiệt.
- `CFG = 4.0`: Giá trị đề xuất chuẩn trong demo của tác giả bài báo.
- `CFG = 7.5`: Khuếch đại mạnh, ép mô hình bám sát cực đại theo phong cách cảm biến MSRS.

---

### Bước 1.1: Tạo script chạy khảo sát CFG (`eval_cfg_ablation.py`)

Tạo file `W:\RGB2Thermal\ThermalGen\eval_cfg_ablation.py` với nội dung dưới đây. Script sẽ tự động chạy qua các mức CFG trên 20 ảnh mẫu tiêu biểu của tập test MSRS, lưu ảnh so sánh và in ra bảng tổng hợp:

```python
import os
import torch
from PIL import Image
from tqdm import tqdm
import torchvision.transforms.v2 as v2
from torchvision.transforms.functional import to_pil_image
from thermalgen_demo import ThermalGenSIT
from utils.metrics import calculate_psnr, calculate_ssim

def run_cfg_ablation(
    model_name="xjh19972/ThermalGen-XL-2",
    msrs_raw_test_dir="datasets_raw/MSRS/test",
    output_dir="ablation_results_CFG",
    num_samples=20,
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    os.makedirs(output_dir, exist_ok=True)
    cfg_list = [1.0, 2.0, 4.0, 7.5]
    print(f"=== KHẢO SÁT CFG ABLATION TRÊN {model_name} ===")

    model = ThermalGenSIT.from_pretrained(model_name).to(device)
    model.eval()

    eval_transform = v2.Compose([
        v2.ToImage(),
        v2.Resize((256, 256), interpolation=v2.InterpolationMode.BILINEAR, antialias=True),
        v2.ToDtype(torch.float32, scale=True),
        v2.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
    ])

    thermal_gt_transform = v2.Compose([
        v2.ToImage(),
        v2.Resize((256, 256), interpolation=v2.InterpolationMode.BILINEAR, antialias=True),
        v2.ToDtype(torch.float32, scale=True),
    ])

    vi_dir = os.path.join(msrs_raw_test_dir, "vi")
    ir_dir = os.path.join(msrs_raw_test_dir, "ir")
    color_files = sorted(os.listdir(vi_dir))[:num_samples]

    dataset_idx = torch.ones(1, dtype=torch.long, device=device) * 10 # 10 là MSRS
    results_summary = {}

    for cfg in cfg_list:
        print(f"\n--> Đang chạy với CFG = {cfg}...")
        if cfg > 1.0:
            model.use_cfg = True
            model.model_config["cfg_scale"] = cfg
        else:
            model.use_cfg = False

        psnr_metric = None
        ssim_metric = None

        for idx, f in enumerate(tqdm(color_files, desc=f"CFG {cfg}")):
            vi_path = os.path.join(vi_dir, f)
            ir_path = os.path.join(ir_dir, f)

            rgb_img = Image.open(vi_path).convert("RGB")
            rgb_tensor = eval_transform(rgb_img).unsqueeze(0).to(device)

            gt_img = Image.open(ir_path).convert("L")
            gt_tensor = thermal_gt_transform(gt_img).unsqueeze(0).to(device)

            with torch.no_grad():
                pred = model(rgb_tensor, dataset_idx)
                pred = pred * 0.5 + 0.5
                pred = torch.clamp(pred, 0, 1)
                if pred.shape[1] > 1:
                    pred = pred[:, :1, :, :]

                psnr_metric = calculate_psnr(pred, gt_tensor, psnr_metric)
                ssim_metric = calculate_ssim(pred, gt_tensor, ssim_metric)

                # Lưu ảnh mẫu cho ca đầu tiên
                if idx == 0:
                    base_name = os.path.splitext(f)[0]
                    to_pil_image(pred[0].cpu()).save(os.path.join(output_dir, f"{base_name}_CFG_{cfg}.png"))
                    if cfg == 1.0:
                        to_pil_image(rgb_tensor[0].cpu() * 0.5 + 0.5).save(os.path.join(output_dir, f"{base_name}_RGB.png"))
                        to_pil_image(gt_tensor[0].cpu()).save(os.path.join(output_dir, f"{base_name}_GT_Thermal.png"))

        results_summary[cfg] = {
            "PSNR": psnr_metric.compute().item(),
            "SSIM": ssim_metric.compute().item()
        }

    print("\n" + "="*50)
    print(" BẢNG KẾT QUẢ KHẢO SÁT CFG ABLATION")
    print("="*50)
    print(f"{'CFG Scale':<12} | {'PSNR (dB)':<15} | {'SSIM':<10}")
    print("-" * 45)
    for cfg, m in results_summary.items():
        print(f"{cfg:<12} | {m['PSNR']:<15.4f} | {m['SSIM']:<10.4f}")
    print("="*50)

if __name__ == "__main__":
    run_cfg_ablation()
```

### Bước 1.2: Chạy thực thi
Trong PowerShell (`.venv`):
```powershell
python eval_cfg_ablation.py
```
*Kết quả:* Bạn sẽ nhận được bảng so sánh định lượng trực tiếp trên terminal và các file ảnh so sánh tại `ablation_results_CFG/`.

---

# GIAI ĐOẠN 2: Thử Nghiệm Trên Ảnh Thực Tế Tùy Ý (In-The-Wild)

### Mục tiêu:
Đánh giá năng lực của mô hình khi gặp dữ liệu hoàn toàn mới không thuộc tập huấn luyện: ảnh chụp ban đêm bằng điện thoại, ảnh đường phố thực tế ngoài mạng internet, hoặc ảnh camera giám sát.

---

### Bước 2.1: Chuẩn bị ảnh đầu vào
1. Thư mục `W:\RGB2Thermal\ThermalGen\inputs\` đã được tạo sẵn.
2. Bạn copy từ 3 đến 5 bức ảnh màu RGB bất kỳ dạng `.png` hoặc `.jpg` vào thư mục này (ví dụ: `inputs/street1.jpg`, `inputs/car_night.png`).

### Bước 2.2: Thực thi script so sánh đa phong cách
Chạy script `eval_visual_comparison.py` đã tạo sẵn ở Bước trước:
```powershell
python eval_visual_comparison.py
```

### Bước 2.3: Quan sát và đánh giá kết quả
Mở thư mục [W:\RGB2Thermal\ThermalGen\outputs](file:///w:/RGB2Thermal/ThermalGen/outputs) để quan sát:
1. `_Unconditional`: Xem mô hình tự suy luận mức nhiệt độ chung.
2. `_Boson_Night`: Xem mô hình gán dải màu xám trầm của cảm biến drone FLIR Boson ban đêm.
3. `_M3FD_Ground`: Xem mô hình gán độ tương phản cao cho người và xe cộ như camera giao thông mặt đất.

---

# GIAI ĐOẠN 3: Triển Khai & So Sánh Trực Tiếp Với TherA (CVPR 2026)

### Mục tiêu:
Thiết lập môi trường cho mô hình **TherA** ([arXiv:2602.19430](file:///w:/RGB2Thermal/new/2602.19430v2.pdf)), chạy thử nghiệm ở chế độ **Reference-Cache Mode** trên GPU RTX 5060 Ti và đặt cạnh đối chiếu với kết quả của ThermalGen.

---

### Bước 3.1: Tải mã nguồn TherA về máy
Mở PowerShell tại thư mục gốc `W:\RGB2Thermal`:

```powershell
cd W:\RGB2Thermal

# Tải repo chính thức của TherA từ GitHub
git clone https://github.com/donkeymouse/TherA.git
```

---

### Bước 3.2: Chuẩn bị môi trường cho TherA
Di chuyển vào thư mục `TherA` và cài đặt các gói phụ thuộc cần thiết:

```powershell
cd W:\RGB2Thermal\TherA

# Cài đặt requirements của TherA
pip install -r requirements.txt
```

---

### Bước 3.3: Tải Pretrained Weights từ Hugging Face
Tác giả TherA lưu trữ weights trên Hugging Face `donkeymouse/TherA`. Chạy lệnh sau để tải các trọng số cốt lõi về thư mục `weights/`:

```powershell
pip install huggingface_hub

# Tải weights về thư mục weights của TherA
huggingface-cli download donkeymouse/TherA --local-dir weights
```

> 💡 *Trọng số cần thiết nhất bao gồm:*
> - `weights/model.pt` (TherA Diffusion checkpoint)
> - `weights/merged_models/` (UNet & Adapter)
> - `weights/reference_caches/` (Chứa sẵn các vector nhiệt `SUNNY.pt`, `CLOUDY.pt`, `NIGHT.pt`)

---

### Bước 3.4: Chạy Inference TherA ở chế độ Reference-Cache
Chế độ **Reference-Cache Mode** sử dụng sẵn vector ngữ nghĩa nhiệt (không cần nạp mô hình LLaVA nặng), tiêu tốn cực ít VRAM (~4GB), rất mượt trên card RTX 5060 Ti:

```powershell
# Chạy suy luận trên ảnh mẫu hoặc thư mục ảnh
python infer_custom.py --input_dir ../ThermalGen/benchmark_results_MSRS --output_dir outputs_thera --reference_cache weights/reference_caches/NIGHT.pt
```

---

### Bước 3.5: Đặt lên bàn cân so sánh giữa ThermalGen và TherA
Lấy cùng 1 ảnh RGB (ví dụ `00004N` hoặc `00016N`), đặt 3 ảnh cạnh nhau:
1. **Ảnh nhiệt thật (Ground Truth).**
2. **Ảnh sinh bởi ThermalGen (Flow-based SiT).**
3. **Ảnh sinh bởi TherA (Vision-Language Guided Latent Diffusion).**

Viết nhận xét vào báo cáo về:
* Độ sắc nét vi mô.
* Tính hợp lý của nhiệt độ vật lý (người đi bộ, bóng tối, nguồn nhiệt đèn đường).
* Thời gian suy luận và dung lượng bộ nhớ tiêu thụ giữa 2 phương pháp.
