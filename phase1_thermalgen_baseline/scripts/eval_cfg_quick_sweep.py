import os
import torch
import numpy as np
from PIL import Image
from tqdm import tqdm
import torchvision.transforms.v2 as v2
from thermalgen_demo import ThermalGenSIT
from utils.metrics import calculate_psnr, calculate_ssim

def run_cfg_quick_sweep(
    model_name="xjh19972/ThermalGen-XL-2",
    msrs_raw_test_dir="datasets_raw/MSRS/test",
    num_samples=30,  # 30 ảnh mẫu đại diện theo đúng protocol
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    print("=" * 65)
    print(" BẮT ĐẦU CHẠY 1.2.1: CFG QUICK SWEEP (MSRS TEST SUBSET)")
    print(f" Model       : {model_name}")
    print(f" Device      : {device} (RTX 5060 Ti)")
    print(f" Samples     : {num_samples} ảnh")
    print("=" * 65)

    cfg_values = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.5, 8.0, 10.0]

    # Nạp mô hình 1 lần duy nhất
    print("--> Đang nạp mô hình...")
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

    color_files = sorted(os.listdir(vi_dir))
    pairs = []
    for f in color_files:
        ir_file = os.path.join(ir_dir, f)
        vi_file = os.path.join(vi_dir, f)
        if os.path.exists(ir_file):
            pairs.append((vi_file, ir_file))

    pairs = pairs[:num_samples]
    print(f"--> Đã chọn {len(pairs)} cặp ảnh để sweep.")

    # Load trước toàn bộ ảnh vào RAM/VRAM để sweep siêu nhanh
    cached_data = []
    for vi_path, ir_path in pairs:
        rgb_img = Image.open(vi_path).convert("RGB")
        rgb_tensor = eval_transform(rgb_img).unsqueeze(0).to(device)
        gt_img = Image.open(ir_path).convert("L")
        gt_tensor = thermal_gt_transform(gt_img).unsqueeze(0).to(device)
        cached_data.append((rgb_tensor, gt_tensor))

    dataset_idx = torch.ones(1, dtype=torch.long, device=device) * 10  # 10: MSRS

    sweep_results = {}

    for cfg in cfg_values:
        if cfg > 1.0:
            model.use_cfg = True
            model.model_config["cfg_scale"] = cfg
        else:
            model.use_cfg = False

        psnr_metric = None
        ssim_metric = None

        for rgb_tensor, gt_tensor in tqdm(cached_data, desc=f"CFG = {cfg:<4}"):
            with torch.no_grad():
                pred = model(rgb_tensor, dataset_idx)
                pred = pred * 0.5 + 0.5
                pred = torch.clamp(pred, 0, 1)
                if pred.shape[1] > 1:
                    pred = pred[:, :1, :, :]

                psnr_metric = calculate_psnr(pred, gt_tensor, psnr_metric)
                ssim_metric = calculate_ssim(pred, gt_tensor, ssim_metric)

        mean_psnr = psnr_metric.compute().item()
        mean_ssim = ssim_metric.compute().item()
        sweep_results[cfg] = {"PSNR": mean_psnr, "SSIM": mean_ssim}

    print("\n" + "=" * 55)
    print(" BẢNG KẾT QUẢ 1.2.1: CFG QUICK SWEEP (30 SAMPLES)")
    print("=" * 55)
    print(f" {'CFG Scale':<12} | {'PSNR (dB)':<15} | {'SSIM':<12} ")
    print("-" * 50)
    for cfg, metrics in sweep_results.items():
        print(f" {cfg:<12} | {metrics['PSNR']:<15.4f} | {metrics['SSIM']:<12.4f} ")
    print("=" * 55)

    # Tìm Top 3 CFG tốt nhất theo PSNR và SSIM
    sorted_by_psnr = sorted(sweep_results.items(), key=lambda x: x[1]["PSNR"], reverse=True)
    sorted_by_ssim = sorted(sweep_results.items(), key=lambda x: x[1]["SSIM"], reverse=True)

    print("\n[!] GỢI Ý TOP CFG:")
    print(f" - Top 3 theo PSNR: {[x[0] for x in sorted_by_psnr[:3]]}")
    print(f" - Top 3 theo SSIM: {[x[0] for x in sorted_by_ssim[:3]]}")

if __name__ == "__main__":
    run_cfg_quick_sweep()
