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
import numpy as np
import torch
from eval_cfg_experiments import (
    ThermalGenSIT,
    run_single_dataset_cfg_evaluation,
    set_deterministic_seed
)

# Dữ liệu Seed 42 đã hoàn thành trong các bước trước
SEED_42_BASELINE = {
    ("boson", "xjh19972/ThermalGen-L-2", 2.0): {
        "seed": 42,
        "fid": 202.9313,
        "psnr": 7.4439,
        "ssim": 0.1630,
        "lpips": 0.6699
    },
    ("flir", "xjh19972/ThermalGen-L-2", 4.0): {
        "seed": 42,
        "fid": 91.8980,
        "psnr": 16.7188,
        "ssim": 0.4990,
        "lpips": 0.3404
    },
    ("msrs", "xjh19972/ThermalGen-L-2", 2.0): {
        "seed": 42,
        "fid": 51.3575,
        "psnr": 24.1067,
        "ssim": 0.7557,
        "lpips": 0.2115
    },
    ("msrs", "xjh19972/ThermalGen-XL-2", 2.0): {
        "seed": 42,
        "fid": 49.9744,
        "psnr": 24.1725,
        "ssim": 0.7604,
        "lpips": 0.2082
    }
}

TASKS = [
    {
        "dataset": "msrs",
        "model": "xjh19972/ThermalGen-L-2",
        "model_label": "L/2",
        "cfg": 2.0,
        "samples": 361
    },
    {
        "dataset": "msrs",
        "model": "xjh19972/ThermalGen-XL-2",
        "model_label": "XL/2",
        "cfg": 2.0,
        "samples": 361
    },
    {
        "dataset": "flir",
        "model": "xjh19972/ThermalGen-L-2",
        "model_label": "L/2",
        "cfg": 4.0,
        "samples": 361
    },
    {
        "dataset": "boson",
        "model": "xjh19972/ThermalGen-L-2",
        "model_label": "L/2",
        "cfg": 2.0,
        "samples": 500
    }
]

def run_multiseed_validation(
    seeds=[123, 456],
    output_dir="results_cfg_ablation",
    device="cuda" if torch.cuda.is_available() else "cpu"
):
    os.makedirs(output_dir, exist_ok=True)
    json_path = os.path.join(output_dir, "multiseed_validation_final.json")
    csv_path = os.path.join(output_dir, "multiseed_validation_final.csv")

    print("=" * 95)
    print(" BẮT ĐẦU BƯỚC 7: MULTI-SEED VALIDATION (KIỂM ĐỊNH ĐA HẠT GIỐNG ĐÓNG GÓI PHASE 1.2)")
    print(f" Thiết bị GPU     : {device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'})")
    print(f" Hạt giống bổ sung: {seeds} (kết hợp cùng Seed 42 đã hoàn thành)")
    print("=" * 95)

    # Khởi tạo bảng kết quả lưu trữ
    all_task_results = {}
    if os.path.exists(json_path):
        try:
            with open(json_path, "r", encoding="utf-8") as f:
                all_task_results = json.load(f)
            print(f"--> Đã tìm thấy file lưu trữ trước đó ({len(all_task_results)} cấu hình). Tự động kích hoạt chế độ Resume!")
        except Exception:
            all_task_results = {}

    current_loaded_model_name = None
    model = None

    for task in TASKS:
        dname = task["dataset"]
        mname = task["model"]
        mlabel = task["model_label"]
        cfg_val = task["cfg"]
        n_samples = task["samples"]

        task_id = f"{dname}_{mlabel}_cfg{cfg_val}"
        if task_id in all_task_results and len(all_task_results[task_id].get("seeds", [])) >= 3:
            print(f"\n--> [BỎ QUA - ĐÃ HOÀN TẤT] Cấu hình {task_id} đã có đủ {len(all_task_results[task_id]['seeds'])} seeds. Bỏ qua để tiết kiệm GPU!")
            continue

        task_key = (dname, mname, cfg_val)
        print(f"\n" + "#" * 80)
        print(f" KHẢO SÁT CẤU HÌNH: {dname.upper()} | Model: {mlabel} | Best CFG = {cfg_val}")
        print(f" Số mẫu: {n_samples} | Seed 42 đã có: FID={SEED_42_BASELINE[task_key]['fid']:.2f}, PSNR={SEED_42_BASELINE[task_key]['psnr']:.2f} dB")
        print("#" * 80)

        # Nạp mô hình nếu thay đổi checkpoint
        if current_loaded_model_name != mname:
            if model is not None:
                del model
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()
            print(f"--> Đang nạp mô hình: {mname}...")
            model = ThermalGenSIT.from_pretrained(mname).to(device)
            model.eval()
            current_loaded_model_name = mname

        # Thu thập kết quả theo từng seed
        seed_records = [SEED_42_BASELINE[task_key]]

        for s in seeds:
            print(f"\n--> Đang chạy seed {s} cho {dname.upper()} ({mlabel}, CFG={cfg_val})...")
            res_list = run_single_dataset_cfg_evaluation(
                model=model,
                dataset_name=dname,
                cfg_list=[cfg_val],
                sample_limit=n_samples,
                seed=s,
                output_dir=output_dir,
                device=device
            )
            row = res_list[0]
            seed_records.append({
                "seed": s,
                "fid": row["mean_fid"],
                "psnr": row["mean_psnr"],
                "ssim": row["mean_ssim"],
                "lpips": row["mean_lpips"]
            })
            print(f"  [✓] Hoàn thành Seed {s}: FID={row['mean_fid']:.4f} | PSNR={row['mean_psnr']:.4f} | SSIM={row['mean_ssim']:.4f} | LPIPS={row['mean_lpips']:.4f}")

        # Thống kê Mean ± Std
        fids = [r["fid"] for r in seed_records]
        psnrs = [r["psnr"] for r in seed_records]
        ssims = [r["ssim"] for r in seed_records]
        lpips_vals = [r["lpips"] for r in seed_records]

        summary_entry = {
            "dataset": dname,
            "model": mlabel,
            "cfg": cfg_val,
            "samples": n_samples,
            "seeds": [r["seed"] for r in seed_records],
            "fid_per_seed": fids,
            "mean_fid": float(np.mean(fids)),
            "std_fid": float(np.std(fids, ddof=1)),
            "psnr_per_seed": psnrs,
            "mean_psnr": float(np.mean(psnrs)),
            "std_psnr": float(np.std(psnrs, ddof=1)),
            "ssim_per_seed": ssims,
            "mean_ssim": float(np.mean(ssims)),
            "std_ssim": float(np.std(ssims, ddof=1)),
            "lpips_per_seed": lpips_vals,
            "mean_lpips": float(np.mean(lpips_vals)),
            "std_lpips": float(np.std(lpips_vals, ddof=1)),
        }
        all_task_results[f"{dname}_{mlabel}_cfg{cfg_val}"] = summary_entry

        # Lưu checkpoint JSON liên tục
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(all_task_results, f, indent=2)

    # In và lưu BẢNG 8 hoàn chỉnh
    print("\n" + "=" * 105)
    print(" BẢNG 8: KIỂM ĐỊNH ĐA HẠT GIỐNG (MULTI-SEED VALIDATION: MEAN ± STD QUA 3 SEEDS)")
    print("=" * 105)
    print(f"{'Dataset':<13} | {'Model':<6} | {'CFG':<5} | {'Seed 42':<9} | {'Seed 123':<9} | {'Seed 456':<9} | {'Mean ± Std FID':<18} | {'Mean ± Std PSNR'}")
    print("-" * 105)

    csv_rows = []
    for k, v in all_task_results.items():
        d_name = v["dataset"].capitalize()
        if d_name.lower() == "boson":
            d_name = "Boson-night"
        elif d_name.lower() == "flir":
            d_name = "FLIR"
        elif d_name.lower() == "msrs":
            d_name = "MSRS"

        m_name = v["model"]
        cfg_str = f"{v['cfg']:.1f}"
        s42 = f"{v['fid_per_seed'][0]:.2f}"
        s123 = f"{v['fid_per_seed'][1]:.2f}"
        s456 = f"{v['fid_per_seed'][2]:.2f}"
        fid_res = f"{v['mean_fid']:.2f} ± {v['std_fid']:.2f}"
        psnr_res = f"{v['mean_psnr']:.2f} ± {v['std_psnr']:.2f} dB"

        print(f"{d_name:<13} | {m_name:<6} | {cfg_str:<5} | {s42:<9} | {s123:<9} | {s456:<9} | {fid_res:<18} | {psnr_res}")
        csv_rows.append({
            "dataset": d_name,
            "model": m_name,
            "cfg": cfg_str,
            "seed_42_fid": v["fid_per_seed"][0],
            "seed_123_fid": v["fid_per_seed"][1],
            "seed_456_fid": v["fid_per_seed"][2],
            "mean_fid": v["mean_fid"],
            "std_fid": v["std_fid"],
            "mean_psnr": v["mean_psnr"],
            "std_psnr": v["std_psnr"],
            "mean_ssim": v["mean_ssim"],
            "std_ssim": v["std_ssim"],
            "mean_lpips": v["mean_lpips"],
            "std_lpips": v["std_lpips"]
        })
    print("=" * 105 + "\n")

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(csv_rows[0].keys()))
        writer.writeheader()
        for r in csv_rows:
            writer.writerow(r)

    print(f"[✓] Đã xuất bảng tổng kết Multi-Seed CSV: {csv_path}")
    print(f"[✓] Đã xuất báo cáo chi tiết Multi-Seed JSON: {json_path}")
    return all_task_results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Multi-Seed Validation for Phase 1.2")
    parser.add_argument("--seeds", type=str, default="123,456", help="Danh sách seeds bổ sung")
    parser.add_argument("--output_dir", type=str, default="results_cfg_ablation")
    args = parser.parse_args()

    parsed_seeds = [int(s.strip()) for s in args.seeds.split(",") if s.strip()]
    run_multiseed_validation(seeds=parsed_seeds, output_dir=args.output_dir)
