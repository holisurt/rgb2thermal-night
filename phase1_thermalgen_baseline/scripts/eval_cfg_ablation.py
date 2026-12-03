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
