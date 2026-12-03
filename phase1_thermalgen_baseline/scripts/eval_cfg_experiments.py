import os
import sys

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

import time
import json
import csv
import argparse
from datetime import datetime
import numpy as np
from PIL import Image
from tqdm import tqdm

import torch
import torchvision.transforms.v2 as v2
from thermalgen_demo import ThermalGenSIT
from dataloaders.STGLDataset import STGLDataset
from utils.metrics import calculate_psnr, calculate_ssim, calculate_fid, calculate_lpips

# Dữ liệu gốc từ Paper ThermalGen Table 5 (FID)
PAPER_TABLE_5_FID = {
    "boson": {
        "No-CFG": 161.22,
        "2.0": 157.57,
        "4.0": 126.50,
        "8.0": 116.46,   # Best
        "16.0": 137.95
    },
    "flir": {
        "No-CFG": 70.09,
        "2.0": 66.54,
        "4.0": 63.43,    # Best
        "8.0": 68.24,
        "16.0": None     # Not reported
    }
}

DEFAULT_SAMPLES = {
    "boson": 500,  # 500 mẫu phân tầng đại diện từ 7,632 patches viễn thám
    "flir": 361,   # 361 mẫu phân tầng từ 1,013 ảnh ADAS (chuẩn hóa tương đương MSRS)
    "msrs": 361    # 361 ảnh toàn bộ tập test MSRS
}

def set_deterministic_seed(seed=42):
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    np.random.seed(seed)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

def get_transforms():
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
    return eval_transform, thermal_gt_transform

def load_msrs_pairs(msrs_raw_test_dir="datasets_raw/MSRS/test"):
    vi_dir = os.path.join(msrs_raw_test_dir, "vi")
    ir_dir = os.path.join(msrs_raw_test_dir, "ir")
    color_files = sorted(os.listdir(vi_dir))
    pairs = []
    for f in color_files:
        ir_file = os.path.join(ir_dir, f)
        vi_file = os.path.join(vi_dir, f)
        if os.path.exists(ir_file):
            pairs.append((vi_file, ir_file, f))
    return pairs

def load_flir_pairs(flir_txt="datasets_raw/FLIR/align/align_validation.txt",
                    flir_img_dir="datasets_raw/FLIR/align/JPEGImages"):
    with open(flir_txt) as f:
        all_flir_keys = [ln.strip() for ln in f if ln.strip()]
    pairs = []
    for key in all_flir_keys:
        rgb_fn = '_'.join(key.split('_')[:2]) + "_RGB.jpg"
        ir_fn = key + ".jpeg"
        rgb_path = os.path.join(flir_img_dir, rgb_fn)
        ir_path = os.path.join(flir_img_dir, ir_fn)
        if os.path.exists(rgb_path) and os.path.exists(ir_path):
            pairs.append((rgb_path, ir_path, key))
    return pairs

def get_stratified_subset(items, k):
    if k is None or k >= len(items):
        return items
    step = len(items) / k
    indices = [int(i * step) for i in range(k)]
    return [items[i] for i in indices]

def run_single_dataset_cfg_evaluation(
    model,
    dataset_name="boson",
    cfg_list=[1.0, 2.0, 4.0, 8.0, 16.0],
    sample_limit=None,
    seed=42,
    output_dir="results_cfg_ablation",
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    os.makedirs(output_dir, exist_ok=True)
    set_deterministic_seed(seed)
    eval_transform, thermal_gt_transform = get_transforms()

    if sample_limit is None:
        sample_limit = DEFAULT_SAMPLES.get(dataset_name.lower(), 361)

    print("\n" + "=" * 80)
    print(f" KHẢO SÁT CFG ABLATION TRÊN TẬP DỮ LIỆU: {dataset_name.upper()}")
    print(f" Số lượng mẫu phân tầng : {sample_limit}")
    print(f" Dải CFG kiểm thử       : {[('No-CFG' if c <= 1.0 else c) for c in cfg_list]}")
    print(f" Thiết bị GPU           : {device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'})")
    print(f" Random Seed Cố định    : {seed}")
    print("=" * 80)

    # 1. Chuẩn bị tập dữ liệu (Lưu trên CPU RAM để tối ưu hóa 8GB VRAM)
    print(f"--> [1/2] Đang nạp và trích xuất cache phân tầng ({sample_limit} mẫu) vào CPU RAM...")
    data_items = []

    if dataset_name.lower() == "msrs":
        dataset_idx_val = 10
        raw_pairs = load_msrs_pairs()
        selected_pairs = get_stratified_subset(raw_pairs, sample_limit)
        for vi_p, ir_p, s_id in selected_pairs:
            rgb_img = Image.open(vi_p).convert("RGB")
            rgb_t = eval_transform(rgb_img).unsqueeze(0).cpu()
            gt_img = Image.open(ir_p).convert("L")
            gt_t = thermal_gt_transform(gt_img).unsqueeze(0).cpu()
            data_items.append((rgb_t, gt_t, s_id))

    elif dataset_name.lower() == "flir":
        dataset_idx_val = 21
        raw_pairs = load_flir_pairs()
        selected_pairs = get_stratified_subset(raw_pairs, sample_limit)
        for rgb_p, ir_p, s_id in selected_pairs:
            rgb_img = Image.open(rgb_p).convert("RGB")
            rgb_t = eval_transform(rgb_img).unsqueeze(0).cpu()
            gt_img = Image.open(ir_p).convert("L")
            gt_t = thermal_gt_transform(gt_img).unsqueeze(0).cpu()
            data_items.append((rgb_t, gt_t, s_id))

    elif dataset_name.lower() in ["boson", "boson-night", "boson_night"]:
        dataset_idx_val = 0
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
        total_len = len(boson_ds.queries_folder_coords)
        indices = list(range(total_len))
        if sample_limit is not None and sample_limit < total_len:
            indices = [int(i * (total_len / sample_limit)) for i in range(sample_limit)]
        
        orig_q = boson_ds.queries_folder_coords
        orig_db = boson_ds.database_folder_coords
        boson_ds.queries_folder_coords = [orig_q[i] for i in indices]
        boson_ds.database_folder_coords = [orig_db[i] for i in indices]

        for idx, (rgb, ir, y) in enumerate(boson_ds):
            rgb_t = rgb.unsqueeze(0).cpu()
            gt_t = (ir.unsqueeze(0).cpu() * 0.5 + 0.5).clamp(0, 1)
            if gt_t.shape[1] > 1:
                gt_t = gt_t[:, :1, :, :]
            data_items.append((rgb_t, gt_t, f"boson_{idx:05d}"))

    else:
        raise ValueError(f"Không hỗ trợ dataset: {dataset_name}. Lựa chọn: msrs, flir, boson.")

    print(f" [✓] Nạp hoàn tất {len(data_items)} mẫu phân tầng cho {dataset_name.upper()}.")

    target_idx_tensor = torch.ones(1, dtype=torch.long, device=device) * dataset_idx_val
    summary_results = []
    per_image_results = {}

    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv_summary_path = os.path.join(output_dir, f"summary_{dataset_name}_{timestamp_str}.csv")
    json_full_path = os.path.join(output_dir, f"full_{dataset_name}_{timestamp_str}.json")

    # 2. Vòng lặp các mức CFG
    print(f"\n--> [2/2] Bắt đầu suy luận qua các thang đo CFG...")
    for cfg in cfg_list:
        cfg_label = "No-CFG" if cfg <= 1.0 else f"{cfg:.1f}"
        print(f"\n" + "-" * 60)
        print(f" ĐANG CHẠY: {dataset_name.upper()} | CFG = {cfg_label} (guidance scale = {cfg})")
        print("-" * 60)

        if cfg > 1.0:
            model.use_cfg = True
            model.model_config["cfg_scale"] = float(cfg)
        else:
            model.use_cfg = False
            model.model_config["cfg_scale"] = 1.0

        psnr_metric = None
        ssim_metric = None
        fid_metric = None
        lpips_metric = None

        per_image_results[cfg_label] = []
        t0 = time.time()

        for sample_idx, (rgb_cpu, gt_cpu, s_id) in enumerate(tqdm(data_items, desc=f"{dataset_name} | {cfg_label}")):
            torch.manual_seed(seed + sample_idx)
            if torch.cuda.is_available():
                torch.cuda.manual_seed(seed + sample_idx)

            rgb_gpu = rgb_cpu.to(device)
            gt_gpu = gt_cpu.to(device)

            with torch.no_grad():
                pred = model(rgb_gpu, target_idx_tensor)
                pred = pred * 0.5 + 0.5
                pred = torch.clamp(pred, 0, 1)
                if pred.shape[1] > 1:
                    pred = pred[:, :1, :, :]

                psnr_metric = calculate_psnr(pred, gt_gpu, psnr_metric)
                ssim_metric = calculate_ssim(pred, gt_gpu, ssim_metric)
                fid_metric = calculate_fid(pred, gt_gpu, fid_metric)
                lpips_metric = calculate_lpips(pred, gt_gpu, lpips_metric)

                # Thu thập per-image metrics
                img_psnr = calculate_psnr(pred, gt_gpu, None).compute().item()
                img_ssim = calculate_ssim(pred, gt_gpu, None).compute().item()
                img_lpips = calculate_lpips(pred, gt_gpu, None).compute().item()
                per_image_results[cfg_label].append({
                    "sample_id": s_id,
                    "psnr": img_psnr,
                    "ssim": img_ssim,
                    "lpips": img_lpips
                })

        elapsed = time.time() - t0
        time_per_img = elapsed / len(data_items)

        mean_psnr = psnr_metric.compute().item()
        mean_ssim = ssim_metric.compute().item()
        try:
            mean_fid = fid_metric.compute().item()
        except Exception:
            mean_fid = float('nan')
        mean_lpips = lpips_metric.compute().item()

        psnr_vals = [x["psnr"] for x in per_image_results[cfg_label]]
        ssim_vals = [x["ssim"] for x in per_image_results[cfg_label]]
        lpips_vals = [x["lpips"] for x in per_image_results[cfg_label]]

        # So sánh với Table 5 nếu có
        paper_fid_val = PAPER_TABLE_5_FID.get(dataset_name.lower(), {}).get(cfg_label, None)
        diff_fid = (mean_fid - paper_fid_val) if paper_fid_val is not None else None
        rel_diff_fid = (diff_fid / paper_fid_val * 100.0) if diff_fid is not None else None

        res_row = {
            "dataset": dataset_name,
            "cfg_label": cfg_label,
            "cfg_scale": float(cfg),
            "samples": len(data_items),
            "seed": seed,
            "mean_fid": mean_fid,
            "paper_fid": paper_fid_val,
            "diff_fid": diff_fid,
            "rel_diff_fid_pct": rel_diff_fid,
            "mean_psnr": mean_psnr,
            "std_psnr": float(np.std(psnr_vals)),
            "median_psnr": float(np.median(psnr_vals)),
            "mean_ssim": mean_ssim,
            "std_ssim": float(np.std(ssim_vals)),
            "median_ssim": float(np.median(ssim_vals)),
            "mean_lpips": mean_lpips,
            "std_lpips": float(np.std(lpips_vals)),
            "median_lpips": float(np.median(lpips_vals)),
            "time_per_img": time_per_img
        }
        summary_results.append(res_row)

        paper_str = f"Paper: {paper_fid_val:.2f}" if paper_fid_val else "Paper: N/A"
        print(f" [✓] {cfg_label:<8} | FID: {mean_fid:.4f} ({paper_str}) | PSNR: {mean_psnr:.4f} dB | SSIM: {mean_ssim:.4f} | LPIPS: {mean_lpips:.4f} | T/img: {time_per_img:.2f}s")
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    # 3. Ghi file CSV và JSON
    fieldnames = list(summary_results[0].keys())
    with open(csv_summary_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in summary_results:
            writer.writerow(row)

    with open(json_full_path, mode="w", encoding="utf-8") as f:
        json.dump({
            "protocol": {
                "dataset": dataset_name,
                "cfg_list": cfg_list,
                "samples": len(data_items),
                "seed": seed,
                "timestamp": timestamp_str
            },
            "summary": summary_results,
            "per_image": per_image_results
        }, f, indent=2)

    print(f"\n[✓] Đã lưu tóm tắt: {csv_summary_path}")
    print(f"[✓] Đã lưu chi tiết: {json_full_path}\n")

    return summary_results

def print_paper_reproduction_table(all_results):
    print("\n" + "=" * 92)
    print(" BẢNG 1: PAPER TABLE 5 vs OUR FID REPRODUCTION")
    print("=" * 92)
    print(f"{'Dataset':<13} | {'CFG':<8} | {'Paper FID':<10} | {'Ours FID':<10} | {'Diff (Δ)':<10} | {'Rel Diff (%)':<12} | {'Ghi chú'}")
    print("-" * 92)
    for r in all_results:
        dname = r["dataset"].capitalize()
        cfg = r["cfg_label"]
        p_fid = f"{r['paper_fid']:.2f}" if r['paper_fid'] is not None else "N/A"
        o_fid = f"{r['mean_fid']:.2f}"
        diff = f"{r['diff_fid']:+.2f}" if r['diff_fid'] is not None else "N/A"
        reldiff = f"{r['rel_diff_fid_pct']:+.1f}%" if r['rel_diff_fid_pct'] is not None else "N/A"
        
        note = ""
        if dname.lower() == "boson" and cfg == "8.0":
            note = "Paper Best"
        elif dname.lower() == "flir" and cfg == "4.0":
            note = "Paper Best"

        print(f"{dname:<13} | {cfg:<8} | {p_fid:<10} | {o_fid:<10} | {diff:<10} | {reldiff:<12} | {note}")
    print("=" * 92 + "\n")

def main():
    parser = argparse.ArgumentParser(description="ThermalGen CFG Ablation Evaluation Framework")
    parser.add_argument("--model", type=str, default="xjh19972/ThermalGen-L-2", help="Mô hình HuggingFace checkpoint")
    parser.add_argument("--dataset", type=str, default="reproduction", 
                        choices=["reproduction", "boson", "flir", "msrs", "all"], 
                        help="Dataset khảo sát (chọn 'reproduction' để chạy cả Boson 500 mẫu và FLIR 361 mẫu)")
    parser.add_argument("--cfgs", type=str, default="1.0,2.0,4.0,8.0,16.0", help="Danh sách CFG scales")
    parser.add_argument("--samples", type=int, default=None, help="Số lượng mẫu đại diện (Mặc định: Boson=500, FLIR=361, MSRS=361)")
    parser.add_argument("--seed", type=int, default=42, help="Hạt giống ngẫu nhiên")
    parser.add_argument("--output_dir", type=str, default="results_cfg_ablation", help="Thư mục lưu kết quả")

    args = parser.parse_args()
    parsed_cfgs = [float(x.strip()) for x in args.cfgs.split(",") if x.strip()]
    device = "cuda" if torch.cuda.is_available() else "cpu"

    print("=" * 80)
    print(" HỆ THỐNG ĐÁNH GIÁ THỰC NGHIỆM CFG ABLATION (THERMALGEN)")
    print(f" Model Target : {args.model}")
    print(f" Hardware     : {device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'})")
    print("=" * 80)

    # Nạp mô hình một lần duy nhất vào VRAM
    print(f"--> Đang nạp mô hình {args.model}...")
    model = ThermalGenSIT.from_pretrained(args.model).to(device)
    model.eval()

    all_summary = []

    if args.dataset in ["reproduction", "all"]:
        # Chạy chuẩn theo yêu cầu: 500 mẫu Boson-night và 361 mẫu FLIR
        boson_samples = args.samples if args.samples is not None else DEFAULT_SAMPLES["boson"]
        flir_samples = args.samples if args.samples is not None else DEFAULT_SAMPLES["flir"]

        print(f"\n>>> [BƯỚC 1/2] CHẠY BOSON-NIGHT VỚI {boson_samples} MẪU ĐẠI DIỆN <<<")
        res_boson = run_single_dataset_cfg_evaluation(
            model=model,
            dataset_name="boson",
            cfg_list=parsed_cfgs,
            sample_limit=boson_samples,
            seed=args.seed,
            output_dir=args.output_dir,
            device=device
        )
        all_summary.extend(res_boson)

        print(f"\n>>> [BƯỚC 2/2] CHẠY FLIR ADAS VỚI {flir_samples} MẪU ĐẠI DIỆN <<<")
        res_flir = run_single_dataset_cfg_evaluation(
            model=model,
            dataset_name="flir",
            cfg_list=parsed_cfgs,
            sample_limit=flir_samples,
            seed=args.seed,
            output_dir=args.output_dir,
            device=device
        )
        all_summary.extend(res_flir)

        # Xuất Bảng 1 tổng hợp đối chiếu với Paper Table 5
        print_paper_reproduction_table(all_summary)

    else:
        # Chạy đơn lẻ dataset được chọn
        dataset_samples = args.samples if args.samples is not None else DEFAULT_SAMPLES.get(args.dataset, 361)
        res = run_single_dataset_cfg_evaluation(
            model=model,
            dataset_name=args.dataset,
            cfg_list=parsed_cfgs,
            sample_limit=dataset_samples,
            seed=args.seed,
            output_dir=args.output_dir,
            device=device
        )
        all_summary.extend(res)
        if args.dataset in ["boson", "flir"]:
            print_paper_reproduction_table(all_summary)

if __name__ == "__main__":
    main()
