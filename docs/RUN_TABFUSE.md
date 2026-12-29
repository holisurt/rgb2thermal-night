# Chạy TAB-Fuse và (T + B) / 2 trên ảnh RGB của bạn

`scripts/run_tabfuse.py` sinh ảnh ThermalGen (T) và TherA cấu hình đêm (B) từ ảnh RGB, rồi tạo TAB-Fuse và trung bình pixel (T + B) / 2.

> **Trạng thái kiểm tra (30/12/2026).** Phép fusion khớp từng pixel với code đã dùng cho bài báo. Phần ThermalGen chạy hết trên CPU với trọng số ngẫu nhiên. **Chưa chạy đầu cuối với trọng số thật trên GPU.** Lần đầu hãy thử với 1–2 ảnh.

## Yêu cầu
- GPU NVIDIA từ 8 GB VRAM, driver hỗ trợ CUDA 12.8 trở lên. Python 3.11, git.
- Ổ đĩa trống khoảng 45 GB: khoảng 30 GB trọng số và hai môi trường Python.
- Riêng `fuse` (chỉ ghép ảnh có sẵn) không cần GPU, chỉ cần numpy và pillow.

## Windows (PowerShell)
```powershell
git -c core.longpaths=true clone --single-branch -b fusion-tabfuse https://github.com/holisurt/rgb2thermal-night; cd rgb2thermal-night

# 1. Môi trường chính (ThermalGen, TherA, fusion)
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv\Scripts\python -m pip install -r docker/requirements-docker.txt torchdiffeq==0.2.5

# 2. Môi trường VLM (đặc trưng văn bản của TherA)
py -3.11 -m venv .venv-vlm
.venv-vlm\Scripts\python -m pip install torch==2.11.0 torchvision==0.26.0 --index-url https://download.pytorch.org/whl/cu128
.venv-vlm\Scripts\python -m pip install -r docker/requirements-vlm.txt

# 3. Tải code gốc và trọng số (một lần, tải lại được nếu đứt mạng)
.venv\Scripts\python scripts/run_tabfuse.py setup

# 4. Chạy
.venv\Scripts\python scripts/run_tabfuse.py run --input C:\path\to\rgb --output out
```

## Linux
Như trên, thay `py -3.11` bằng `python3.11`, `.venv\Scripts\python` bằng `.venv/bin/python`, `.venv-vlm\Scripts\python` bằng `.venv-vlm/bin/python`.

## Kết quả trong `out/`
| Thư mục | Nội dung |
|---|---|
| `tabfuse/` | TAB-Fuse (256×256) |
| `average/` | (T + B) / 2 (256×256) |
| `thermalgen/`, `thera_night/` | ảnh T (256×256) và B (480×480) |
| `compare/` | RGB, T, B, trung bình, TAB-Fuse cạnh nhau |

Đứt giữa chừng thì chạy lại đúng lệnh cũ, script làm tiếp phần còn thiếu.

## Tùy chọn
- `--style MSRS|M3FD|KAIST|LLVIP`: style của ThermalGen, mặc định MSRS. Chọn theo camera nhiệt gần với dữ liệu của bạn.
- `--seed 42`: bài báo dùng 42–51 (LLVIP: 42–43 cho TherA).
- Đã có sẵn ảnh T và B: `run_tabfuse.py fuse --t THU_MUC_T --b THU_MUC_B --output out_fuse`.

## Lưu ý
- Ảnh được cắt hình vuông ở giữa.
- Seed của ThermalGen phụ thuộc **thứ tự ảnh trong thư mục**. Muốn ra lại đúng ảnh của bài thì thư mục phải có đúng danh sách ảnh trong `phase7_fusion/data/*/names.txt`.
- GPU khác có thể cho sai khác nhỏ.
- Script luôn trộn. Bước chọn một mô hình hay trộn theo domain cần một tập ảnh có nhiệt thật để hiệu chuẩn, xem `phase7_fusion/paper_analysis/analysis/selection_baselines.py`.
