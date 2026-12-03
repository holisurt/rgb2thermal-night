# Hướng Dẫn Thực Nghiệm Bước 2: Đánh Giá & So Sánh Trực Quan ThermalGen (Step-by-Step)

Tài liệu này hướng dẫn chi tiết từng bước để tự chạy, so sánh và kiểm định chất lượng sinh ảnh nhiệt của mô hình **ThermalGen** trên card đồ họa **NVIDIA GeForce RTX 5060 Ti (8GB VRAM)**.

---

## Mục tiêu của Bước 2
1. So sánh chất lượng ảnh nhiệt sinh ra giữa các biến thể mô hình:
   - **ThermalGen-B-2** (Base - SiT-B, nhẹ và nhanh nhất)
   - **ThermalGen-L-2** (Large - SiT-L, cân bằng)
   - **ThermalGen-XL-2** (Extra Large - SiT-XL, chất lượng cao nhất)
2. Khảo sát ảnh hưởng của trọng số hướng dẫn **Classifier-Free Guidance (CFG scale)**: `1.0` (mặc định), `2.0`, `4.0`, `7.5`.
3. Khảo sát khả năng chuyển đổi phong cách cảm biến (Style Disentanglement) bằng `dataset_index`:
   - `1000`: Unconditional (Phong cách nhiệt trung hòa)
   - `1`: BosonPlus Day (Cảm biến FLIR Boson ban ngày trên không)
   - `2`: BosonPlus Night (Cảm biến Boson ban đêm)
   - `7`: TARDAL / M3FD (Cảm biến nhiệt mặt đất)
   - `8`: Freiburg Day (Cảm biến mặt đất ngày)
   - `21`: FLIR ADAS (Cảm biến lái xe nhiệt FLIR)
4. Cho phép chạy trên ảnh RGB tùy ý do bạn tự chọn.

---

## Bước 2.1: Tạo Thư Mục Chứa Ảnh Đầu Vào và Ảnh Đầu Ra

Trong thư mục `W:\RGB2Thermal\ThermalGen`, tạo hai thư mục để quản lý gọn gàng:
- `inputs/`: Chứa các ảnh màu RGB bạn muốn dịch sang ảnh nhiệt.
- `outputs/`: Nơi lưu trữ các ảnh nhiệt được sinh ra để đối chiếu.

### Lệnh PowerShell:
```powershell
cd W:\RGB2Thermal\ThermalGen
mkdir inputs -ErrorAction SilentlyContinue
mkdir outputs -ErrorAction SilentlyContinue
```

*Mặc định, bạn có thể copy ảnh mẫu `test_color.png` vào thư mục `inputs/`:*
```powershell
Copy-Item test_color.png inputs/sample1.png
```
*(Bạn cũng có thể copy thêm bất kỳ ảnh chụp đường phố/phương tiện nào dạng `.png` hoặc `.jpg` vào thư mục `inputs/`)*.

---

## Bước 2.2: Tạo Script Chạy So Sánh Đa Cấu Hình (`eval_visual_comparison.py`)

Tạo một file script Python tên là `eval_visual_comparison.py` trong thư mục `W:\RGB2Thermal\ThermalGen` với nội dung dưới đây. Script này sẽ:
- Duyệt qua toàn bộ ảnh RGB trong thư mục `inputs/`.
- Tự động nạp mô hình (cho phép chọn Base, Large hoặc XL).
- Sinh ảnh nhiệt với nhiều mức CFG và nhiều phong cách cảm biến khác nhau.
- Ghép ảnh RGB gốc và các ảnh nhiệt kết quả thành một dải ảnh so sánh trực quan tiện theo dõi.

### Nội dung script `eval_visual_comparison.py`:

```python
import os
import glob
import torch
import torchvision.transforms.v2 as v2
from torchvision.transforms.functional import to_pil_image
from PIL import Image
from thermalgen_demo import ThermalGenSIT

def run_comparison(
    model_name="xjh19972/ThermalGen-XL-2", # Hoặc "xjh19972/ThermalGen-B-2"
    input_dir="inputs",
    output_dir="outputs",
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"=== Đang nạp mô hình {model_name} trên thiết bị: {device} ===")
    model = ThermalGenSIT.from_pretrained(model_name).to(device)
    model.eval()

    eval_transform = v2.Compose([
        v2.ToImage(),
        v2.Resize((256, 256), interpolation=v2.InterpolationMode.BILINEAR, antialias=True),
        v2.ToDtype(torch.float32, scale=True),
        v2.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
    ])

    # Danh sách các phong cách cảm biến muốn kiểm tra
    styles = {
        "Unconditional": 1000,
        "Boson_Night": 2,
        "M3FD_Ground": 7,
        "FLIR_ADAS": 21
    }

    # Danh sách các mức CFG muốn thử nghiệm
    cfg_scales = [1.0, 4.0]

    image_paths = glob.glob(os.path.join(input_dir, "*.*"))
    image_paths = [p for p in image_paths if p.lower().endswith(('.png', '.jpg', '.jpeg'))]

    if not image_paths:
        print(f"[!] Không tìm thấy ảnh nào trong thư mục '{input_dir}'.")
        return

    print(f"Tìm thấy {len(image_paths)} ảnh đầu vào. Bắt đầu xử lý...")

    for img_path in image_paths:
        base_name = os.path.splitext(os.path.basename(img_path))[0]
        print(f"\n--> Đang xử lý ảnh: {base_name}")

        rgb_raw = Image.open(img_path).convert("RGB")
        rgb_tensor = eval_transform(rgb_raw).unsqueeze(0).to(device)

        # Lưu lại ảnh RGB đã resize 256x256 để đối chiếu
        rgb_resized = to_pil_image((rgb_tensor[0].cpu() * 0.5 + 0.5).clamp(0, 1))
        rgb_resized.save(os.path.join(output_dir, f"{base_name}_0_RGB.png"))

        for style_name, style_idx in styles.items():
            for cfg in cfg_scales:
                with torch.no_grad():
                    idx_tensor = torch.ones(1, dtype=torch.long, device=device) * style_idx
                    if cfg > 1.0:
                        model.use_cfg = True
                        model.model_config["cfg_scale"] = cfg
                    else:
                        model.use_cfg = False

                    pred = model(rgb_tensor, idx_tensor)
                    pred = pred * 0.5 + 0.5
                    pred = torch.clamp(pred, 0, 1)

                    out_img = to_pil_image(pred[0].cpu())
                    out_filename = f"{base_name}_{style_name}_CFG{cfg}.png"
                    out_img.save(os.path.join(output_dir, out_filename))
                    print(f"    Đã lưu: {out_filename}")

    print(f"\n[OK] Hoàn tất toàn bộ! Các ảnh kết quả nằm trong: {output_dir}")

if __name__ == "__main__":
    run_comparison()
```

---

## Bước 2.3: Chạy Thực Nghiệm và Kiểm Tra Kết Quả

1. Kích hoạt môi trường ảo:
   ```powershell
   cd W:\RGB2Thermal\ThermalGen
   .\.venv\Scripts\Activate.ps1
   ```
2. Chạy script:
   ```powershell
   python eval_visual_comparison.py
   ```
3. Xem kết quả trong thư mục: [W:\RGB2Thermal\ThermalGen\outputs](file:///w:/RGB2Thermal/ThermalGen/outputs).

---

## Bước 2.4: So Sánh Base Model (B/2) vs Extra-Large (XL/2)

Để kiểm chứng sự đánh đổi giữa **tốc độ sinh ảnh** và **độ chi tiết**:
1. Mở file `eval_visual_comparison.py`.
2. Đổi dòng khai báo:
   ```python
   model_name="xjh19972/ThermalGen-B-2"
   ```
3. Chạy lại script và so sánh ảnh sinh ra giữa bản Base và bản XL.
