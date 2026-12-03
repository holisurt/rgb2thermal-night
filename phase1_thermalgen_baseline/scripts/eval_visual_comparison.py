import os
import glob
import torch
import torchvision.transforms.v2 as v2
from torchvision.transforms.functional import to_pil_image
from PIL import Image
from thermalgen_demo import ThermalGenSIT

def run_comparison(
    model_name="xjh19972/ThermalGen-XL-2",
    input_dir="inputs",
    output_dir="outputs",
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(input_dir, exist_ok=True)
    
    print(f"=== Đang nạp mô hình {model_name} trên thiết bị: {device} ===")
    model = ThermalGenSIT.from_pretrained(model_name).to(device)
    model.eval()

    eval_transform = v2.Compose([
        v2.ToImage(),
        v2.Resize((256, 256), interpolation=v2.InterpolationMode.BILINEAR, antialias=True),
        v2.ToDtype(torch.float32, scale=True),
        v2.Normalize(mean=[0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5])
    ])

    styles = {
        "Unconditional": 1000,
        "Boson_Night": 2,
        "M3FD_Ground": 7,
        "FLIR_ADAS": 21
    }

    cfg_scales = [1.0, 4.0]

    image_paths = glob.glob(os.path.join(input_dir, "*.*"))
    image_paths = [p for p in image_paths if p.lower().endswith(('.png', '.jpg', '.jpeg'))]

    if not image_paths:
        # Nếu chưa có ảnh trong inputs, tự lấy test_color.png làm mẫu
        default_img = "test_color.png"
        if os.path.exists(default_img):
            print(f"Thư mục '{input_dir}' trống. Tự động lấy {default_img} làm mẫu...")
            sample_dst = os.path.join(input_dir, "sample_test.png")
            Image.open(default_img).save(sample_dst)
            image_paths = [sample_dst]
        else:
            print(f"[!] Không tìm thấy ảnh nào trong thư mục '{input_dir}'.")
            return

    print(f"Tìm thấy {len(image_paths)} ảnh đầu vào. Bắt đầu xử lý...")

    for img_path in image_paths:
        base_name = os.path.splitext(os.path.basename(img_path))[0]
        print(f"\n--> Đang xử lý ảnh: {base_name}")

        rgb_raw = Image.open(img_path).convert("RGB")
        rgb_tensor = eval_transform(rgb_raw).unsqueeze(0).to(device)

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
                    print(f"    [+] Đã lưu: {out_filename}")

    print(f"\n[OK] Hoàn tất! Ảnh kết quả nằm trong thư mục: {output_dir}")

if __name__ == "__main__":
    run_comparison()
