## 7. KAIST

Công tắc: KAIST_ANNOT_SEARCH = CÓ, KAIST_DOWNLOAD = CÓ. Lúc 13:52–13:53 tôi liệt kê cây file của hai nguồn được phép, chỉ tên và kích thước qua API, ẩn danh, không tải nội dung. Chi tiết ở `P4\P7\kaist_annot_search.md`; danh sách đầy đủ ở `audit\cp2\`.

| Nguồn | Revision | Số mục | Annotation test? |
|---|---|---|---|
| HF `richidubey/KAIST-Multispectral-Pedestrian-Detection-Dataset` | 32b66ff | 23.251 | **Không**: chỉ có `kaist_train/set00–05` (ảnh) và README; không có file .txt/.json/.xml/.mat nào. Card ghi license MIT. |
| GitHub `SoonminHwang/rgbt-ped-detection` | master @ f238a61 | 58 | **Không**: chỉ có mã MATLAB, PDF và model; `data/` chỉ chứa README và script tải từ NAS/OneDrive. Không có bộ "improved test annotations" (Liu et al., 2016). |
| (đối chiếu) mirror pin koifisharriet @ e0b3fec (listing CP1) | e0b3fec | — | **Không**: chỉ có ảnh `kaist_test`. |

**Quyết định (theo §6, phương án an toàn):**
- Không tìm được annotation, nên **bỏ qua KAIST**: không tải gì, không ghi D28, không ghi TEST_LOG #35, không chạy K1/K2.
- Hàng đợi GPU tự bỏ qua K1/K2 (không có cờ `KAIST_READY`) và dồn giờ cho G2b.
- Không mở thêm nguồn ngoài danh sách (NAS/OneDrive trong script tải, hay repo bên thứ ba có bộ nhãn Liu 2016), vì công tắc chỉ cho phép hai nguồn trên.

Hệ quả: kiểm định xác nhận cho R2-sym và E1 α 0,4 (D27b/c) chưa có. Mọi kết quả C2 vẫn là khám phá.
