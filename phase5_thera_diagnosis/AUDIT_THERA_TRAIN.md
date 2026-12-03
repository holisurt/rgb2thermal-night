# AUDIT — code train của TherA (P1 bước 1)

Ngày 2026-10-28 · repo `W:\RGB2Thermal\P4\TherA`, commit `48b73942d2ac09c777da17aa6104961dc6395fde` (2026-06-16) · venv `TherA\.venv`.
Nhãn: **[M]** = đã kiểm tra trực tiếp (đọc code đang chạy / mở weights / chạy thử). **[H]** = suy luận, chưa kiểm chứng.

## 0. Kết luận ngắn
- **Không thể LoRA-finetune model TherA đã phát hành bằng code có sẵn.** Trong repo không có script nào train đúng kiến trúc mà `infer_custom.py` dùng (UNet 8 kênh của LaVi-Bridge + TextAdapter + đặc trưng LLaVA cache). Script train duy nhất cho phần diffusion (`train_vlm_guided_ip2p.py`) là một biến thể **khác** (kiểu MGIE). [M]
- Cần viết **trainer tối thiểu** (diffusers + peft, khoảng 250 dòng), import thẳng các hàm load model của `infer_custom.py` để kiến trúc khớp 100%. Mô tả ở mục 5. Thư viện đã có đủ (diffusers 0.42.0, peft 0.21.2; `unet.add_adapter(LoraConfig)` đã chạy thử OK). Chỉ thiếu `bitsandbytes`, cần cho 8-bit AdamW (tùy chọn).

## 1. Code train có trong repo
| File | Huấn luyện cái gì | Có dùng được cho model phát hành không |
|---|---|---|
| `llava/train/train_vlm_guided_ip2p.py` (1700 dòng) + `train_vlm_ip2p_256.py` (chỉ ép 256 px) | Kiểu MGIE: LLaVA có thêm token IMG (train embed + lm_head) → EditMapper (MLP/Transformer, 16 hoặc 77 token) → UNet InstructPix2Pix **có CLIP text 77 token** + attention processor "decoupled dual-branch" (LoRA + gate γ_text, γ_vlm). Loss = λ_ce·CE + λ_diff·MSE(ε). Cần `deepspeed`, `wandb`, IP2P pretrained, LLaVA base. | **Không.** Checkpoint sinh ra có cấu trúc khác: không có key `llava_adapter`, cross-attention nhận CLIP text + IP token chứ không phải token của TextAdapter. [M] |
| `llava/train/train.py`, `train_rgbt.py`, `train_mem*.py`, `llava_trainer.py` | Train VLM (LLaVA) | Không liên quan UNet. Có lẽ đây là code tạo `TherA_VLM` (LoRA r=128, α=256, 816 bước, batch 16; xem `TherA_VLM\trainer_state.json`). [H] |
| `llava/data/frozen_vlm_ip2p_cached_dataset.py` | Dataset: RGB/TIR + **cache LLaVA per-image** `[L,4096]`, padding và mask, 256 px (Resize + CenterCrop), không flip (để giữ cache khớp với ảnh), bỏ FLIR. | **Định dạng input khớp** với model phát hành (vlm_hidden 4096-d → adapter). Nhưng **trainer dùng dataset này không có trong repo** (không file nào import `create_cached_dataloaders`). [M] |
| `llava/data/frozen_vlm_ip2p_dataset.py`, `vlm_guided_ip2p_dataset.py` | Dataset cho chế độ on-the-fly / MGIE | Không dùng tới. |
| `llava/model/cfg_utils.py` | Hàm CFG dropout (text 5% / vlm 5% / all 5%) và CFG 3 nhánh | Viết cho biến thể có CLIP text. Chỉ dùng làm **tham khảo** cho xác suất dropout. [M] |

README (TODO) ghi rõ: *"Upload cache extraction code"* chưa có. Code trích xuất palette/cache cũng **không** được phát hành. [M]

## 2. Model phát hành thật ra là gì (từ `infer_custom.py` và `weights\`)
- **UNet**: SD-1.x `UNet2DConditionModel` (cross_attention_dim 768, `merged_models\unet`, gốc LaVi-Bridge llama2_unet), chuyển sang **8 kênh input** bằng `convert_unet_to_8ch`. [M]
  - `model.pt['unet']` có 686 tensor fp32, **859.5 M tham số**, không có key LoRA nào, nghĩa là **full fine-tune**. [M]
  - So với `merged_models`: conv_in ch0–3 lệch 6%, attn2.to_k lệch 29%, mid resnet lệch 33%, còn ch4–7 có norm 2.47 (lúc khởi tạo chỉ ~1e-5). UNet đã được train nặng. [M]
  - `global_step 44436`, `epoch 80`. [M]
- **Adapter** (LaVi-Bridge `TextAdapter` 4096→2432→768, có LayerNorm và FF-GEGLU, dropout 0.1 trong FF): `model.pt['llava_adapter']` **giống từng giá trị** với `merged_models\adapter` (rel diff 0.0000 ở cả 12 tensor), scale = 1.0. Kết luận: **adapter bị frozen khi train**. [M]
- **EMA**: có `weights\unet_ema.pt` (lệch 2.5–4.9% so với `model.pt['unet']`), nhưng **inference dùng bản không EMA**. [M]
- **`weights\scheduler.pt`** là state của LR scheduler kiểu LambdaLR: 2 param group, base_lr 1e-4, `_step_count` 177745, last_lr 2.87e-5. [M] Có hai điểm chưa rõ:
  - Tỷ lệ 177745 / 44436 ≈ 4 gợi ý scheduler được step mỗi micro-batch (grad-accum 4), hoặc chạy 4 GPU. [H]
  - Hai param group có lẽ là UNet có và không có weight decay. [H]
- **VAE**: SD VAE, scaling_factor 0.18215. Scheduler config là PNDM file (beta 0.00085–0.012 scaled_linear, 1000 bước), **không có `prediction_type`**, nên diffusers mặc định **epsilon**. Inference dùng DDIM từ config này. [M]

## 3. Objective (những gì suy ra được)
| Thành phần | Giá trị | Nhãn |
|---|---|---|
| Kiểu | InstructPix2Pix-style latent diffusion: input UNet = `cat([z_t(TIR), z(RGB)])`, 8 kênh | [M] (conv_in 320×8×3×3, `translate_image`) |
| Loss | MSE(ε̂, ε), ε-prediction, DDPM 1000 bước scaled_linear | [M] cho scheduler config và trainer MGIE. Với model phát hành là [H] (khớp mọi bằng chứng) |
| Latent | `vae.encode(x).latent_dist.{mode() ở inference / sample() ở trainer MGIE} × 0.18215`; ảnh chuẩn hóa [-1,1]; TIR đọc dạng **RGB 3 kênh** (`convert('RGB')`) | [M] |
| Độ phân giải train | 256 (Resize ngắn → CenterCrop 256) | [M] trong code dataset, [H] cho model phát hành. Inference chạy ở 480 gốc |
| Conditioning | Đặc trưng LLaVA `[L,4096]` → TextAdapter (frozen) → token `[L,768]` → cross-attention | [M] |
| Null / dropout | Ở inference: "no text" = **zeros của token SAU adapter** (`zeros_like(llava_tokens)`), "no image" = **zeros của RGB latent**. Vì vậy lúc train phải drop đúng sang các giá trị này. | [M] cho dạng null |
| Xác suất dropout | Không có trong code của model phát hành. Repo (cfg_utils) dùng 5% / 5% / 5%, IP2P gốc cũng 5% / 5% / 5% | [H] |
| CFG (inference) | `ε = ε_full + 3.5·(ε_full − ε_noText) + 1.5·(ε_full − ε_noImg)`, clamp ±5, DDIM 100, eta 0. Đây **không** phải công thức IP2P chuẩn (vốn đi từ ε_uncond) | [M] |
| Augment | Không flip (vì cache per-image phải khớp ảnh) | [M] trong code dataset |

## 4. Cách nạp đặc trưng VLM
- **Palette / reference cache** (cách ta đang dùng): một tensor dùng chung cho mọi ảnh.
  - `weights\palettes\{NIGHT,SUNNY}.pt` có shape **(596, 4096)**; `{CLOUDY,RAINY}.pt` có shape **(595, 4096)**. Kiểu fp16, **2-D** (không phải 1×596×4096); `load_llava_cache` tự thêm chiều batch.
  - std khoảng 1.50–1.57, absmax 81.69 ở cả 4 file (giống nhau, có lẽ là cùng một outlier dimension của LLaMA). NIGHT khác SUNNY ở cả 596/596 token, tức là khác ngay từ token đầu. [M]
  - Repo gọi thư mục là `reference_caches\`, nhưng HF lưu trong `palettes\` (đã sửa từ CP1). [M]
- **Cache per-image** (`--cache-dir`): mỗi ảnh một file `.pt` cùng stem. [M]
- **On-the-fly**: `FrozenLLaVAExtractor.extract_hidden_states`, lấy `outputs.hidden_states[-1]` (lớp cuối, trước lm_head), shape (B, L, 4096). [M]
  - Prompt mặc định: *"How would this RGB scene appear in long-wave thermal infrared spectrum"*.
  - L = 596 ≈ 576 token ảnh CLIP-336 + khoảng 20 token prompt. [H]
  - Cần LLaVA-1.5-7B-hf base cộng LoRA `TherA_VLM`.
  - Mặc định `load_4bit=False`, nhưng hàm có tham số `load_4bit`. [M]

## 5. Trainer tối thiểu cần viết (cho P2 2b và P3 LoRA)
1. **Load model** bằng chính `infer_custom.load_models(args)` (import, không sửa file gốc, truyền `argparse.Namespace`). Nhờ vậy UNet 8 kênh, adapter, VAE và scheduler giống hệt inference.
2. **Freeze** VAE, adapter và UNet.
   - **P3 (LoRA):** `unet.add_adapter(LoraConfig(r=16, lora_alpha=16, target_modules=["to_q","to_k","to_v","to_out.0"], init_lora_weights="gaussian"))`. Đã thử trên UNet nhỏ: OK. LoRA gắn vào cả attn1 (self) và attn2 (cross), vì cùng tên module.
   - **P2 2b (palette học):** không dùng LoRA. `c = load(NIGHT.pt).float().requires_grad_()`, gradient đi qua adapter frozen rồi vào cross-attention.
3. **Data** (`P5\C1\train_night`): ảnh 480 → random crop 256 (cùng vị trí cho RGB và TIR) + flip ngang.
   - Flip được phép vì palette là global, không có cache per-image phải giữ khớp.
   - TIR chuyển sang 3 kênh (L lặp lại), đưa về [-1,1].
4. **Một bước train:**
   - `z_rgb = vae.encode(rgb).latent_dist.mode()*0.18215` (giống inference); `z_tir = vae.encode(tir).latent_dist.sample()*0.18215`.
   - `t ~ U{0..999}`, `z_t = DDPMScheduler(config SD).add_noise(z_tir, ε, t)`.
   - `tok = adapter(c)`. CFG dropout (đề xuất 5% / 5% / 5%, [H]): tok → 0, z_rgb → 0, hoặc cả hai.
   - `ε̂ = unet(cat[z_t, z_rgb], t, tok)`, loss = MSE(ε̂, ε) (+ λ‖c − c₀‖² cho 2b).
   - fp16 autocast, `unet.enable_gradient_checkpointing()`, batch 1, grad-accum 4.
   - AdamW: torch (`fused`) vì thiếu bitsandbytes cho 8-bit.
5. **Tăng tốc (tùy chọn, [H]):** encode trước latent 480 → 60×60 cho cả tập (VAE không cần nằm trên GPU khi train), rồi crop 32×32 trong không gian latent, bội số 8 px.
   - Nhanh hơn và tiết kiệm VRAM.
   - Đổi lại, crop latent không hoàn toàn bằng encode của crop (hiệu ứng biên của VAE). Cần so sánh trong smoke trước khi dùng.
6. **Lưu:**
   - LoRA: `get_peft_model_state_dict(unet)` mỗi 500 bước, kèm optimizer và step để resume.
   - 2b: `c` lưu dạng fp16 (596, 4096), đúng định dạng của NIGHT.pt, nên dùng thẳng được với `--reference-cache`.
7. **Inference với LoRA:** wrapper `load_models` → `unet.add_adapter` + `set_peft_model_state_dict` → vòng lặp giống `main()` của infer_custom (gọi `translate_image`).
8. **VRAM ước tính** [H, chưa đo]:
   - UNet fp32 frozen 3.44 GB. Có thể cast base sang fp16 (1.72 GB) và giữ LoRA ở fp32.
   - Activation ở 256 px (latent 32×32) với checkpointing: < 1.5 GB.
   - Tổng dự kiến khoảng 3.5–5 GB, dưới 6.5 GB. **Phải đo trong smoke của P3/P2.**

## 6. Dependency
- **Đã có** (TherA venv) [M]: torch 2.11.0+cu128, diffusers 0.42.0, transformers 5.20.2, peft 0.21.2, accelerate 1.15.0, safetensors 0.8.0.
- **Thiếu** [M]: `bitsandbytes` (8-bit AdamW cho P3, và nạp 4-bit LLaVA cho P2 2c), `deepspeed`, `wandb`, `xformers`. Trainer tối thiểu không cần 3 gói sau.
- **Thiếu weights** [M]: **LLaVA-1.5-7B-hf base**. Không có trong `weights\` cũng như HF cache, mà P2 2c cần nó (khoảng 14 GB fp16). `TherA_VLM` (LoRA) thì đã có.
- **Rủi ro cho 2c** [H]: code LLaVA trong repo viết cho transformers 4.3x/4.4x, còn venv đang là 5.20.2. Có thể lỗi import hoặc API khi nạp LLaVA on-the-fly.
- **Dữ liệu train gốc**: R2T2 (code lọc nhắc tới VIVID, VTMOT, NSAVP, IR500k, M3FD; FLIR bị loại trong cached dataset). **Chưa biết R2T2 có MSRS hay không.** Chưa kiểm tra dataset card. [H]
