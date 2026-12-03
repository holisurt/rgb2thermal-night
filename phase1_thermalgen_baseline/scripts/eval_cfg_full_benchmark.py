import os
import torch
import numpy as np
from PIL import Image
from tqdm import tqdm
import torchvision.transforms.v2 as v2
from thermalgen_demo import ThermalGenSIT
from utils.metrics import calculate_psnr, calculate_ssim, calculate_fid, calculate_lpips

def run_cfg_full_benchmark(
    model_name="xjh19972/ThermalGen-XL-2",
    msrs_raw_test_dir="datasets_raw/MSRS/test",
    top_cfgs=[1.0, 2.0, 3.0], # Top 3 từ Quick Sweep
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    print("=" * 65)
    print(" BẮT ĐẦU CHẠY 1.2.2: CFG FULL BENCHMARK (MSRS 361 SAMPLES)")
    print(f" Model    : {model_name}")
    print(f" Device   : {device} (RTX 5060 Ti)")
    print(f" Top CFGs : {top_cfgs}")
    print("=" * 65)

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

    print(f"--> Tìm thấy {len(pairs)} cặp ảnh RGB-Thermal (Full test set).")
    dataset_idx = torch.ones(1, dtype=torch.long, device=device) * 10  # 10: MSRS

    full_results = {}

    for cfg in top_cfgs:
        print(f"\n" + "-" * 50)
        print(f" Đang chạy Full Benchmark với CFG = {cfg}...")
        print("-" * 50)

        if cfg > 1.0:
            model.use_cfg = True
            model.model_config["cfg_scale"] = cfg
        else:
            model.use_cfg = False

        psnr_metric = None
        ssim_metric = None
        fid_metric = None
        lpips_metric = None

        for vi_path, ir_path in tqdm(pairs, desc=f"Testing CFG={cfg}"):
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
                fid_metric = calculate_fid(pred, gt_tensor, fid_metric)
                lpips_metric = calculate_lpips(pred, gt_tensor, lpips_metric)

        mean_psnr = psnr_metric.compute().item()
        mean_ssim = ssim_metric.compute().item()
        mean_fid = fid_metric.compute().item()
        mean_lpips = lpips_metric.compute().item()

        full_results[cfg] = {
            "PSNR": mean_psnr,
            "SSIM": mean_ssim,
            "FID": mean_fid,
            "LPIPS": mean_lpips
        }
        print(f"-> Hoàn tất CFG={cfg}: PSNR={mean_psnr:.4f}, SSIM={mean_ssim:.4f}, FID={mean_fid:.4f}, LPIPS={mean_lpips:.4f}")

    print("\n" + "=" * 65)
    print(" BẢNG KẾT QUẢ 1.2.2: CFG FULL BENCHMARK TRÊN TOÀN BỘ MSRS TEST")
    print("=" * 65)
    print(f" {'CFG Scale':<10} | {'PSNR (dB)':<12} | {'SSIM':<10} | {'FID':<10} | {'LPIPS':<10} ")
    print("-" * 65)
    for cfg, m in full_results.items():
        print(f" {cfg:<10} | {m['PSNR']:<12.4f} | {m['SSIM']:<10.4f} | {m['FID']:<10.4f} | {m['LPIPS']:<10.4f} ")
    print("=" * 65)

if __name__ == "__main__":
    run_cfg_full_benchmark()
