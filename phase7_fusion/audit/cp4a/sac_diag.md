# Chẩn đoán SAC (CP4a, 14/12/2026 ~20:50) — chỉ đọc

Nguồn dữ liệu:
- log `Microsoft-Windows-CodeIntegrity/Operational` (sự kiện cũ nhất 2026-10-26);
- `P4\P7\g_cp3_log.txt`, `P4\P7\CHANGELOG.md`;
- các file pip `RECORD` của `ThermalGen\.venv`.

Không chạy lại TG, không thử trình thông dịch hay đường dẫn nào khác, không đổi cài đặt. Script đọc hash chạy bằng python của TherA, nằm trong scratchpad của phiên.

## 1. Sự kiện CodeIntegrity từ 2026-12-14 20:00

Có 56 sự kiện thuộc các Id được hỏi: 3033 × 14, 3077 × 14, 3089 × 28. Không có 3034 hay 3076. Ngoài ra có 14 sự kiện 3118 ("Smart App Control Block Details"), mỗi cái kèm SHA256 của file bị chặn.

Mọi sự kiện đều có cùng tiến trình nạp và cùng lý do:
- **Tiến trình nạp:** `powershell.exe`.
- **Lý do:**
  - 3033: "did not meet the Enterprise signing level requirements";
  - 3077: "…or violated code integrity policy (Policy ID:{0283ac0f-fff1-49ae-ada1-8a933130cad6})", tức là bị chặn ở chế độ thi hành;
  - 3089: thông tin chữ ký, ở đây là "Unknown", signing level "None", nghĩa là file **không ký số**.

| giờ | Id | file bị chặn |
|---|---|---|
| 20:26:57 | 3033, 3077 (×2) | `C:\Users\USER\AppData\Roaming\uv\python\cpython-3.10.21-windows-x86_64-none\python.exe` |
| 20:27:08 | 3033, 3077 | `W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe` |
| 20:27:10 | 3033, 3077 (×2) | `W:\RGB2Thermal\ThermalGen\.venv\Scripts\python.exe` |
| 20:27:10 | 3033, 3077 (×3) | `…\cpython-3.10.21-windows-x86_64-none\python.exe` |
| 20:27:16 | 3033, 3077 (×3) | `…\cpython-3.10.21-windows-x86_64-none\python.exe` |
| 20:27:21, :23, :24 | 3033, 3077 (×3) | `W:\RGB2Thermal\ThermalGen\.venv\Scripts\pythonw.exe` |

Mỗi cặp 3033/3077 đi kèm hai sự kiện 3089 (chữ ký: không có).

Không có sự kiện chặn nào cho `cpython-3.10.21-windows-x86_64-none\pythonw.exe` (sha256 ccb69e96…). File này chạy được lúc 20:27 trong một lần thử in đường dẫn. Lần chạy TG qua nó bị bộ kiểm soát an toàn của phiên từ chối, không phải bị SAC chặn.

**Lịch sử trước đó cho cùng các file** (sự kiện 3033, cả log):

| ngày | file | số lần |
|---|---|---|
| 2026-11-15 | venv `python.exe` | 2 |
| 2026-12-03 | venv `python.exe` | 6 |
| 2026-12-12 | `regex\_regex.cp310-win_amd64.pyd` | 3 |
| 2026-12-12 | uv `DLLs\_elementtree.pyd` | 3 |
| 2026-12-12 | uv `DLLs\_socket.pyd` | 1 |
| 2026-12-13 | `_regex.pyd` | 8 |
| 2026-12-13 | venv `python.exe` | 7 |
| 2026-12-13 | uv `_elementtree.pyd` | 4 |
| 2026-12-14 (trước 20:00) | `_regex.pyd` | 2 |

→ **20:26:57 ngày 14/12 là lần đầu tiên base `python.exe` (uv 3.10.21) bị chặn.**

## 2. Từng file bị chặn

| file | SHA256 hiện tại (= hash trong 3118) | LastWriteTime | ký số | dùng trong CP3? |
|---|---|---|---|---|
| uv `cpython-3.10.21-windows-x86_64-none\python.exe` | `ac1e17eba07f7f5fef1021f0b3539c8f765ed671cc2b33717ee7215d7967f7db` | 2026-09-08 11:38:02 | NotSigned | **Có.** Xem chi tiết dưới bảng. |
| `ThermalGen\.venv\Scripts\python.exe` (launcher uv) | `2282ba76ea805c7e873222a1cf164503bb3073dfb6097cd4a5187a45b6709231` | 2026-09-08 11:38:10 | NotSigned | **Không.** Bị chặn từ 13/12 04:20 (CHANGELOG dòng 42), nên CP1–CP3 chuyển sang base python qua `tg_shim.py`. |
| `ThermalGen\.venv\Scripts\pythonw.exe` | `99420c3937ed438d36222a500201b27b65526459ea133eb596cd1b9b62f9770a` | 2026-09-08 11:38:10 | NotSigned | **Không**, chưa từng dùng. Bị chặn lần đầu trong lần thử của tôi lúc 20:27:21. |

**Base `python.exe` trong CP3:**
- `g_cp3_queue.ps1:14` có `$TGBASE = …\cpython-3.10-windows-x86_64-none\python.exe`. Đường dẫn này là junction trỏ tới `cpython-3.10.21-windows-x86_64-none`, tức chính file này, chạy kèm `tg_shim.py`.
- Theo `g_cp3_log.txt`, file chạy thành công từ 13/12 23:10:52 (TG repro PASS 100 dB) tới 14/12 01:51:49 (K1_TG14 rc 0, 10 × 240 ảnh). Không có dòng LAUNCH FAILED nào.
- Hash lúc đó không được ghi lại, nhưng LastWriteTime 2026-09-08 không đổi, và hash SAC báo bằng hash hiện tại.

## 3. So hash với bản ghi CP0/CP1

**Không có bản ghi SHA256 nào** của uv `python.exe` hay của các DLL/pyd mà TG nạp trong CP0/CP1. Tôi đã tìm `ac1e17eb`, `2282ba76`, `99420c39`, `ccb69e96`, `python310.dll` trong `W:\RGB2Thermal`, bỏ qua `.venv`. Chỉ tìm thấy một danh sách kích thước có `torchvision/python310.dll` (4,69 MiB), trong `artifacts\…LEGACY_FULL_CONTEXT_EXPORT.md:444`. Vì vậy không so trực tiếp với CP0/CP1 được.

Để thay thế, tôi dùng các bản ghi có sẵn:
- **pip `RECORD` của `ThermalGen\.venv`** (ghi lúc cài): 266 / 266 file .pyd/.dll khớp hash; 0 lệch; 0 thiếu. 11 file của `torchvision-0.26.0+cu128` không có hash trong RECORD nên không kiểm được: `_C.pyd`, `image.pyd`, `cudart64_12.dll`, `jpeg8.dll`, `libjpeg.dll`, `libpng16.dll`, `libsharpyuv.dll`, `libwebp.dll`, `nvjpeg64_12.dll`, `python310.dll`, `zlib.dll`.
- **`regex\_regex.cp310-win_amd64.pyd`:** sha256 `e41ba00d39daa164989357b744fba90f106c7c888ac08cc2f6fe56717c0130a4`, mtime 2026-09-08 11:47:25. Có trong 266 file khớp RECORD. Bị SAC chặn từ 12/12; TG không cần nó khi suy luận (stub `utils.metrics`).
- **uv cpython 3.10.21:** không có RECORD. Cả 38 file exe/dll/pyd (exe, `python310.dll`, `python3.dll`, `DLLs\*.pyd`, `DLLs\*.dll`) đều có mtime 2026-09-08, là ngày cài. Hash một số file chính:

| file | sha256 |
|---|---|
| `python.exe` | `ac1e17eb…67f7db` |
| `pythonw.exe` | `ccb69e96…ab63d` |
| `python310.dll` | `ec5073e5…9d0229` |
| `python3.dll` | `d23d6f81…7bee2a` |
| `DLLs\_socket.pyd` | `81a9a76e…be12c2` |
| `DLLs\_elementtree.pyd` | `880a5b57…90fc8e` |
| `DLLs\_ctypes.pyd` | `16e53ac8…910ba2` |
| `DLLs\libffi-8.dll` | `9c40e614…c8fd7` |

## 4. File .exe / .dll / .pyd mới dưới `P4\P8\`

Không có file nào. `P4\P8\tools\__pycache__` chỉ chứa .pyc do python của TherA tạo khi import các module CP4a.

## Nhận định (chỉ từ dữ liệu trên)

- File base `python.exe` không đổi: mtime cũ, và cùng file đã chạy được tới 01:51 sáng nay.
- File không ký số. Mọi chặn đều là "signing level / policy" của SAC (policy {0283ac0f-…}).
- Mẫu chặn giống những lần venv launcher bị chặn lúc có lúc không (11-15, 12-03, 12-13). Đây là quyết định uy tín/đám mây của SAC thay đổi theo thời gian với file không ký, **không phải** file bị hỏng hay bị sửa.
- Các DLL/pyd của venv TG còn nguyên theo RECORD.

Chưa ghi dòng CHANGELOG nào cho chẩn đoán này, vì yêu cầu là "không làm gì thêm".
