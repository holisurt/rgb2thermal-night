"""CP4b phase 1: append D30b to P4/P6/DECISIONS.md and TEST_LOG #38b (append-only), verbatim from the CP4b prompt §3, then flag
P4/P7/flags/CP4b_REGISTERED. Copy -> P4/P8/registry_appended_cp4b.md"""
import sys, time
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P8\tools")
from cp4a_common import ROOT, P8, FLAGS, changelog, status, sha256

DEC = ROOT / "P4" / "P6" / "DECISIONS.md"; TL = ROOT / "P4" / "P6" / "TEST_LOG.md"; FLAG = FLAGS / "CP4b_REGISTERED"
assert not FLAG.exists() and "## D30b" not in DEC.read_text(encoding="utf-8") and "| 38b |" not in TL.read_text(encoding="utf-8")
T = time.strftime("%d/%m/%Y %H:%M")
d = f"""
## D30b — bổ sung V1, ghi trước khi sinh ảnh (CP4b, ghi {T})

- **Trong phân phối:** thay V1-T0 bằng **V1-T0d** (KAIST set00 ban ngày, 10 cặp, style 14, crop như KAIST-N). set00 là phần dữ liệu train mà code ThermalGen ghép được từ mirror. Mục đích: kiểm pipeline của mình đúng hay không trên ảnh trong phân phối của style 14.
- **V1-T0 và V1-T1** (set05 đêm, 11 cặp) trở thành phép đo "KAIST đêm ngoài tập test", chỉ báo.
- Các nhánh B và C, biến thể P1, style 10 và 7, mốc p₀ giữ nguyên như D30. (p₀ = 0,239, `P4\\P8\\v1\\p0.json`.)
- Ghi chú thực hiện (CP4b prompt Pha 3): với P1, đầu ra 256×256 được phóng về 640×512, cắt [64:576, 0:512], rồi resize như GT (256×256 bicubic). Tái lập TG đầu phiên CP4b: PASS 100 dB (TGBASE sha256 ac1e17eb…67f7db + tg_shim.py, như CP3).
"""
r = (f"| 38b | {time.strftime('%Y-%m-%d %H:%M')} (ghi trước khi sinh ảnh V1), CP4b V1 (GPU TG seed 42) | KAIST set00 ngày (10 cặp, T0d); set05 đêm (11 cặp, T0/T1, chỉ báo); KAIST-N 240 (P1, S10, S7) | "
     "TEST_LOG #38b (D30b), quy tắc kết luận bổ sung, **thay mục \"Trong phân phối\" của #38**: median pearson của V1-T0d ≥ 0,60 → \"pipeline đúng trong phân phối\"; < 0,40 → \"nghi pipeline\"; 0,40–0,60 → \"không rõ\". "
     "**Nhánh A:** không biến thể nào đạt B hoặc C, và T0d ≥ 0,60 → \"TG14 yếu trên KAIST-N là giới hạn của style/tổng quát hóa, không phải lỗi pipeline; kết luận KAIST v2 giữ nguyên\". "
     "**Không kết luận:** T0d < 0,60 mà không biến thể nào đạt → báo, không chạy nhánh. Các quy tắc nhánh B, C và phần \"kết quả đọc sau nhánh\" của #38 giữ nguyên. "
     "| MỚI: TG s42 T0d, T0, T1, P1, S10, S7 | có (chỉ để đánh giá) | **Không**: ngưỡng và biến thể cố định trước khi sinh ảnh |\n")
with open(DEC, "a", encoding="utf-8") as f:
    f.write(d)
with open(TL, "a", encoding="utf-8") as f:
    f.write(r)
(P8 / "registry_appended_cp4b.md").write_text("# Phần ghi nối CP4b\n\n## DECISIONS.md\n" + d + "\n## TEST_LOG.md\n\n" + r, encoding="utf-8")
changelog("P4/P6/DECISIONS.md", "ghi nối D30b (V1 bổ sung: T0d set00 ngày thay T0)", "CP4b Pha 1", "D30b", DEC)
changelog("P4/P6/TEST_LOG.md", "ghi nối #38b (thay mục trong phân phối của #38)", "CP4b Pha 1", "TEST_LOG #38b", TL)
FLAG.write_text(time.strftime("%Y-%m-%dT%H:%M:%S"), encoding="utf-8")
changelog("P4/P7/flags/CP4b_REGISTERED", "cờ đặt sau khi ghi D30b #38b", "CP4b Pha 1", "D30b", FLAG)
status(f"CP4b Pha 1 xong: D30b, TEST_LOG #38b ghi nối; cờ CP4b_REGISTERED. DECISIONS sha {sha256(DEC)[:12]}…, TEST_LOG sha {sha256(TL)[:12]}…")
print("registered", time.strftime("%H:%M:%S"))
