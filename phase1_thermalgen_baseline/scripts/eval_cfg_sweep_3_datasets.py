import os
import torch
import numpy as np
from PIL import Image
from tqdm import tqdm
import torchvision.transforms.v2 as v2
from thermalgen_demo import ThermalGenSIT
from dataloaders.STGLDataset import STGLDataset
from utils.metrics import calculate_psnr, calculate_ssim

def run_cfg_sweep_3_datasets(
    model_name="xjh19972/ThermalGen-L-2",
    k_samples=30, # 30 mẫu phân tầng chuẩn hóa cho mỗi dataset
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    print("=" * 80)
    print(" BẮT ĐẦU CHẠY 1.2A: CFG QUICK SWEEP ĐA TẬP DỮ LIỆU (MSRS, BOSON-NIGHT, FLIR)")
    print(f" Model       : {model_name} (Paper Standard Backbone - Table 4 & 5)")
    print(f" Device      : {device} (RTX 5060 Ti)")
    print(f" Protocol    : Stratified Uniform Sampling ({k_samples} samples/dataset)")
    print("=" * 80)

    # Dải CFG kết hợp mốc Paper (-, 2, 4, 8, 16) và mốc mở rộng (3, 6, 7.5, 10)
    cfg_values = [1.0, 2.0, 3.0, 4.0, 6.0, 7.5, 8.0, 10.0, 16.0]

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

    # 2. Lấy mẫu phân tầng MSRS (dataset_idx = 10)
    print("\n--> [1/3] Chuẩn bị cache phân tầng cho MSRS...")
    msrs_vi_dir = "datasets_raw/MSRS/test/vi"
    msrs_ir_dir = "datasets_raw/MSRS/test/ir"
    all_msrs_files = sorted(os.listdir(msrs_vi_dir))
    step_msrs = len(all_msrs_files) / k_samples
    stratified_indices_msrs = [int(i * step_msrs) for i in range(k_samples)]

    msrs_cache = []
    for idx in stratified_indices_msrs:
        f = all_msrs_files[idx]
        rgb_img = Image.open(os.path.join(msrs_vi_dir, f)).convert("RGB")
        rgb_tensor = eval_transform(rgb_img).unsqueeze(0).to(device)
        gt_img = Image.open(os.path.join(msrs_ir_dir, f)).convert("L")
        gt_tensor = thermal_gt_transform(gt_img).unsqueeze(0).to(device)
        msrs_cache.append((rgb_tensor, gt_tensor))

    # 3. Lấy mẫu phân tầng Boson-night (dataset_idx = 0)
    print("--> [2/3] Chuẩn bị cache phân tầng cho Boson-night (STGL)...")
    boson_ds = STGLDataset(
        datasets_folder="./datasets_preprocess/STGL",
        split="test",
        image_size=256,
        transform=eval_transform,
        database_name="satellite_0",
        queries_name="thermalmappingBosonNight_0",
        dataset_index=0,
        shuffle=False
    )
    n_total_boson = len(boson_ds.queries_folder_coords)
    step_boson = n_total_boson / k_samples
    stratified_indices_boson = [int(i * step_boson) for i in range(k_samples)]

    boson_cache = []
    orig_coords_q = boson_ds.queries_folder_coords
    orig_coords_db = boson_ds.database_folder_coords
    boson_ds.queries_folder_coords = [orig_coords_q[i] for i in stratified_indices_boson]
    boson_ds.database_folder_coords = [orig_coords_db[i] for i in stratified_indices_boson]

    for rgb, ir, y in boson_ds:
        rgb_tensor = rgb.unsqueeze(0).to(device)
        gt_tensor = (ir.unsqueeze(0).to(device) * 0.5 + 0.5).clamp(0, 1)
        if gt_tensor.shape[1] > 1:
            gt_tensor = gt_tensor[:, :1, :, :]
        boson_cache.append((rgb_tensor, gt_tensor))

    # 4. Lấy mẫu phân tầng FLIR (dataset_idx = 21)
    print("--> [3/3] Chuẩn bị cache phân tầng cho FLIR ADAS...")
    flir_txt = "datasets_raw/FLIR/align/align_validation.txt"
    flir_img_dir = "datasets_raw/FLIR/align/JPEGImages"
    with open(flir_txt) as f:
        all_flir_keys = [ln.strip() for ln in f if ln.strip()]

    step_flir = len(all_flir_keys) / k_samples
    stratified_indices_flir = [int(i * step_flir) for i in range(k_samples)]

    flir_cache = []
    for idx in stratified_indices_flir:
        key = all_flir_keys[idx]
        rgb_fn = '_'.join(key.split('_')[:2]) + "_RGB.jpg"
        ir_fn = key + ".jpeg"
        rgb_path = os.path.join(flir_img_dir, rgb_fn)
        ir_path = os.path.join(flir_img_dir, ir_fn)

        rgb_img = Image.open(rgb_path).convert("RGB")
        rgb_tensor = eval_transform(rgb_img).unsqueeze(0).to(device)
        gt_img = Image.open(ir_path).convert("L")
        gt_tensor = thermal_gt_transform(gt_img).unsqueeze(0).to(device)
        flir_cache.append((rgb_tensor, gt_tensor))

    print(f"\n[✓] Khởi tạo thành công cả 3 tập dữ liệu (mỗi tập {k_samples} cặp ảnh phân tầng).")

    # 5. Thực thi Sweep lần lượt
    datasets_to_sweep = {
        "MSRS": (msrs_cache, 10),
        "Boson-night": (boson_cache, 0),
        "FLIR": (flir_cache, 21)
    }

    results = {d: {} for d in datasets_to_sweep}

    for dname, (data_list, didx) in datasets_to_sweep.items():
        print(f"\n" + "=" * 55)
        print(f" ĐANG CHẠY SWEEP: {dname.upper()} (dataset_idx = {didx})")
        print("=" * 55)

        target_idx_tensor = torch.ones(1, dtype=torch.long, device=device) * didx

        for cfg in cfg_values:
            if cfg > 1.0:
                model.use_cfg = True
                model.model_config["cfg_scale"] = cfg
            else:
                model.use_cfg = False

            psnr_metric = None
            ssim_metric = None

            for rgb_t, gt_t in tqdm(data_list, desc=f"{dname:<11} | CFG={cfg:<4}"):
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

    # 6. Xuất BẢNG A TỔNG HỢP TOÀN DIỆN
    print("\n" + "=" * 90)
    print(" BẢNG A: SO SÁNH CFG QUICK SWEEP ĐA TẬP DỮ LIỆU (MSRS vs BOSON-NIGHT vs FLIR)")
    print(" Model: ThermalGen-L/2 | Protocol: Stratified Uniform Sampling (K=30)")
    print("=" * 90)
    print(f" {'CFG Scale':<10} | {'MSRS PSNR':<10} {'SSIM':<8} | {'Boson PSNR':<10} {'SSIM':<8} | {'FLIR PSNR':<10} {'SSIM':<8}")
    print("-" * 90)
    for cfg in cfg_values:
        cfg_str = "No-CFG" if cfg == 1.0 else f"{cfg:.1f}"
        m_msrs = results["MSRS"][cfg]
        m_boson = results["Boson-night"][cfg]
        m_flir = results["FLIR"][cfg]
        print(f" {cfg_str:<10} | {m_msrs['PSNR']:<10.4f} {m_msrs['SSIM']:<8.4f} | {m_boson['PSNR']:<10.4f} {m_boson['SSIM']:<8.4f} | {m_flir['PSNR']:<10.4f} {m_flir['SSIM']:<8.4f}")
    print("=" * 90)

if __name__ == "__main__":
    run_cfg_sweep_3_datasets()
