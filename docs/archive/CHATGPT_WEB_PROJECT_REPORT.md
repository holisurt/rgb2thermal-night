# CHATGPT_WEB_PROJECT_REPORT.md

> **Mục đích:** File bàn giao context từ ChatGPT Web sang Codex để tiếp tục trực tiếp trong workspace `W:\RGB2Thermal`.
>
> **Nguồn tổng hợp:** `RGB2THERMAL_CONTEXT_EXPORT.md` (snapshot 2026-09-17), các file roadmap/report/result/code/config được nhúng trong export, cùng context dự án đang được giữ trong cuộc hội thoại ChatGPT Web.
>
> **Nguyên tắc:** Không coi suy luận là fact. Mọi nhận định không được chứng minh trực tiếp bởi code/result hiện có đều được gắn nhãn **`Suy luận`**.

---

# 0. Executive Summary

Dự án hiện tập trung vào nghiên cứu **RGB-to-Thermal Image Translation**, với baseline chính đang được triển khai là **ThermalGen**. Scope hiện tại đã được thu hẹp so với roadmap dài hạn: ưu tiên hoàn thiện benchmark/ablation/generalization/efficiency của ThermalGen, sau đó mới triển khai **TherA** để so sánh trực tiếp. Các hướng downstream UAV, teacher–student, knowledge distillation, detector deployment và FPGA **chưa phải scope triển khai hiện tại**.

Workspace nguồn:

```text
W:\RGB2Thermal
```

Snapshot export ngày `2026-09-17T22:04:16+07:00` ghi nhận:

```text
66,059 files
2,878 directories
8.54 GiB
232 text files embedded verbatim
```

Trạng thái nghiên cứu hiện tại:

```text
Phase 1.1 — Model Scaling Ablation           DONE
Phase 1.2 — CFG Scale Ablation               DONE
Phase 1.2 — Multi-seed Validation            DONE
Phase 1.3 — Sampling-Step Ablation           BLOCKED: solver/NFE semantics audit first
ThermalGen efficiency profiling              NOT COMPLETE
ThermalGen generalization                    NOT COMPLETE
TherA benchmark                              NOT STARTED / NOT COMPLETE
Downstream perception                        DEFERRED
Teacher–student / UAV / FPGA                 DEFERRED
```

Kết quả nổi bật nhất hiện tại:

```text
ThermalGen-XL/2
Dataset: MSRS
CFG: 2.0
Seed-42 FID: 49.9743537902832
Multi-seed FID: 49.93 ± 0.10
Multi-seed PSNR: 24.19 ± 0.01 dB
Seeds: 42, 123, 456
```

Đây là cấu hình tốt nhất hiện có trong protocol MSRS của project về FID.

**Suy luận:** Không nên gọi đây là “kỷ lục literature-wide”. Cách diễn đạt an toàn hơn cho báo cáo là:

> “Best FID achieved under our current MSRS evaluation protocol”  
> hoặc  
> “First Sub-50 FID observed in our current experimental protocol.”

---


## 0.1. CRITICAL AUDIT CORRECTIONS — đọc trước mọi kế hoạch Phase 1.3

Phần này được bổ sung sau khi đối chiếu sâu hơn với code nguyên văn trong `RGB2THERMAL_CONTEXT_EXPORT.md`. Nếu có mâu thuẫn với các đoạn Phase 1.3 phía dưới, **phần 0.1 này được ưu tiên**.

### A. `num_steps=50` hiện tại KHÔNG đồng nghĩa với 50 integration steps

Trong:

```text
ThermalGen/models/generative_models/sit_networks/transport.py
ThermalGen/models/generative_models/sit_networks/integrators.py
```

`Sampler.sample_ode()` có default:

```python
sampling_method="dopri5"
num_steps=50
atol=1e-6
rtol=1e-3
```

Code/documentation đi kèm ghi rõ:

```text
fixed solver:
    num_steps = actual integration steps

adaptive Dopri5:
    num_steps = number of output datapoints saved/interpolated
```

Trong cả:

```text
ThermalGen/thermalgen.py
ThermalGen/thermalgen_demo.py
```

inference hiện gọi:

```python
sample_fn = self.sampler.sample_ode()
```

không truyền override, nên mặc định đang là:

```text
Dopri5 adaptive
num_steps = 50 output time points
atol = 1e-6
rtol = 1e-3
```

**Hệ quả bắt buộc:** Không được triển khai ngay ablation `20/30/50/75/100` rồi gọi đó là “20–100 denoising/integration steps” hoặc kỳ vọng latency scale tuyến tính. Với Dopri5 adaptive, số lần model thực sự được gọi được quyết định bởi adaptive solver/tolerances; `num_steps` chủ yếu thay đổi lưới output/interpolation.

### B. Phase 1.3 phải có Stage 0 trước mọi GPU sweep

Codex phải xác định và log:

```text
solver name
adaptive vs fixed
requested num_steps/output points
actual NFE / model-forward count
atol
rtol
CFG on/off
batch expansion under CFG
wall-clock model-only inference latency
```

Hai hướng hợp lệ sau khi audit:

```text
Option A — Reproduce-author behavior:
giữ Dopri5, nhưng đổi tên thí nghiệm cho đúng bản chất
(output-grid / solver-output-points ablation) và đo actual NFE.

Option B — Compute-budget ablation:
chọn fixed-step solver được implementation hỗ trợ,
sweep actual integration steps và đo NFE.
```

Nếu Option B đổi solver so với baseline hiện tại, phải báo cáo đây là **protocol mới**, không được coi là cùng protocol với kết quả 50-step/Dopri5 cũ.

### C. `No-CFG` đã biết chính xác — không phải unconditional generation

Trong code:

```python
self.use_cfg = self.model_config['cfg_scale'] > 1.0
```

Khi CFG bật:

```text
RGB latent được duplicate
dataset label được ghép với y_null = 1000
forward_with_cfg được gọi
```

Khi CFG tắt:

```text
không dùng y_null
y = dataset_idx
forward thường được gọi
```

Vì vậy:

> `No-CFG` = **standard conditional RGB→thermal inference without classifier-free guidance**.

Nó **không phải unconditional thermal generation**.

Trong `thermalgen.py` còn có nhánh `force_un`, đây là khái niệm khác và không được trộn với `No-CFG`.

### D. RNG pairing giữa các CFG đã tốt hơn mô tả cũ

`eval_cfg_experiments.py` reset:

```python
torch.manual_seed(seed + sample_idx)
torch.cuda.manual_seed(seed + sample_idx)
```

trước inference của **mỗi sample, ở mỗi CFG**.

Do đó cùng `seed` + cùng `sample_idx` được ghép cặp giữa các CFG, giúp so sánh CFG ít bị nhiễu do initial randomness hơn.

`set_deterministic_seed()` cũng đặt:

```text
torch.manual_seed
torch.cuda.manual_seed_all
numpy seed
cudnn.deterministic = True
cudnn.benchmark = False
```

Caveat: hàm này không seed Python `random`, nhưng current deterministic sample selection không dùng random sampling.

### E. “Stratified subset” hiện thực chất là uniform-index subsampling

Hàm:

```python
step = len(items) / k
indices = [int(i * step) for i in range(k)]
```

không stratify theo semantic class/condition.

Do đó cách gọi khoa học chính xác hơn là:

```text
uniform index subsampling
deterministic evenly spaced subset
```

Cụ thể:

```text
MSRS:
sorted filenames; 361 = full test set

FLIR:
align_validation.txt → valid pairs → uniformly spaced 361 / 1,013

Boson-night:
STGLDataset(split="test", shuffle=False)
→ uniformly spaced indices over query coordinates
→ 500 / 7,632
```

Nếu giữ từ “stratified”, phải định nghĩa rõ strata; implementation hiện chưa cho thấy semantic stratification.

### F. Boson raw result hiện mất provenance của original selected coordinate

Sau khi subset Boson, output ID được ghi:

```text
boson_00000
boson_00001
...
```

đây là local enumeration sau subset, không phải original coordinate/index.

Phase tiếp theo nên lưu:

```text
original STGL index
query coordinate
database coordinate
source map / flight if recoverable
```

để root-cause analysis và reproduction thực sự traceable.

### G. `time_per_img` Phase 1.2 KHÔNG phải inference latency

Timer bắt đầu trước toàn loop và dừng sau khi mỗi sample đã:

```text
model inference
PSNR update
SSIM update
FID update
LPIPS update
per-image PSNR recomputation
per-image SSIM recomputation
per-image LPIPS recomputation
```

Do đó `time_per_img` hiện tại là gần với **evaluation throughput per image**, không phải model-only latency.

Không dùng các giá trị này cho quality–latency Pareto publication.

### H. Multi-seed hiện đo model stochasticity, không đo subset uncertainty

Seeds `42/123/456` dùng lại cùng deterministic dataset subset.

Do đó std hiện tại phản ánh chủ yếu:

```text
generation / latent randomness
```

không phản ánh:

```text
uncertainty do lựa chọn 361/500 samples
```

Đặc biệt với FLIR/Boson, nếu muốn nói về uncertainty của dataset estimate, cần thêm resampling/bootstrap/subset sensitivity protocol riêng.

### I. Seed 42 trong multi-seed summary được kế thừa từ hard-coded baseline

`eval_cfg_multiseed.py` dùng `SEED_42_BASELINE` rồi chỉ chạy thêm seed `123,456`.

Các seed-42 metric trong dictionary được lưu ở precision khoảng 4 decimals, còn seed 123/456 lấy full precision từ run mới.

Ảnh hưởng số học rất nhỏ, nhưng provenance phải ghi đúng:

```text
seed 42 = inherited baseline
seed 123/456 = rerun by multiseed script
```

Nếu cần publication-grade raw statistics tuyệt đối nhất quán, có thể rebuild summary từ original full-precision seed-42 CSV/JSON thay vì hard-coded rounded values.

### J. “Phase 1.2 complete” cần hiểu đúng phạm vi

**Experimental execution/data collection:** hoàn tất.

Nhưng visualization plan còn định nghĩa:

```text
CFG curves
cross-capacity response
FID–PSNR Pareto
FID–LPIPS Pareto
```

Trong context export chưa có bằng chứng chắc chắn rằng toàn bộ plot này đã được tạo.

**Suy luận:** Có thể coi Phase 1.2 closed về chạy experiment, nhưng visualization/report-polish vẫn có thể là TODO nếu các hình này chưa tồn tại trong workspace thực tế.

---


## 0.2. Workspace snapshot / authority

Snapshot export source:

```text
RGB2THERMAL_CONTEXT_EXPORT.md
snapshot: 2026-09-17T22:04:16+07:00
workspace: W:\RGB2Thermal
66,059 files
2,878 directories
8.54 GiB
232 text files embedded verbatim
```

Important root-level documents:

```text
W:\RGB2Thermal\LO_TRINH_NGHIEN_CUU_CHI_TIET.md
W:\RGB2Thermal\LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md
W:\RGB2Thermal\MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md
W:\RGB2Thermal\RGB2THERMAL_CONTEXT_EXPORT.md
W:\RGB2Thermal\CHATGPT_WEB_PROJECT_REPORT.md
```

Source-of-truth priority used by this handoff:

```text
1. Raw JSON/CSV experiment outputs
2. Current code/config
3. MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md
4. New roadmap
5. Older roadmap/discussion text
6. Chat interpretation
```

Whenever older roadmap wording conflicts with actual code/results, preserve the raw/code behavior and mark any interpretation as `Suy luận`.

---

# 1. Mục tiêu nghiên cứu và trạng thái hiện tại

## 1.1. Mục tiêu nghiên cứu

Mục tiêu ngắn hạn của project là đánh giá có hệ thống chất lượng và hành vi của các mô hình RGB-to-Thermal, trước hết với ThermalGen, thông qua:

1. reproduction baseline;
2. model scaling;
3. CFG scale ablation;
4. sampling-step ablation;
5. multi-seed stability;
6. generalization;
7. efficiency;
8. so sánh ThermalGen với TherA.

Các metric chính đang dùng:

```text
PSNR  ↑
SSIM  ↑
FID   ↓
LPIPS ↓
```

Resolution hiện dùng trong protocol ThermalGen:

```text
256 × 256
```

Sampling steps baseline hiện tại:

```text
50 steps
```

## 1.2. Baseline chính: ThermalGen

Các model variant đã được quan tâm/chạy:

```text
ThermalGen-B/2
ThermalGen-L/2
ThermalGen-XL/2
```

Model Hugging Face được dùng trong script CFG, tùy experiment:

```text
xjh19972/ThermalGen-L-2
xjh19972/ThermalGen-XL-2
```

Các dataset chính hiện có kết quả CFG:

```text
MSRS
FLIR
Boson-night
```

## 1.3. Scope hiện tại

Context ChatGPT Web đã chốt rằng **không tự động mở rộng project sang UAV / FPGA / teacher–student / KD / detector deployment ở thời điểm này**.

Thứ tự ưu tiên hiện tại:

```text
ThermalGen Phase 1.3 Sampling Steps
→ efficiency/reproducibility cleanup
→ generalization
→ TherA benchmark
→ comparative study
```

Các hướng sau để dành cho phase sau hoặc chỉ triển khai khi người dùng/GVHD quyết định:

```text
downstream detector
RGB-T fusion
teacher–student
knowledge distillation
UAV deployment
INT8 / QAT
FPGA / KV260 / K26
```

---

# 2. Quyết định, định hướng và giả định từ ChatGPT Web mà workspace có thể chưa thể hiện rõ

## 2.1. Phase 1.2 đã chính thức hoàn tất

Checkpoint cũ từng chỉ hoàn tất `2/4` multi-seed tasks, nhưng snapshot mới nhất cho thấy cả 4 task đã hoàn tất 100%:

```text
MSRS L/2 CFG2
MSRS XL/2 CFG2
FLIR L/2 CFG4
Boson-night L/2 CFG2
```

Seeds:

```text
42
123
456
```

File tổng hợp:

```text
ThermalGen/results_cfg_ablation/multiseed_validation_final.csv
ThermalGen/results_cfg_ablation/multiseed_validation_final.json
```

## 2.2. Criterion chọn CFG chính là FID

Roadmap Phase 1.2 đã hiệu chỉnh rõ:

- ThermalGen paper Table 5 dùng **FID** cho CFG study;
- vì vậy “optimal CFG” trong Phase 1.2 nên được xác định chính theo **FID ↓**;
- PSNR/SSIM/LPIPS dùng để phân tích trade-off, không thay thế criterion chính.

Selected CFG hiện tại:

```text
MSRS L/2     → CFG 2.0
MSRS XL/2    → CFG 2.0
FLIR L/2     → CFG 4.0
Boson-night  → CFG 2.0
```

## 2.3. Cách diễn giải CFG

**Suy luận:** Với implementation hiện tại, tăng CFG nên được diễn giải chủ yếu như tăng cường ảnh hưởng của learned dataset/style condition so với unconditional-style branch, không nên mô tả đơn giản là “tăng CFG thì ảnh tốt hơn”.

Dữ liệu Phase 1.2 cho thấy:

- guidance vừa phải có thể cải thiện FID/LPIPS;
- guidance quá cao gây degradation;
- optimum phụ thuộc dataset/protocol;
- MSRS và Boson-night có optimum FID tại CFG `2.0`;
- FLIR có optimum FID tại CFG `4.0`.

## 2.4. Boson-night mismatch với paper phải được giữ như một vấn đề mở

Project hiện thu được:

```text
Boson-night ours best FID → CFG 2.0
Paper best                → CFG 8.0
```

Không được kết luận “paper sai”.

Các khả năng cần kiểm tra:

```text
subset composition
preprocessing
normalization
sensor/style distribution
STGL/Boson crop protocol
finite-sample FID
dataset sampling
```

**Suy luận:** Chưa có bằng chứng đủ mạnh để quy mismatch này cho một nguyên nhân duy nhất.

## 2.5. Multi-seed cần diễn đạt thận trọng

Hiện multi-seed chỉ chạy trên **selected candidate configuration**.

Do đó kết luận mạnh nhất được support là:

> selected configurations have low stochastic variance across seeds 42/123/456.

Không nên viết quá mạnh:

> multi-seed statistically proves the CFG optimum itself is stable

vì chưa multi-seed toàn bộ các CFG cạnh tranh như:

```text
MSRS: No-CFG / 2 / 3
FLIR: 2 / 4 / 8
Boson: 2 / 4
```

**Suy luận:** Nếu reviewer yêu cầu chứng minh “argmin CFG statistically stable”, cần multi-seed thêm ít nhất các neighboring CFG.

---

# 3. Đánh giá code, pipeline dữ liệu, cấu hình, protocol và kết quả

## 3.1. Cấu trúc workspace quan trọng

Các file/report cấp root:

```text
W:\RGB2Thermal\LO_TRINH_NGHIEN_CUU_CHI_TIET.md
W:\RGB2Thermal\LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md
W:\RGB2Thermal\MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md
W:\RGB2Thermal\RGB2Thermal_Ket_Qua_Nghien_Cuu_Phase1_2.zip
W:\RGB2Thermal\RGB2THERMAL_CONTEXT_EXPORT.md
```

ThermalGen:

```text
W:\RGB2Thermal\ThermalGen\
```

Các script experiment chính:

```text
ThermalGen/eval_benchmark_msrs.py
ThermalGen/eval_cfg_ablation.py
ThermalGen/eval_cfg_experiments.py
ThermalGen/eval_cfg_full_benchmark.py
ThermalGen/eval_cfg_multiseed.py
ThermalGen/eval_cfg_quick_sweep.py
ThermalGen/eval_cfg_sweep_3_datasets.py
ThermalGen/eval_cfg_sweep_multi.py
ThermalGen/eval_visual_comparison.py
```

Core inference/model:

```text
ThermalGen/thermalgen.py
ThermalGen/thermalgen_demo.py
ThermalGen/models/generative_models/sit_networks/
```

Metric implementation:

```text
ThermalGen/utils/metrics.py
```

Results:

```text
ThermalGen/results_cfg_ablation/
```

## 3.2. Dataset inventory

### MSRS

Raw:

```text
ThermalGen/datasets_raw/MSRS/
```

Có:

```text
train/vi
train/ir
test/vi
test/ir
detection/vi
detection/ir
```

MSRS test protocol dùng:

```text
361 images
```

### FLIR

Raw:

```text
ThermalGen/datasets_raw/FLIR/
```

Các folder đáng chú ý:

```text
align/AnnotatedImages/
align/Annotations/
align/JPEGImages/
```

CFG benchmark hiện tại dùng:

```text
361 aligned pairs
```

### Boson-night / STGL

Preprocessed data/maps:

```text
ThermalGen/datasets_preprocess/STGL/
ThermalGen/datasets_preprocess/STGL/maps/Boson/
```

Có ít nhất:

```text
boson_region1_flight1_night_test.png
boson_region1_flight3_night_test.png
boson_region1_flight5_night_test.png
```

Current Phase 1.2 evaluation:

```text
500 stratified patches
```

## 3.3. Dataset config files

Quan trọng:

```text
ThermalGen/configs/datasets/MSRS.yml
ThermalGen/configs/datasets/FLIR.yml
ThermalGen/configs/datasets/Boson_night.yml
```

## 3.4. Metric implementation

`ThermalGen/utils/metrics.py` dùng TorchMetrics:

```python
PeakSignalNoiseRatio(data_range=1.0)
StructuralSimilarityIndexMeasure(data_range=1.0)
FrechetInceptionDistance(normalize=True)
LearnedPerceptualImagePatchSimilarity(net_type="alex", normalize=True)
```

Với thermal 1-channel:

```python
pred.repeat(1, 3, 1, 1)
target.repeat(1, 3, 1, 1)
```

được dùng cho FID/LPIPS.

### PSNR aggregation caveat

Trong evaluation scripts:

```python
psnr_metric.update(...)
mean_psnr = psnr_metric.compute().item()
```

Trong raw JSON lại đồng thời lưu per-image PSNR.

**Suy luận / cảnh báo:** `mean_psnr` không nên mặc định được mô tả là arithmetic mean của `per_image.psnr`. TorchMetrics `PeakSignalNoiseRatio` có aggregation behavior riêng; trong kiểm tra trước đây, giá trị CSV khớp với PSNR tính từ aggregate MSE hơn là simple average của per-image PSNR.

Action bắt buộc trước khi viết final paper:

```text
xác nhận chính xác reduction semantics của TorchMetrics version đang dùng
document rõ metric aggregation
nếu cần, đổi tên field để tránh hiểu lầm
```

Không đổi số liệu lịch sử nếu chưa có quyết định methodology; chỉ document rõ.

## 3.5. Timing

`eval_cfg_experiments.py` hiện đo:

```python
t0 = time.time()
...
elapsed = time.time() - t0
time_per_img = elapsed / len(data_items)
```

Ví dụ seed 42:

### MSRS L/2

```text
No-CFG → 2.2603 s/img
CFG2   → 2.8159 s/img
CFG3   → 2.8911 s/img
CFG4   → 3.1098 s/img
```

### MSRS XL/2

```text
No-CFG → 2.1990 s/img
CFG2   → 3.7692 s/img
CFG3   → 3.7212 s/img
CFG4   → 4.1504 s/img
```

### FLIR L/2

```text
No-CFG → 2.1959 s/img
CFG2   → 2.9787 s/img
CFG4   → 3.2578 s/img
CFG8   → 3.6793 s/img
CFG16  → 4.8929 s/img
```

### Boson-night L/2

```text
No-CFG → 2.2321 s/img
CFG2   → 3.3175 s/img
CFG4   → 4.1672 s/img
CFG8   → 5.5970 s/img
CFG16  → 7.8989 s/img
```

**Suy luận / cảnh báo:** Không sử dụng trực tiếp các giá trị trên như một benchmark latency chuẩn để so sánh architecture cho publication nếu chưa:

```text
warm-up
torch.cuda.synchronize()
same precision
same batch size
same hardware
exclude data loading if desired
repeat measurements
report mean/std
measure peak VRAM
```

Phase 1.3 nên thiết kế timing sạch hơn.

---

# 4. Kết quả thực nghiệm hiện có

## 4.1. Phase 1.1 — Model Scaling Ablation

Full MSRS test:

| Model | Params | PSNR ↑ | SSIM ↑ | FID ↓ | LPIPS ↓ |
|---|---:|---:|---:|---:|---:|
| ThermalGen-B/2 | 179.93M | 23.8354 | 0.7386 | 60.5781 | 0.2313 |
| ThermalGen-L/2 | 634.17M | 24.2179 | 0.7558 | 52.6494 | 0.2128 |
| ThermalGen-XL/2 | 935.17M | 24.2375 | 0.7602 | 51.5242 | 0.2082 |

**Suy luận:** B/2 → L/2 có gain rõ hơn L/2 → XL/2; cần efficiency profiling để đánh giá trade-off capacity.

## 4.2. Phase 1.2 — CFG Ablation: MSRS L/2

Seed `42`, samples `361`:

| CFG | FID ↓ | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---:|---:|---:|---:|---:|
| No-CFG | 51.8304 | 24.1954 | 0.7566 | 0.2121 |
| **2.0** | **51.3575** | 24.1067 | 0.7557 | **0.2115** |
| 3.0 | 52.6799 | 23.8264 | 0.7485 | 0.2198 |
| 4.0 | 55.5190 | 23.5266 | 0.7398 | 0.2307 |

Best by FID: `CFG = 2.0`.

## 4.3. Phase 1.2 — CFG Ablation: MSRS XL/2

Seed `42`, samples `361`:

| CFG | FID ↓ | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---:|---:|---:|---:|---:|
| No-CFG | 50.6615 | **24.2926** | **0.7613** | 0.2082 |
| **2.0** | **49.9744** | 24.1725 | 0.7604 | **0.2082** |
| 3.0 | 52.4579 | 23.8658 | 0.7533 | 0.2171 |
| 4.0 | 56.4018 | 23.5393 | 0.7445 | 0.2290 |

Best by FID:

```text
CFG = 2.0
FID = 49.9743537902832
```

So với L/2 ở CFG2:

```text
L/2 FID   = 51.3575
XL/2 FID  = 49.9744
ΔFID      = -1.3831
```

## 4.4. Phase 1.2 — CFG Ablation: FLIR L/2

Seed `42`, samples `361`:

| CFG | FID ↓ | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---:|---:|---:|---:|---:|
| No-CFG | 100.5701 | **16.9973** | **0.5137** | 0.3482 |
| 2.0 | 95.6058 | 16.9780 | 0.5101 | 0.3405 |
| **4.0** | **91.8980** | 16.7188 | 0.4990 | **0.3404** |
| 8.0 | 102.4263 | 16.2706 | 0.4750 | 0.3582 |
| 16.0 | 120.4196 | 15.8476 | 0.4430 | 0.3924 |

Best by FID: `CFG = 4.0`.

Paper optimum: `CFG = 4.0`.

Important distinction:

```text
argmin/trend reproduced
absolute FID not reproduced
```

Paper FID at CFG4: `63.43`.  
Ours: `91.89797973632812`.

**Suy luận / cảnh báo:** Không được khẳng định chênh lệch absolute FID là “do sample size” nếu chưa chạy controlled resampling.

## 4.5. Phase 1.2 — CFG Ablation: Boson-night L/2

Seed `42`, samples `500`:

| CFG | FID ↓ | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---:|---:|---:|---:|---:|
| No-CFG | 244.6363 | 7.3844 | **0.1791** | 0.6931 |
| **2.0** | **202.9313** | **7.4439** | 0.1630 | 0.6699 |
| 4.0 | 230.4116 | 7.3782 | 0.1221 | **0.6653** |
| 8.0 | 249.7566 | 6.8687 | 0.0819 | 0.6944 |
| 16.0 | 263.4099 | 6.2065 | 0.0678 | 0.7119 |

Paper optimum:

```text
CFG = 8.0
FID = 116.46
```

Ours best:

```text
CFG = 2.0
FID = 202.9313
```

=> Boson-night reproduction mismatch vẫn là open issue.

## 4.6. Pixel Fidelity vs Perceptual / Distributional Quality

MSRS và FLIR cho thấy tăng guidance đến FID optimum có thể giảm PSNR/SSIM nhưng cải thiện FID/LPIPS. Boson-night phức tạp hơn: CFG2 tốt nhất về FID và PSNR, No-CFG tốt nhất SSIM, CFG4 tốt nhất LPIPS.

Không nên viết:

```text
“No-CFG luôn cho PSNR/SSIM cao nhất.”
```

## 4.7. Multi-seed Validation

| Dataset | Model | CFG | Seed 42 FID | Seed 123 FID | Seed 456 FID | Mean ± Std FID | Mean ± Std PSNR |
|---|---|---:|---:|---:|---:|---:|---:|
| MSRS | L/2 | 2.0 | 51.36 | 51.13 | 51.50 | **51.33 ± 0.19** | **24.12 ± 0.02 dB** |
| MSRS | XL/2 | 2.0 | 49.97 | 50.00 | 49.82 | **49.93 ± 0.10** | **24.19 ± 0.01 dB** |
| FLIR | L/2 | 4.0 | 91.90 | 91.79 | 91.69 | **91.79 ± 0.10** | **16.74 ± 0.04 dB** |
| Boson-night | L/2 | 2.0 | 202.93 | 203.87 | 201.62 | **202.81 ± 1.13** | **7.46 ± 0.02 dB** |

Interpretation được phép:

```text
selected candidate configs show low stochastic variance
```

---

# 5. Việc đã hoàn thành / đang làm / chưa làm

## P0 — Hoàn thành

```text
[DONE] Model Scaling B/2 vs L/2 vs XL/2
[DONE] CFG Ablation MSRS
[DONE] CFG Ablation FLIR
[DONE] CFG Ablation Boson-night
[DONE] L/2 vs XL/2 CFG comparison on MSRS
[DONE] Multi-seed selected candidates
[DONE] Raw Phase 1.2 results packaged
```

Archive:

```text
RGB2Thermal_Ket_Qua_Nghien_Cuu_Phase1_2.zip
```

## P0 — Tiếp theo ngay

```text
[BLOCKER] Phase 1.3 solver/NFE audit
[THEN] Phase 1.3 Sampling-Step Ablation
```

Target values từ roadmap vẫn là:

```text
20
30
50
75
100
```

nhưng **chỉ được gọi là actual sampling/integration steps nếu solver protocol thực sự là fixed-step**. Với default Dopri5 hiện tại, đây là output time points, không đảm bảo là actual NFE.

## P1

```text
[TODO] standardized latency profiling
[TODO] peak VRAM profiling
[TODO] reproducibility cleanup
[TODO] Boson mismatch investigation
```

## P2

```text
[TODO] generalization
[TODO] TherA benchmark
```

## Deferred

```text
downstream detector
UAV
teacher–student
KD
INT8/QAT
FPGA
```

---

# 6. Lỗi, rủi ro, data leakage và reproducibility cần kiểm tra

## 6.1. FID protocol mismatch

Paper FID và ours FID có thể khác do:

```text
sample counts
subset composition
preprocessing
thermal scaling
FID implementation/version
image resizing
channel conversion
```

Không so absolute FID như apples-to-apples nếu protocol chưa match.

## 6.2. Boson crop/test protocol

High priority. Inspect:

```text
ThermalGen/configs/datasets/Boson_night.yml
ThermalGen/dataloaders/STGLDataset.py
ThermalGen/datasets_preprocess/STGL/folder_config.yml
ThermalGen/eval_cfg_experiments.py
```

Need answer:

```text
500 patches được lấy thế nào?
từ flight nào?
stratification criteria?
patch overlap?
patch coordinates deterministic?
train/test spatial overlap?
thermal normalization?
RGB source map?
```

## 6.3. FLIR pair selection

Inspect:

```text
align_train.txt
align_validation.txt
ThermalGen/eval_cfg_experiments.py
```

Need verify 361 pairs are deterministic and from intended split.

## 6.4. MSRS contamination

Ensure evaluation only uses:

```text
datasets_raw/MSRS/test/vi
datasets_raw/MSRS/test/ir
```

not train/detection split.

## 6.5. Seed reproducibility

Check `set_deterministic_seed()` covers:

```text
random
numpy
torch
torch.cuda
backend deterministic flags
```

## 6.6. Metric aggregation semantics

High priority before final paper.

Need document exact reduction for:

```text
PSNR
SSIM
FID
LPIPS
```

## 6.7. LPIPS/FID thermal-channel handling

Current code repeats grayscale thermal to 3 channels. State explicitly in methodology.

## 6.8. Timing methodology

Current `time_per_img` is diagnostic and includes metric computation inside the timed loop; it is **not model-only inference latency**. Build a standardized profiler for Phase 1.3.

## 6.9. Dependency reproducibility

Snapshot environment includes:

```text
torch 2.11.0+cu128
torchvision 0.26.0+cu128
torchmetrics 1.9.0
diffusers 0.40.0
numpy 2.2.6
scipy 1.15.3
timm 1.0.29
```

Compare real environment against:

```text
ThermalGen/env.yml
```

## 6.10. Result provenance

Future JSON should record at least:

```json
{
  "git_commit": "...",
  "model_id": "...",
  "dataset": "...",
  "sample_manifest": "...",
  "resolution": 256,
  "steps": 50,
  "cfg": 2.0,
  "seed": 42,
  "dtype": "...",
  "torch_version": "...",
  "torchmetrics_version": "...",
  "gpu": "...",
  "timestamp": "..."
}
```

---


## 6.11. Critical sampling-protocol risk: adaptive Dopri5

Current inference calls `self.sampler.sample_ode()` without arguments, therefore inherits:

```text
sampling_method = dopri5
num_steps = 50
atol = 1e-6
rtol = 1e-3
```

For this adaptive solver, source comments explicitly state `num_steps` controls saved/interpolated datapoints rather than actual integration-step count.

Before any Phase 1.3 full run:

```text
[ ] instrument actual NFE / model forward count
[ ] verify what paper/roadmap means by “sampling steps”
[ ] decide adaptive-output-grid vs fixed-step protocol
[ ] freeze solver + atol + rtol
[ ] report NFE alongside requested step/output count
```

## 6.12. Dataset-subset terminology/provenance

Current “stratified” helper is deterministic uniform-index subsampling.

Use precise terminology in future reports unless semantic strata are actually implemented.

For Boson, preserve original coordinate/index in future manifests rather than only local IDs such as `boson_00000`.

## 6.13. Multi-seed scope

Current 3-seed validation:

```text
same deterministic sample subset
different generation seeds
```

Therefore it measures stochastic-generation stability, not dataset/subset uncertainty.

## 6.14. Existing split selection is more resolved than earlier handoff implied

Current code explicitly uses:

```text
MSRS: datasets_raw/MSRS/test
FLIR: datasets_raw/FLIR/align/align_validation.txt
Boson: STGLDataset(... split="test", shuffle=False)
```

Still create manifests, but do not present the split identity as wholly unknown.

---

# 7. Phase 1.3 — Action Plan cho Codex

## 7.1. Scientific goal

Phase 1.3 trả lời:

> Sampling steps ảnh hưởng thế nào đến quality và latency, và đâu là điểm elbow tốt nhất?

Primary outputs:

```text
FID
LPIPS
PSNR
SSIM
latency/image
peak VRAM
```

## 7.2. Fixed controls inherited from Phase 1.2

```text
MSRS L/2       CFG 2.0
FLIR L/2       CFG 4.0
Boson-night    CFG 2.0
```

Sweep:

```text
20
30
50
75
100
```

Stage-A seed:

```text
42
```

Resolution:

```text
256 × 256
```

Use same exact sample manifests as Phase 1.2.

## 7.3. Required Stage 0 + two-stage experiment strategy

### Stage 0 — Solver/NFE audit (mandatory)

Before any 20/30/50/75/100 sweep:

```text
1. Confirm current inference calls sample_ode() with defaults.
2. Confirm default solver = dopri5.
3. Instrument actual model-forward count / NFE.
4. Run 2–5 samples at requested num_steps = 20 and 100.
5. Compare:
   - output
   - actual NFE
   - model-only latency
   - solver behavior
6. Decide whether Phase 1.3 is:
   A) adaptive output-grid ablation, or
   B) fixed-step compute-budget ablation.
```

Do not proceed to a full GPU sweep before this is resolved.

### Stage A — Single-seed sweep after Stage 0

Run:

```text
3 datasets × 5 step settings
ThermalGen-L/2
seed 42
```

Measure:

```text
FID
LPIPS
PSNR
SSIM
latency/image
peak VRAM
```

### Stage B — Validate only promising steps

After Stage A, multi-seed only 2–3 candidate step counts, e.g.:

```text
30
50
75
```

Seeds:

```text
42
123
456
```

## 7.4. XL/2 follow-up

After L/2 elbow is known, test XL/2 mainly on MSRS.

Minimal useful test:

```text
fast candidate
elbow candidate
50-step baseline
```

Scientific question:

> Does XL/2 preserve quality at fewer integration steps better than L/2?

## 7.5. Suggested hypotheses

### H7 — Sampling Saturation

Quality improves with more sampling steps but exhibits diminishing returns after an elbow.

### H8 — Metric Sensitivity

FID/LPIPS and PSNR/SSIM may respond differently to reduced sampling steps.

### H9 — Capacity × Steps Interaction

XL/2 may maintain quality differently from L/2 when sampling steps are reduced.

### H10 — CFG × Steps Interaction

Optimal CFG at 50 steps may not remain optimal at substantially fewer steps.

Do **not** immediately run full CFG × step grid.

---

# 8. Files/functions Codex nên tác động

## 8.1. New recommended script

Create:

```text
ThermalGen/eval_sampling_steps.py
```

Do not overwrite historical CFG scripts unless necessary.

Reuse from:

```text
ThermalGen/eval_cfg_experiments.py
```

Potential reusable items:

```text
ThermalGenSIT
set_deterministic_seed
dataset preparation logic
metric update logic
JSON/CSV output pattern
```

## 8.2. Core area to inspect for step control

```text
ThermalGen/thermalgen_demo.py
ThermalGen/thermalgen.py
ThermalGen/models/generative_models/sit_networks/integrators.py
ThermalGen/models/generative_models/sit_networks/transport.py
ThermalGen/configs/generate/sit_l2_concat_2.yml
ThermalGen/configs/test/sit/
ThermalGen/configs/test/sit_cond/
```

Goal:

```text
find exact variable/config controlling sampling steps
find solver
find true NFE
find CFG forward-call behavior
```

Do not assume parameter name without reading code.

## 8.3. Standardized profiler

Recommended helper:

```text
ThermalGen/utils/profiling.py
```

Required behavior:

```python
torch.cuda.synchronize()
# warm-up runs
torch.cuda.reset_peak_memory_stats()
# timed inference
torch.cuda.synchronize()
# torch.cuda.max_memory_allocated()
```

Report:

```text
mean latency
std latency
median latency
peak VRAM
```

## 8.4. Output directory

Recommended:

```text
ThermalGen/results_sampling_steps/
```

Files:

```text
sampling_steps_summary.csv
sampling_steps_full.json
sampling_steps_multiseed.csv
sampling_steps_multiseed.json
sample_manifests/
```

Prefer names encoding:

```text
dataset
model
cfg
steps
seed
```

## 8.5. Sample manifests

Create deterministic manifests:

```text
ThermalGen/results_sampling_steps/sample_manifests/msrs_361.txt
ThermalGen/results_sampling_steps/sample_manifests/flir_361.txt
ThermalGen/results_sampling_steps/sample_manifests/boson_500.json
```

---

# 9. Command plan dự kiến

Codex phải inspect CLI/API trước khi xác nhận options.

Recommended target UX:

```powershell
cd W:\RGB2Thermal\ThermalGen
.\.venv\Scripts\activate
```

Potential CLI:

```powershell
python eval_sampling_steps.py `
  --dataset msrs `
  --model xjh19972/ThermalGen-L-2 `
  --cfg 2.0 `
  --steps 20 30 50 75 100 `
  --seed 42
```

FLIR:

```powershell
python eval_sampling_steps.py `
  --dataset flir `
  --model xjh19972/ThermalGen-L-2 `
  --cfg 4.0 `
  --steps 20 30 50 75 100 `
  --seed 42
```

Boson:

```powershell
python eval_sampling_steps.py `
  --dataset boson `
  --model xjh19972/ThermalGen-L-2 `
  --cfg 2.0 `
  --steps 20 30 50 75 100 `
  --seed 42
```

**Suy luận:** Đây là desired CLI design, chưa phải command đã tồn tại. Codex phải implement/verify trước khi chạy.

---

# 10. Definition of Done cho Phase 1.3

```text
[ ] deterministic sample manifests
[ ] 20/30/50/75/100 sweep
[ ] same CFG control per dataset
[ ] same resolution/preprocessing
[ ] seed 42 first-stage results
[ ] FID/LPIPS/PSNR/SSIM
[ ] standardized latency
[ ] peak VRAM
[ ] JSON raw outputs
[ ] CSV summary
[ ] plots steps→quality
[ ] plot quality→latency
[ ] selected elbow with explicit rule
[ ] multi-seed validation for shortlisted step counts
[ ] report Markdown for Phase 1.3
```

Recommended plots:

```text
Steps → FID
Steps → LPIPS
Steps → PSNR
Steps → SSIM
Steps → latency
FID → latency Pareto
```

---

# 11. Suggested decision rule for the sampling-step elbow

**Suy luận / recommended pre-registered rule:**

Choose the lowest step count satisfying approximately:

```text
FID degradation ≤ 2% from best tested setting
LPIPS degradation ≤ 1–2%
latency reduction ≥ 25%
```

Finalize thresholds before seeing Phase 1.3 results if possible.

---

# 12. TherA status

Roadmap contains a planned TherA phase.

Referenced paper/file:

```text
new/2602.19430v2.pdf
```

Planned workspace:

```text
W:\RGB2Thermal\TherA
```

Current context does **not** contain a completed TherA benchmark comparable to ThermalGen.

Therefore:

```text
TherA results must not be invented
TherA performance must not be assumed
TherA VRAM claims in roadmap are not experiment results from this workspace
```

---


## 12.1. TherA details that must be preserved for future handoff

Roadmap distinguishes:

```text
TherA Reference-cache inference
```

from:

```text
full TherA-VLM pipeline
```

Reference-cache uses precomputed hidden states and should **not** be described as the full VLM pipeline.

Caches listed in the roadmap:

```text
SUNNY.pt
CLOUDY.pt
RAINY.pt
NIGHT.pt
```

Current roadmap CLI naming:

```text
--rgb-dir
--output-dir
--reference-cache
```

Do not revive the older `--input_dir` command without checking repository code.

Future ThermalGen vs TherA comparison should keep identical, where technically possible:

```text
input RGB
resolution
preprocessing
sample set
seed policy
metric implementation
```

Qualitative comparison dimensions already defined in roadmap:

```text
micro-detail
boundary preservation
thermal contrast
object/background separation
artifact
hallucination
thermal plausibility
```

TherA controllability test:

```text
same RGB
× SUNNY / CLOUDY / RAINY / NIGHT
```

with scene geometry expected to remain stable while thermal appearance changes.

---

# 13. Open Questions for Codex

## Q1 — Where is current sampling control?

Partially resolved from source:

```text
Sampler.sample_ode(
    sampling_method="dopri5",
    num_steps=50,
    atol=1e-6,
    rtol=1e-3
)
```

and both main inference paths call:

```python
sample_fn = self.sampler.sample_ode()
```

Remaining Codex task: expose these parameters cleanly in the evaluation wrapper and instrument actual NFE.

## Q2 — Does changing steps alter random-noise consumption?

If yes, design paired comparison carefully.

## Q3 — What solver/integrator is used?

Inspect:

```text
integrators.py
transport.py
thermalgen_demo.py
```

## Q4 — Is `num_steps` equal to actual NFE?

**Resolved for the current default:** No. Current solver is adaptive Dopri5; code comments state `num_steps` is output datapoints/interpolation points, not actual integration-step count.

Codex must instrument actual NFE/model-forward count. CFG also expands the batch to conditional + null-label paths, so compute cost must be reported separately from nominal `num_steps`.

## Q5 — What exactly does No-CFG mean?

Resolved:

```text
cfg_scale <= 1 → use_cfg=False
normal conditional forward with y=dataset_idx
no y_null branch
```

Therefore `No-CFG` is conditional inference without guidance, **not unconditional generation**. A separate `force_un` branch exists in `thermalgen.py` and must not be conflated with No-CFG.

## Q6 — Why is Boson optimum different from paper?

Investigate protocol systematically.

## Q7 — Are FLIR 361 pairs identical across all experiments?

Create/verify manifest.

## Q8 — Does current PSNR field match mean per-image PSNR?

Verify from raw JSON and TorchMetrics semantics.

## Q9 — Can current FID scores be directly compared with paper FID?

Only after protocol equivalence is established.

## Q10 — Should Phase 1.3 include XL/2 immediately?

Recommended from ChatGPT Web:

```text
No.
First identify L/2 elbow.
Then test XL/2 on a small number of informative step counts.
```

---

# 14. Corrections to preserve when writing future reports

## 14.1. Do not state

```text
“All three datasets have different optimal CFG.”
```

Correct:

```text
MSRS and Boson-night → CFG2 by FID
FLIR → CFG4 by FID
```

## 14.2. Do not state

```text
“No-CFG always maximizes PSNR/SSIM.”
```

Correct:

```text
MSRS/FLIR: No-CFG best pixel metrics
Boson: CFG2 best PSNR, No-CFG best SSIM
```

## 14.3. Do not state

```text
“Multi-seed proves the CFG optimum is statistically stable.”
```

More defensible:

```text
“The selected configurations show low stochastic variance across three seeds.”
```

## 14.4. Do not state

```text
“FLIR absolute FID gap is caused by the smaller sample count.”
```

Correct:

```text
“Sample count/protocol differences are possible contributors; controlled experiments are required for causal attribution.”
```

## 14.5. Do not state

```text
“Sub-50 is a literature record.”
```

Correct:

```text
“Best result under the current project protocol.”
```

---

# 15. Recommended immediate Codex task

When Codex opens this workspace, first do the following **without running a long GPU experiment yet**:

```text
1. Read:
   - CHATGPT_WEB_PROJECT_REPORT.md
   - MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md
   - LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md

2. Inspect:
   - eval_cfg_experiments.py
   - eval_cfg_multiseed.py
   - thermalgen_demo.py
   - thermalgen.py
   - models/generative_models/sit_networks/integrators.py
   - models/generative_models/sit_networks/transport.py
   - utils/metrics.py

3. Determine:
   - exact sampling-step control
   - solver/NFE behavior
   - CFG forward-call behavior
   - exact dataset sampling functions

4. Implement:
   - eval_sampling_steps.py
   - reproducible sample manifests
   - standardized CUDA profiler
   - results_sampling_steps/

5. Smoke test:
   - 2–5 samples
   - two step counts
   - verify outputs change
   - verify metrics/timing work
   - do NOT launch full benchmark until smoke test passes

6. Only then run Stage A.
```

---


# 15A. Future roadmap items that remain part of project context

These are **not immediate tasks**, but Codex should retain them so context is not lost.

## Generalization / in-the-wild

Roadmap proposes groups:

```text
Day
Night
Indoor
Low-light
Fog/Rain
```

Prefer roughly 20–50 images/group when feasible.

For custom images without GT thermal:

```text
do not use PSNR/SSIM/FID/LPIPS as primary metrics
```

Qualitative rubric targets:

```text
geometry preservation
thermal realism
object contrast
artifact
overall
hallucination
whether output merely copies grayscale RGB appearance
```

## Downstream perception

Deferred for now, but research question remains:

> Does synthetic thermal preserve information useful for object detection?

Candidate metrics:

```text
mAP50
mAP50-95
Precision
Recall
```

Important caveat from roadmap:

```text
MSRS should not automatically be treated as the canonical detection benchmark.
```

If downstream detection is activated later, choose a dataset with appropriate annotations/protocol, e.g. roadmap mentions M3FD/FLIR/AVIID depending on experiment design.

## Root-cause analysis

Final study should not stop at aggregate metrics.

Per-image analysis:

```text
top/bottom cases
metric outliers
where XL/2 helps most
where XL/2 adds little
where CFG helps/hurts
```

Scene groups:

```text
Dark scene
Bright scene
Small object
Large object
High thermal contrast
Low thermal contrast
Complex background
Occlusion
```

Questions:

```text
When does XL/2 help?
When does CFG help?
When does CFG damage geometry/thermal plausibility?
Is extra solver compute worth latency?
```

---

# 16. HANDOFF FOR CODEX

## Project

```text
W:\RGB2Thermal
```

## Current scientific task

```text
RGB-to-Thermal Image Translation
Primary baseline: ThermalGen
Next phase: Phase 1.3 Sampling-Step Ablation
```

## Completed

```text
Model scaling B/2 vs L/2 vs XL/2
CFG ablation on MSRS / FLIR / Boson-night
MSRS L/2 vs XL/2 CFG comparison
3-seed validation on selected configurations
```

## Current selected CFG

```text
MSRS L/2     → CFG 2.0
MSRS XL/2    → CFG 2.0
FLIR L/2     → CFG 4.0
Boson-night  → CFG 2.0
```

## Multi-seed

```text
Seeds: 42, 123, 456

MSRS L/2 CFG2:
FID 51.33 ± 0.19
PSNR 24.12 ± 0.02 dB

MSRS XL/2 CFG2:
FID 49.93 ± 0.10
PSNR 24.19 ± 0.01 dB

FLIR L/2 CFG4:
FID 91.79 ± 0.10
PSNR 16.74 ± 0.04 dB

Boson-night L/2 CFG2:
FID 202.81 ± 1.13
PSNR 7.46 ± 0.02 dB
```

## Important unresolved issue

```text
Boson paper optimum: CFG8
Our optimum: CFG2
Do not explain away without protocol investigation.
```

## Next experiment

```text
STAGE 0 FIRST:
audit adaptive Dopri5 semantics
instrument actual NFE/model-forward count
verify sample_ode defaults and paper/roadmap protocol

ONLY AFTER STAGE 0:
target sweep values = 20 / 30 / 50 / 75 / 100
ThermalGen-L/2
seed 42
fixed dataset-specific CFG
same exact sample manifests

Metrics:
PSNR / SSIM / FID / LPIPS
+ standardized model-only latency
+ peak VRAM
+ actual NFE
```

Critical: with current default Dopri5, `num_steps` is not automatically actual integration steps.

## Files to inspect first

```text
ThermalGen/eval_cfg_experiments.py
ThermalGen/eval_cfg_multiseed.py
ThermalGen/thermalgen_demo.py
ThermalGen/thermalgen.py
ThermalGen/models/generative_models/sit_networks/integrators.py
ThermalGen/models/generative_models/sit_networks/transport.py
ThermalGen/utils/metrics.py
```

## Recommended new file

```text
ThermalGen/eval_sampling_steps.py
```

## Recommended new output folder

```text
ThermalGen/results_sampling_steps/
```

## Do not do yet

```text
Do not jump to UAV/FPGA/KD.
Do not launch full CFG×steps grid.
Do not treat current time_per_img as publication-grade latency.
Do not call 20/30/50/75/100 “actual integration steps” under adaptive Dopri5 without NFE verification.
Do not call current uniform-index subset “semantic stratification” unless strata are explicitly implemented.
Do not claim Boson mismatch has a known cause.
Do not call Sub-50 a literature-wide record.
```

## First Codex deliverable

Before full GPU runs, return:

```text
1. Confirm current `sample_ode()` defaults and call sites.
2. Instrument and report actual NFE/model-forward behavior for Dopri5.
3. Decide scientifically valid Phase 1.3 protocol: adaptive-output-grid vs fixed-step compute budget.
4. Proposed patch/new `eval_sampling_steps.py`.
5. Add deterministic sample manifests preserving original Boson indices/coordinates.
6. Add model-only CUDA profiler separate from metric computation.
7. Smoke-test command.
8. Full Stage-A commands only after Stage-0 smoke test is validated.
```

---

# 17. Source-of-truth hierarchy for future work

If files disagree, use this priority:

```text
1. Raw JSON/CSV experiment outputs
2. Actual current code/config
3. MOC_THUC_NGHIEM_1_2_CFG_ABLATION.md
4. LO_TRINH_NGHIEN_CUU_RGB_TO_THERMAL_DE_XUAT_MOI.md
5. Older roadmap / discussion notes
```

ChatGPT Web context should be used for decisions/interpretation, not to override raw experiment data.

---

# 18. Final status

```text
Phase 1.2: CLOSED
Phase 1.3: READY TO IMPLEMENT
Primary blocker: default adaptive Dopri5 means `num_steps` is not necessarily actual integration steps/NFE; define a scientifically valid Phase 1.3 protocol first
Next agent: Codex
```


---

**Handoff revision:** 2026-09-17 — Final Codex handoff after High-effort audit of solver/NFE, RNG pairing, subset semantics, timing scope, multi-seed provenance, and future roadmap.

---

# 19. Phase 2A Wikimedia execution status — 2026-09-26

This section supersedes the stale Phase 1.3-ready status above while preserving it as historical context.

## Outcome

Phase 1.3 is complete. The approved Phase 2A unpaired Wikimedia Commons pipeline has also completed all automated acquisition, audit, inference, profiling, diagnostic-screening, reference-solver, and human-review-package stages. Human visual ratings are the only remaining Phase 2A task. Phase 2B was not activated.

## Dataset and provenance

- 175 reusable-license Wikimedia Commons RGB photographs: 35 each for Day, Night, Indoor, Low-light, and Fog/Rain.
- Final manifest: `ThermalGen/results_phase2/manifests/phase2_full_manifest.json`.
- Manifest SHA-256: `50bc9be45ce6f1ed9f1a59248d8df8284bbdff03bd0ae59a04e444639e36e80b`.
- Registry: 3,122 normalized candidates from 103 cached API snapshots.
- Source audit: all five final condition sheets passed; 110 objective source violations are retained in the pre-inference exclusion ledger.
- Integrity: zero duplicate page IDs, file hashes, preprocessed hashes, or perceptual-hash pairs at Hamming distance ≤ 6; no excluded page ID remains.

## Measured inference

| Run | N | Actual NFE | Model-only mean | End-to-end | Peak allocated / reserved |
|---|---:|---:|---:|---:|---:|
| ThermalGen-L/2, Euler-20, CFG 2.0 | 175 | exactly 20 | 1.2082 s/image | 214.48 s | 3312.87 / 3630 MiB |
| Dopri5-50 author-reference | 50 | 32–62, mean 47.0 | 2.7944 s/image | 143.59 s | 3314.21 / 3628 MiB |

Euler-20 and Dopri5 were run on the same 50 reference IDs and seeds. Their outputs show close non-semantic numerical agreement: mean absolute difference 0.00767, Pearson 0.99781, and tolerant edge F1 0.87155. This supports solver-output similarity only; it does not establish thermal accuracy or qualitative equivalence.

## Scientific interpretation boundary

Phase 2A has no paired thermal ground truth. No PSNR, SSIM, LPIPS, or FID was computed. OpenCV values are heuristic diagnostics used to select a balanced 60-image human-review subset, not semantic judgments. H1–H7 remain unresolved until the manual 1–5 rubric and condition-consistency pass are completed.

## Human handoff

The ready-to-review package is under:

```text
ThermalGen/results_phase2/human_evaluation/
ThermalGen/results_phase2/human_evaluation/blinded_pass1/randomized_contact_sheet.png
ThermalGen/results_phase2/human_evaluation/blinded_pass1/phase2_human_review_blinded_template.csv
```

The blinding key must remain hidden until Pass 1 is locked. Prefer two independent raters if possible. The complete execution log is `ThermalGen/MOC_THUC_NGHIEM_PHASE_2_GENERALIZATION.md`.

## Current status

```text
Phase 1.2: CLOSED
Phase 1.3: CLOSED
Phase 2A automated execution: COMPLETE
Phase 2A human visual verification: PENDING
Phase 2B paired cross-domain track: NOT ACTIVATED
Next action: complete blinded human ratings, condition-consistency ratings, and rater-agreement analysis
Additional Phase 2A GPU inference required: NO
```
