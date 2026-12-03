"""Build W:\\RGB2Thermal\\P4\\present_2026-10-27\\ (read + copy only) and zip it."""
import datetime, shutil, zipfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

P4 = Path(r"W:\RGB2Thermal\P4")
DST = P4 / "present_2026-10-27"
ZIP = P4 / "present_2026-10-27.zip"
assert not DST.exists() and not ZIP.exists(), "destination exists -> refuse to overwrite"
R, MS, FL, RES, KIT, FC = P4 / "runs", P4 / "C1/msrs", P4 / "C1/flir20", P4 / "results", P4 / "thera_pid_kit", P4 / "from_claude"
missing, copied = [], []

def cp(src, dst):
    src, dst = Path(src), Path(dst)
    if not src.is_file():
        missing.append(f"{dst.relative_to(DST).as_posix()}  (nguồn không có: {src})"); return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst); copied.append(dst); return True

# 01_reports
for f in ["CP1_SETUP_REPORT.md", "CP2_PID_REPORT.md", "CP3_DIAG_REPORT.md", "results/CP2_summary.md"]:
    cp(P4 / f, DST / "01_reports" / Path(f).name)

# 02_tables
T = DST / "02_tables"
for p in sorted((RES / "common").glob("*_summary.json")): cp(p, T / "common" / p.name)
for p in sorted((RES / "struct").glob("*_summary.md")): cp(p, T / "struct" / p.name)
for d in ["diag_day30", "diag_flir20", "diag_night30_enh"]:
    for f in ["summary.md", "summary.json"]: cp(RES / d / f, T / d / f)
for p in sorted((RES / "timing").glob("*.png")) + sorted((RES / "timing").glob("*.json")): cp(p, T / "timing" / p.name)
cp(RES / "diag_timing/phases.txt", T / "diag_timing/phases.txt")

# 03_examples
def stretch(p):   # view-only: scale so the 99th percentile of all RGB values -> 255
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float64)
    p99 = max(np.percentile(a, 99), 1.0)
    return Image.fromarray(np.clip(np.rint(a * 255.0 / p99), 0, 255).astype(np.uint8)), p99

GROUPS = {
    "night": (["00024N", "00838N", "01004N", "01114N", "00766N", "01061N"], [
        ("rgb", MS / "rgb_all"), ("rgb_stretch", MS / "rgb_all"), ("gt", MS / "ir_all"),
        ("ThermalGen", R / "thermalgen_L2e20_msrsN_s42"), ("TherA", R / "thera_matched_msrs_s42"),
        ("PID", R / "pid_flirCM_msrsN_local_s42")]),
    "day": (["00462D", "00186D"], [
        ("rgb", MS / "rgb_all"), ("gt", MS / "ir_all"), ("ThermalGen", R / "thermalgen_L2e20_msrsD30_s42"),
        ("TherA_SUNNY", R / "thera_SUNNY_msrsD30_s42"), ("PID", R / "pid_flirCM_msrsD30_local_s42")]),
    "flir": (["FLIR_09835", "FLIR_09549", "FLIR_09593"], [
        ("rgb", FL / "rgb_all"), ("gt", FL / "ir_all"), ("PID", R / "pid_flirCM_flir20_local_s42")]),
    "enh": (["00866N", "01226N"], [
        ("rgb_stretch", MS / "rgb_all"), ("rgb_enh", MS / "rgb_night30_enh"), ("gt", MS / "ir_all"),
        ("TherA", R / "thera_matched_msrs_s42"), ("TherA_enh", R / "thera_NIGHT_night30enh_s42"),
        ("PID", R / "pid_flirCM_msrsN_local_s42"), ("PID_enh", R / "pid_flirCM_night30enh_local_s42")]),
}
H, BAR = 360, 34
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 22)
ex_rows = []
for g, (stems, cols) in GROUPS.items():
    for s in stems:
        d = DST / "03_examples" / f"{g}_{s}"; d.mkdir(parents=True, exist_ok=True)
        tiles, info = [], []
        for name, src in cols:
            sp = src / f"{s}.png"
            if not sp.is_file():
                missing.append(f"03_examples/{g}_{s}/{name}.png  (nguồn không có: {sp})"); continue
            if name == "rgb_stretch":
                im, p99 = stretch(sp); im.save(d / "rgb_stretch.png"); copied.append(d / "rgb_stretch.png")
                info.append(f"rgb_stretch p99={p99:.0f}")
            else:
                cp(sp, d / f"{name}.png"); im = Image.open(sp)
            info.append(f"{name} {im.size[0]}x{im.size[1]}")
            im = im.convert("RGB")
            tiles.append((name, im.resize((round(im.size[0] * H / im.size[1]), H), Image.BICUBIC)))
        W = sum(t.size[0] for _, t in tiles)
        strip = Image.new("RGB", (W, H + BAR), "white"); dr = ImageDraw.Draw(strip); x = 0
        for name, t in tiles:
            strip.paste(t, (x, BAR)); tw = dr.textlength(name, font=font)
            dr.text((x + (t.size[0] - tw) / 2, 5), name, fill="black", font=font); x += t.size[0]
        strip.save(d / "strip.png"); copied.append(d / "strip.png")
        ex_rows.append(f"| `{g}_{s}` | {len(tiles)}/{len(cols)} | " + ", ".join(info) + " |")

# 04_claude_figures
if FC.is_dir():
    for p in sorted(FC.rglob("*")):
        if p.is_file(): cp(p, DST / "04_claude_figures" / p.relative_to(FC))
else:
    missing.append("04_claude_figures/  (không có W:\\RGB2Thermal\\P4\\from_claude)")

# 05_kit
for f in ["diag_eval.py", "struct_eval.py", "eval_common.py", "enhance_input.py", "tg_infer_dir.py",
          "prep_c1.py", "run_local.ps1", "run_pid_local.ps1", "run_diag_cp3.ps1"]:
    cp(KIT / f, DST / "05_kit" / f)
if (FC / "diag_eval_claude_v1_hotfrac.py").is_file():
    cp(FC / "diag_eval_claude_v1_hotfrac.py", DST / "05_kit/diag_eval_claude_v1_hotfrac.py")
else:
    missing.append("05_kit/diag_eval_claude_v1_hotfrac.py  (không có trong from_claude)")

# 00_README.md
def n_in(sub): return sum(1 for p in (DST / sub).rglob("*") if p.is_file())
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
L = [f"# Gói trình bày Phase 4 — RGB→TIR (MSRS night) — buổi báo cáo 27/10/2026", "",
     f"Tạo lúc {now} trên RTX 5060 Ti 8 GB (W:\\RGB2Thermal\\P4). Chỉ đọc và copy: không sửa hay xóa run/result nào.", "",
     "## Mục lục", "",
     "| Thư mục | Nội dung | Số file |", "|---|---|---|",
     f"| `01_reports/` | CP1_SETUP_REPORT, CP2_PID_REPORT, CP3_DIAG_REPORT, CP2_summary | {n_in('01_reports')} |",
     f"| `02_tables/` | `common/*_summary.json`, `struct/*_summary.md` (gồm `_affine`, `_hist`, `Seeds_*`), `diag_day30|diag_flir20|diag_night30_enh/summary.{{md,json}}`, `timing/*.png|*.json`, `diag_timing/phases.txt` | {n_in('02_tables')} |",
     f"| `03_examples/` | {len(ex_rows)} thư mục `<nhóm>_<stem>`: ảnh ở độ phân giải gốc của từng nguồn + `strip.png` (cao 360 px, BICUBIC, có nhãn cột) | {n_in('03_examples')} |",
     f"| `04_claude_figures/` | copy toàn bộ `P4\\from_claude\\` (docx tổng hợp, figures, script) | {n_in('04_claude_figures') if (DST / '04_claude_figures').exists() else 0} |",
     f"| `05_kit/` | code đánh giá và chạy; `diag_eval_claude_v1_hotfrac.py` giữ nguyên tên, không thay `diag_eval.py` | {n_in('05_kit')} |", "",
     "## Model, commit và checkpoint", "",
     "| Model | Code | Checkpoint | Cấu hình |", "|---|---|---|---|",
     "| ThermalGen-L/2 (anchor, frozen Phase 0–3) | `W:\\RGB2Thermal\\ThermalGen` (không sửa), wrapper `05_kit/tg_infer_dir.py` | HF `xjh19972/ThermalGen-L-2` revision `a57367b490e6dd0eacbd415cd8594b601ca259fe` | Euler 20 NFE, CFG 2, style MSRS=10, seed 42+index, 256×256 |",
     "| TherA | git `48b73942d2ac09c777da17aa6104961dc6395fde` (2026-06-16), có `patch_thera.py` | HF `donkeymouse/TherA` revision `f06978ac1f99b167ecfa6d0b8a67a397fa7a6ce8` (`model.pt`), palette `NIGHT.pt` / `SUNNY.pt` | DDIM 100, cfg-text 3.5, cfg-image 1.5, seed 42 + per-image-seed, native 480×480 |",
     "| PID (FLIR c=M) | git `92a886035093e39fb852601bd39cda932720fe5f` (2026-07-09) + patch P4, taming `3ba01b2` | HF `FerrisMao/PID` `flir_c_M.ckpt` SHA256 `4047432C…AABB88F6`, TeVNet-FLIR, vq-f8 | DDIM 200, eta 0, seed 42, 512×512 |", "",
     "Checkpoint làm việc: CP1 (setup, 26/10), CP2 (eval MSRS night n=182 + PID local + seed/oracle norm, 26/10), CP3 (chẩn đoán day30 / flir20 / night30_enh, 27/10 00:42–01:29).", "",
     "## Protocol C1", "",
     "Mọi model nhận **cùng một ảnh RGB đã center-square crop ở độ phân giải gốc** (MSRS 640×480 → 480×480; FLIR 640×512 → 512×512). "
     "GT IR được crop cùng box. Mỗi model chạy ở độ phân giải riêng (ThermalGen 256, TherA 480, PID 512). "
     "Khi đánh giá, mọi output và GT được chuyển sang grayscale rồi resize về **256×256 bằng một lệnh PIL BICUBIC chung**, và ghép theo stem. "
     "Metric: PSNR/SSIM/LPIPS/FID/KID (`eval_common.py`), MS-SSIM/GMSD/DISTS/mEF1/phân tách cạnh kept-leak-hall-lost (`struct_eval.py`), "
     "và chẩn đoán có baseline cùng oracle hist-normalization (`diag_eval.py`). Chuẩn hoá `_hist`/`_affine` là ORACLE (có dùng GT), chỉ để tách lỗi tông khỏi lỗi cấu trúc.", "",
     "## 03_examples", "",
     "`rgb_stretch.png` chỉ để xem: nhân mỗi ảnh với 255/p99 (p99 tính trên mọi giá trị R, G, B của ảnh đó), rồi clip. Ảnh này không đưa vào model nào. "
     "`rgb_enh` là đầu vào thật của các run `_enh` (CLAHE + auto-gamma, `05_kit/enhance_input.py`). Các file khác là bản copy nguyên gốc.", "",
     "| Thư mục | Cột đủ | Nguồn (kích thước gốc) |", "|---|---|---|", *ex_rows, "",
     "## Mục bị thiếu", ""]
L += [f"- {m}" for m in missing] if missing else ["Không thiếu mục nào: mọi stem trong 03_examples có đủ cột, mọi file nguồn được yêu cầu đều tồn tại."]
L += ["", "Lưu ý: `04_claude_figures/pid_panel.jpg` là JPEG, được copy nguyên trạng theo yêu cầu \"copy toàn bộ\"."]
(DST / "00_README.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# zip + verify
disk = sorted(p for p in DST.rglob("*") if p.is_file())
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for p in disk:
        z.write(p, (Path(DST.name) / p.relative_to(DST)).as_posix())
with zipfile.ZipFile(ZIP) as z:
    bad = z.testzip(); names = [n for n in z.namelist() if not n.endswith("/")]
    assert bad is None, bad
    assert len(names) == len(disk), (len(names), len(disk))
    assert all("\\" not in n for n in names)
    assert sum(i.file_size for i in z.infolist()) == sum(p.stat().st_size for p in disk)
print(f"ZIP {ZIP}  {ZIP.stat().st_size/1e6:.2f} MB  | files on disk {len(disk)} = files in zip {len(names)} | testzip OK")
print("MISSING:", missing or "none")
print(f"\n{DST.name}/")
for top in sorted(DST.iterdir()):
    if top.is_file(): print(f"  {top.name}"); continue
    subs = sorted(top.iterdir())
    print(f"  {top.name}/  ({n_in(top.name)} file)")
    for s in subs:
        print(f"    {s.name}{'/' if s.is_dir() else ''}" + (f"  ({sum(1 for q in s.rglob('*') if q.is_file())} file)" if s.is_dir() else ""))
