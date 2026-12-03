import os
import glob
import torch
import numpy as np
from PIL import Image
from tqdm import tqdm
import torchvision.transforms.v2 as v2
from torchvision.transforms.functional import to_pil_image
from thermalgen_demo import ThermalGenSIT
from utils.metrics import calculate_psnr, calculate_ssim, calculate_fid, calculate_lpips

def run_benchmark_msrs(
    model_name="xjh19972/ThermalGen-B-2",
    msrs_raw_test_dir="datasets_raw/MSRS/test",
    output_dir="benchmark_results_MSRS",
    max_samples=None,  # Đánh giá trên 50 ảnh đầu tiên để có kết quả nhanh (hoặc đặt None để chạy hết)
    cfg_scale=1.0,
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    os.makedirs(output_dir, exist_ok=True)
    print("=" * 60)
    print(" BẮT ĐẦU CHẠY BENCHMARK MSRS (EVALUATION)")
    print(f" Model       : {model_name}")
    print(f" Device      : {device} (RTX 5060 Ti)")
    print(f" Max Samples : {max_samples if max_samples else 'Toàn bộ tập test'}")
    print("=" * 60)

    # 1. Nạp mô hình
    model = ThermalGenSIT.from_pretrained(model_name).to(device)
    model.eval()
    if cfg_scale > 1.0:
        model.use_cfg = True
        model.model_config["cfg_scale"] = cfg_scale
    else:
        model.use_cfg = False

    # 2. Chuẩn bị danh sách cặp ảnh RGB - Thermal
    vi_dir = os.path.join(msrs_raw_test_dir, "vi")
    ir_dir = os.path.join(msrs_raw_test_dir, "ir")

    color_files = sorted(os.listdir(vi_dir))
    pairs = []
    for f in color_files:
        ir_file = os.path.join(ir_dir, f)
        vi_file = os.path.join(vi_dir, f)
        if os.path.exists(ir_file):
            pairs.append((vi_file, ir_file))

    if max_samples:
        pairs = pairs[:max_samples]

    print(f"--> Tìm thấy {len(pairs)} cặp ảnh RGB-TIR để đánh giá.")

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

    # Dataset index cho MSRS trong cấu hình bài báo là 10
    dataset_idx = torch.ones(1, dtype=torch.long, device=device) * 10

    psnr_metric = None
    ssim_metric = None
    fid_metric = None
    lpips_metric = None

    print("\n--> Đang sinh ảnh nhiệt và đo lường các chỉ số...")
    for idx, (vi_path, ir_path) in enumerate(tqdm(pairs, desc="Evaluating")):
        # Đọc RGB
        rgb_img = Image.open(vi_path).convert("RGB")
        rgb_tensor = eval_transform(rgb_img).unsqueeze(0).to(device)

        # Đọc Thermal Ground Truth
        ir_img = Image.open(ir_path).convert("L")
        gt_thermal_tensor = thermal_gt_transform(ir_img).unsqueeze(0).to(device)

        with torch.no_grad():
            pred = model(rgb_tensor, dataset_idx)
            pred = pred * 0.5 + 0.5
            pred = torch.clamp(pred, 0, 1)

            # Đảm bảo cùng kích thước & kênh màu
            if pred.shape[1] > 1 and gt_thermal_tensor.shape[1] == 1:
                # Nếu model xuất 1 kênh hoặc lặp 3 kênh
                pred = pred[:, :1, :, :]

            # Tính toán các chỉ số
            psnr_metric = calculate_psnr(pred, gt_thermal_tensor, psnr_metric)
            ssim_metric = calculate_ssim(pred, gt_thermal_tensor, ssim_metric)
            fid_metric = calculate_fid(pred, gt_thermal_tensor, fid_metric)
            lpips_metric = calculate_lpips(pred, gt_thermal_tensor, lpips_metric)

            # Lưu một vài ảnh mẫu đầu tiên để đối chiếu trực quan
            if idx < 5:
                fname = os.path.splitext(os.path.basename(vi_path))[0]
                to_pil_image(rgb_tensor[0].cpu() * 0.5 + 0.5).save(os.path.join(output_dir, f"{fname}_rgb.png"))
                to_pil_image(gt_thermal_tensor[0].cpu()).save(os.path.join(output_dir, f"{fname}_gt_thermal.png"))
                to_pil_image(pred[0].cpu()).save(os.path.join(output_dir, f"{fname}_pred_thermal.png"))

    mean_psnr = psnr_metric.compute().item()
    mean_ssim = ssim_metric.compute().item()
    mean_fid = fid_metric.compute().item()
    mean_lpips = lpips_metric.compute().item()

    print("\n" + "=" * 60)
    print(" KẾT QUẢ ĐÁNH GIÁ BENCHMARK (MSRS TEST SET)")
    print("=" * 60)
    print(f" PSNR  (Peak Signal-to-Noise Ratio) : {mean_psnr:.4f} dB  (Càng cao càng tốt)")
    print(f" SSIM  (Structural Similarity)      : {mean_ssim:.4f}     (Càng cao càng tốt, max 1.0)")
    print(f" FID   (Fréchet Inception Distance) : {mean_fid:.4f}      (Càng thấp càng tốt)")
    print(f" LPIPS (Perceptual Similarity)      : {mean_lpips:.4f}    (Càng thấp càng tốt)")
    print("=" * 60)
    print(f"Các ảnh mẫu kết quả đã được lưu tại: {output_dir}")

if __name__ == "__main__":
    run_benchmark_msrs()
