import os
import torch
import numpy as np
from PIL import Image
from tqdm import tqdm
import torchvision.transforms.v2 as v2
from thermalgen_demo import ThermalGenSIT
from dataloaders.STGLDataset import STGLDataset
from utils.metrics import calculate_psnr, calculate_ssim

def run_cfg_sweep_msrs_boson(
    model_name="xjh19972/ThermalGen-L-2",
    k_samples=30, # Lấy mẫu phân tầng 30 ảnh
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    print("=" * 70)
    print(" BẮT ĐẦU CHẠY CFG QUICK SWEEP ĐA TẬP DỮ LIỆU: MSRS & BOSON-NIGHT")
    print(f" Model       : {model_name} (Paper Standard Backbone)")
    print(f" Device      : {device} (RTX 5060 Ti)")
    print(f" Sample size : {k_samples} ảnh / dataset (Stratified Uniform Sampling)")
    print("=" * 70)

    cfg_values = [1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 16.0]

    # 1. Nạp mô hình L/2
    print("\n--> Đang nạp mô hình...")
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

    # 2. Chuẩn bị 30 ảnh phân tầng của MSRS
    print("--> Đang lấy mẫu phân tầng MSRS...")
    msrs_vi_dir = "datasets_raw/MSRS/test/vi"
    msrs_ir_dir = "datasets_raw/MSRS/test/ir"
    all_msrs_files = sorted(os.listdir(msrs_vi_dir))
    n_total_msrs = len(all_msrs_files)
    step_msrs = n_total_msrs / k_samples
    stratified_indices_msrs = [int(i * step_msrs) for i in range(k_samples)]

    msrs_cache = []
    for idx in stratified_indices_msrs:
        f = all_msrs_files[idx]
        rgb_img = Image.open(os.path.join(msrs_vi_dir, f)).convert("RGB")
        rgb_tensor = eval_transform(rgb_img).unsqueeze(0).to(device)
        gt_img = Image.open(os.path.join(msrs_ir_dir, f)).convert("L")
        gt_tensor = thermal_gt_transform(gt_img).unsqueeze(0).to(device)
        msrs_cache.append((rgb_tensor, gt_tensor))

    # 3. Chuẩn bị 30 ảnh phân tầng của Boson-night (STGL)
    print("--> Đang khởi tạo STGL Boson-night dataset...")
    boson_ds = STGLDataset(
        datasets_folder="./datasets_preprocess/STGL",
        split="test",
        image_size=256,
        transform=eval_transform,
        database_name="satellite_0",
        queries_name="thermalmappingBosonNight_0",
        dataset_index=0, # dataset_index = 0 cho Boson-night
        shuffle=False
    )
    n_total_boson = len(boson_ds.queries_folder_coords)
    step_boson = n_total_boson / k_samples
    stratified_indices_boson = [int(i * step_boson) for i in range(k_samples)]

    print(f"--> Đang trích xuất {k_samples} mẫu phân tầng từ {n_total_boson} tọa độ Boson-night...")
    boson_cache = []
    # Reset coords để chỉ trích xuất đúng 30 mẫu phân tầng
    orig_coords_q = boson_ds.queries_folder_coords
    orig_coords_db = boson_ds.database_folder_coords
    boson_ds.queries_folder_coords = [orig_coords_q[i] for i in stratified_indices_boson]
    boson_ds.database_folder_coords = [orig_coords_db[i] for i in stratified_indices_boson]

    for rgb, ir, y in boson_ds:
        rgb_tensor = rgb.unsqueeze(0).to(device)
        # STGL dataset cho IR dạng [-1, 1], đưa về [0, 1] 1 kênh
        gt_tensor = (ir.unsqueeze(0).to(device) * 0.5 + 0.5).clamp(0, 1)
        if gt_tensor.shape[1] > 1:
            gt_tensor = gt_tensor[:, :1, :, :]
        boson_cache.append((rgb_tensor, gt_tensor))

    print(f"[✓] Đã nạp xong cache: {len(msrs_cache)} ảnh MSRS và {len(boson_cache)} ảnh Boson-night.")

    # 4. Thực thi Sweep
    datasets_to_sweep = {
        "MSRS": (msrs_cache, 10),
        "Boson-night": (boson_cache, 0)
    }

    results = {d: {} for d in datasets_to_sweep}

    for dname, (data_list, didx) in datasets_to_sweep.items():
        print(f"\n" + "=" * 50)
        print(f" QUÉT CFG TRÊN TẬP DỮ LIỆU: {dname.upper()} (dataset_idx = {didx})")
        print("=" * 50)

        target_idx_tensor = torch.ones(1, dtype=torch.long, device=device) * didx

        for cfg in cfg_values:
            if cfg > 1.0:
                model.use_cfg = True
                model.model_config["cfg_scale"] = cfg
            else:
                model.use_cfg = False

            psnr_metric = None
            ssim_metric = None

            for rgb_t, gt_t in tqdm(data_list, desc=f"{dname} | CFG={cfg:<4}"):
                with torch.no_grad():
                    pred = model(rgb_t, target_idx_tensor)
                    pred = pred * 0.5 + 0.5
                    pred = torch.clamp(pred, 0, 1)
                    if pred.shape[1] > 1:
                        pred = pred[:, :1, :, :]

                    psnr_metric = calculate_psnr(pred, gt_t, psnr_metric)
                    ssim_metric = calculate_ssim(pred, gt_t, ssim_metric)

            results[dname][cfg] = {
                "PSNR": psnr_metric.compute().item(),
                "SSIM": ssim_metric.compute().item()
            }

    # In Bảng A tổng hợp
    print("\n" + "=" * 75)
    print(" BẢNG A: SO SÁNH CFG QUICK SWEEP GIỮA MSRS VÀ BOSON-NIGHT (MODEL L/2)")
    print("=" * 75)
    print(f" {'CFG Scale':<10} | {'MSRS PSNR':<12} | {'MSRS SSIM':<10} | {'Boson PSNR':<12} | {'Boson SSIM':<10}")
    print("-" * 75)
    for cfg in cfg_values:
        cfg_str = "No-CFG" if cfg == 1.0 else f"{cfg:.1f}"
        m_msrs = results["MSRS"][cfg]
        m_boson = results["Boson-night"][cfg]
        print(f" {cfg_str:<10} | {m_msrs['PSNR']:<12.4f} | {m_msrs['SSIM']:<10.4f} | {m_boson['PSNR']:<12.4f} | {m_boson['SSIM']:<10.4f}")
    print("=" * 75)

if __name__ == "__main__":
    run_cfg_sweep_msrs_boson()
