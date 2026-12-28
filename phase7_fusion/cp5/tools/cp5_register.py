"""CP5 phase 1: append D32, D33 to P4/P6/DECISIONS.md and TEST_LOG #40, #41 (append-only), verbatim from the CP5 prompt §3-§4, BEFORE
any LLVIP download and any image generation; then flag P4/P7/flags/CP5_REGISTERED. Copy -> P4/P9/registry_appended_cp5.md.
In TEST_LOG table rows the absolute value bars of |g| are written as \\|g\\| (markdown table escape; renders as |g|)."""
import sys, time
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
from cp5_common import ROOT, P9, FLAGS, changelog, status, sha256

DEC = ROOT / "P4" / "P6" / "DECISIONS.md"; TL = ROOT / "P4" / "P6" / "TEST_LOG.md"; FLAG = FLAGS / "CP5_REGISTERED"
dt, tt = DEC.read_text(encoding="utf-8"), TL.read_text(encoding="utf-8")
assert not FLAG.exists() and "## D32" not in dt and "## D33" not in dt and "| 40 |" not in tt and "| 41 |" not in tt
T = time.strftime("%d/%m/%Y %H:%M")
d = f"""
## D32 — Hoàn tất 10 seed (CP5, ghi {T}, trước mọi lần sinh ảnh của CP5)

- Không có giả thuyết fusion mới. Mọi luật, tham số, EVAL-v1, quy tắc bootstrap (theo ảnh: MSRS, FMB; theo cụm: M3FD-N, KAIST-N), tiêu chí 1–5 và quy tắc H1–H5 (#35) giữ nguyên như v2. Kết quả là v3; v2 vẫn là bản đã đăng ký cho CP3.
- **E7 với cặp seed rời nhau:**
  - Với mỗi domain, chia 10 seed thành 5 cặp rời theo thứ tự (42,43), (44,45), (46,47), (48,49), (50,51).
  - Với cặp (i, j): R2-1 = R2 của TG seed i và B seed i; TG-ens-2 = trung bình TG seed i, j; B′-ens-2 = trung bình B′ seed i, j.
  - Δ của từng ảnh lấy trung bình qua 5 cặp; CI bootstrap 2000 theo đơn vị của domain.
  - Báo R2-1 − TG-ens-2 và R2-1 − B′-ens-2 cho recall người, pearson, DISTS, false_hot.
- **V3 với đủ seed:** a1, Δ_img, G_τ với τ\\* = 0,2224 **cố định** (không chọn lại). Báo H7, H8 theo đúng #39, nhãn "v3 — đủ seed".

## D33 — V2: LLVIP-N, đêm tối, domain kiểm (CP5, ghi {T}, trước khi tải LLVIP)

- Dữ liệu, tập con, crop, nhãn, cụm, pipeline: như Pha V.1–V.3 của prompt CP5:
  - nguồn: link chính thức trong README `bupt-ai-cz/LLVIP`, hoặc mirror Hugging Face ghim commit; chỉ tập test (`visible`, `infrared`, `Annotations`); trần 5 GB, lưu `G:\\RGB2Thermal_dl\\LLVIP\\`;
  - tập LLVIP-N (`data\\LLVIP_v2\\`): chỉ tập test; cụm = các frame cùng cảnh cách nhau ≤ 10 s, nếu không có thông tin thời gian thì cụm = (cảnh, chỉ số frame // 50); chọn ngẫu nhiên seed 0, ≤ 3 ảnh/cụm, 120 ảnh; không lọc theo độ sáng hay theo có người;
  - crop giữa [128, 0, 1152, 1024] của ảnh 1280×1024, đánh giá ở 256 px như EVAL-v1; nhãn: hộp `person` trong XML, "người nóng" = z_GT > 0,25 như EVAL-v1;
  - GPU: L-TG (TG style LLVIP, seed 42–51), L-TG10 (TG style 10, seed 42–43, độ nhạy), L-B (TherA-B v1: prompt v1, z̄ của MSRS, DDIM 100, CFG 3.5/1.5, seed 42–43).
- **Nhãn rò rỉ:** LLVIP có trong tập train của ThermalGen (theo `v1_tg_preproc.md`), và tập test LLVIP được ThermalGen dùng làm val. Vì vậy với TG, LLVIP-N là **trong phân phối**. Với TherA-B: chưa rõ. V2 kiểm điều kiện **đêm tối**, không kiểm khả năng zero-shot của TG.
- Mọi luật, tham số, tiêu chí 1–5 giữ nguyên như D24/D25.
"""
r40 = (f"| 40 | {time.strftime('%Y-%m-%d %H:%M')} (ghi trước mọi lần sinh ảnh CP5), CP5 đủ 10 seed (D32) | MSRS, FMB (TG10, TG7), M3FD-N, KAIST-N: 10 seed TG và TherA-B | "
       "TEST_LOG #40 — quy tắc báo thay đổi so với v2: Một kết luận (ĐẠT/KHÔNG ĐẠT của tiêu chí 1–5, H1–H5, dấu của E7 theo từng domain, H7/H8) gọi là **\"đổi\"** nếu nhãn khác v2. "
       "Một con số gọi là **\"dịch đáng kể\"** nếu ước lượng điểm v3 nằm ngoài CI 95 % của v2. Mọi kết luận \"đổi\" và mọi con số \"dịch đáng kể\" đều phải liệt kê ở mục 3 của báo cáo. "
       "Dự báo trước (để đối chiếu, không phải giả thuyết): **không kết luận nào đổi**. "
       "| MỚI: TherA-B FMB s49–51, M3FD-N s44–51, KAIST-N s46–51; TG M3FD-N s45–51 | có | **Không**: luật, tham số, EVAL-v1 giữ nguyên v2 |\n")
r41 = (f"| 41 | {time.strftime('%Y-%m-%d %H:%M')} (ghi trước khi tải LLVIP và trước mọi lần sinh ảnh), CP5 V2 (D33) | LLVIP-N 120 ảnh (tập test LLVIP; TG trong phân phối) | "
       "TEST_LOG #41 — giả thuyết và quy tắc kết luận (bootstrap 2000 theo cụm, seed 0): "
       "**H9 (nhánh theo khoảng cách nguồn, lặp lại H4):** g = pearson(B) − pearson(TG) trên LLVIP-N. Nếu \\|g\\| ≤ 0,10: ĐẠT khi pearson(R2) > max(pearson(TG), pearson(B)) với CI loại 0. "
       "Nếu \\|g\\| > 0,10: ĐẠT khi pearson(R2) < pearson của nguồn tốt hơn với CI loại 0. Còn lại: KHÔNG ĐẠT. "
       "**H10 (cùng chi phí, E7 cặp 42–43):** gọi S là nguồn tốt hơn theo g. Nếu \\|g\\| ≤ 0,10: ĐẠT khi pearson(R2-1) − pearson(S-ens-2) > 0 (CI dưới > 0). "
       "Nếu \\|g\\| > 0,10: ĐẠT khi hiệu đó < 0 (CI trên < 0). R2-1 lấy trung bình hai cách gán seed (42 và 43). "
       "**H11 (luật vùng không hơn R2, lặp lại H2):** không luật nào trong E2a/b/c, E3, E4 (nền TG hay R2) đạt tiêu chí 5 so với R2. "
       "**H12 (tín hiệu không cần GT, lặp lại H7):** Spearman(a1, Δ_img) > 0, CI loại 0. Báo thêm H8 với τ* = 0,2224 cố định (nhãn \"kiểm trên V2\"). "
       "**Phân tầng tối:** báo riêng H9 trên tập con Y < 40 nếu có ≥ 40 ảnh; chỉ để báo. Cơ chế đồng thuận (C3) và vật sát ngưỡng: chỉ báo, không phải giả thuyết. "
       "| MỚI: TG LLVIP style s42–51, TG10 s42–43, TherA-B s42–43 trên LLVIP-N | có | **Không**: ngưỡng, τ*, luật cố định trước khi tải dữ liệu |\n")
with open(DEC, "a", encoding="utf-8") as f:
    f.write(d)
with open(TL, "a", encoding="utf-8") as f:
    f.write(r40 + r41)
(P9 / "registry_appended_cp5.md").write_text("# Phần ghi nối CP5\n\n## DECISIONS.md\n" + d + "\n## TEST_LOG.md\n\n" + r40 + r41, encoding="utf-8")
changelog("P4/P6/DECISIONS.md", "ghi nối D32 (đủ 10 seed) và D33 (V2 LLVIP-N)", "CP5 Pha 1", "D32 D33", DEC)
changelog("P4/P6/TEST_LOG.md", "ghi nối #40 (quy tắc báo đổi so với v2) và #41 (H9-H12 trên LLVIP-N)", "CP5 Pha 1", "TEST_LOG #40 #41", TL)
FLAG.write_text(time.strftime("%Y-%m-%dT%H:%M:%S"), encoding="utf-8")
changelog("P4/P7/flags/CP5_REGISTERED", "cờ đặt sau khi ghi D32 D33 #40 #41", "CP5 Pha 1", "D32 D33", FLAG)
status(f"CP5 Pha 1 xong: D32, D33, TEST_LOG #40, #41 ghi nối; cờ CP5_REGISTERED. DECISIONS sha {sha256(DEC)[:12]}…, TEST_LOG sha {sha256(TL)[:12]}…")
print("registered", time.strftime("%H:%M:%S"))
