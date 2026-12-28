"""CP1 Phase C unit tests for fusion_rules.py (prompt §6) -> P4/P7/tests_rules.md. Any failure -> exit 1."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools"); sys.path.insert(0, r"W:\RGB2Thermal\P4\thera_pid_kit")
import fusion_rules as F
from struct_eval import load_gray
from cp1_common import ROOT, now, state_update

CLEAN = sorted(json.loads((ROOT / "P4" / "P6" / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))["keep"])
TGD = ROOT / "P4" / "runs" / "thermalgen_L2e20_msrsN_s42"; BD = ROOT / "P4" / "P5" / "runs" / "thera_vlm4b_night_darkinit_night152_s42"
R2D = ROOT / "P4" / "P5" / "fusion_region" / "img" / "R2-B"; RGBD = ROOT / "P4" / "C1" / "msrs" / "rgb_all"
res = []


def rec(name, ok, detail):
    res.append((name, bool(ok), detail)); print(name, "PASS" if ok else "FAIL", detail, flush=True)


n_eq = n0 = n1 = 0
for s in CLEAN:
    tg = load_gray(TGD / f"{s}.png", 256); b = load_gray(BD / f"{s}.png", 256)
    tgf, bf = tg.astype(np.float64), b.astype(np.float64); bp = F.tone_match(bf, tgf)
    n_eq += int(np.array_equal(F.to_u8(F.e1(tgf, bp, 0.5)), np.asarray(Image.open(R2D / f"{s}.png").convert("L"))))
    n0 += int(np.array_equal(F.to_u8(F.e1(tgf, bp, 0.0)), tg)); n1 += int(np.array_equal(F.to_u8(F.e1(tgf, bp, 1.0)), F.to_u8(bp)))
rec("E1 α=0 → TG (bit)", n0 == 98, f"{n0}/98")
rec("E1 α=1 → B′ (bit)", n1 == 98, f"{n1}/98")
rec("E1 α=0,5 → R2-B của D20 (bit, fusion_region/img/R2-B)", n_eq == 98, f"{n_eq}/98")

d2 = d4 = 0.0; ok6 = ok6c = True
for s in CLEAN[:10]:
    tg = load_gray(TGD / f"{s}.png", 256).astype(np.float64); b = load_gray(BD / f"{s}.png", 256).astype(np.float64)
    bp = F.tone_match(b, tg); r2 = 0.5 * tg + 0.5 * bp
    rgb_white = np.full((256, 256, 3), 255, np.uint8)            # L covers everything -> every blob removed -> empty mask
    for base in (tg, r2):
        for v in ("b", "c"):
            out, m = F.e2(tg, b, bp, rgb_white, v, base)
            d2 = max(d2, float(np.abs(out - base).max()), float(m.max()))
        out4, _ = F.e4(tg, b, bp, rgb_white, base)               # m = 0
        d4 = max(d4, float(np.abs(F.to_u8(out4).astype(int) - F.to_u8(base).astype(int)).max()))
    rgb_dark = np.asarray(Image.open(RGBD / f"{s}.png").convert("RGB").crop((80, 0, 560, 480)).resize((256, 256), Image.BICUBIC))
    rgb_dark = np.minimum(rgb_dark, 200).astype(np.uint8)        # no pixel >= 245 -> lamp filter must change nothing
    W = np.zeros(tg.shape)
    for blob in F.hot_blobs_rule(b):
        W = np.maximum(W, blob * 1.0)
    ok6 &= np.array_equal(F.e2_mask(tg, b, bp, rgb_dark, "b"), F.softmask(W))
    ok6c &= np.array_equal(F.e2_mask(tg, b, bp, rgb_dark, "c"), F.e2_mask(tg, b, bp, rgb_dark, "a"))
rec("E2 mặt nạ rỗng → đúng nền (TG và R2; biến thể b, c)", d2 == 0.0, f"max|F−nền| = {d2}")
rec("E4 m = 0 → nền (≤ 1 mức xám sau to_u8)", d4 <= 1, f"max diff = {d4}")
rec("Bộ lọc đèn: RGB không có pixel ≥ 245 → E2b = mọi blob giữ nguyên", ok6, "10 ảnh, so bit")
rec("Bộ lọc đèn: RGB không có pixel ≥ 245 → E2c = E2a", ok6c, "10 ảnh, so bit")

rng = np.random.default_rng(0)
tgs = [rng.normal(60, 10, (256, 256)) for _ in range(4)]; bps = [t + 7.0 for t in tgs]   # identical per-pixel variance
e5, r2k, w = F.e5(tgs, bps)
rec("E5 phương sai bằng nhau → R2-K", float(np.abs(e5 - r2k).max()) < 1e-3 and abs(float(w.mean()) - 0.5) < 1e-6,
    f"max|E5−R2-K| = {float(np.abs(e5 - r2k).max()):.2e}, mean w = {float(w.mean()):.6f}")

tg = load_gray(TGD / f"{CLEAN[0]}.png", 256).astype(np.float64)
w, sb, st = F.e3_weight_raw(tg, tg.copy(), 1)
pos = sb > 1e-3
rec("E3 S_B = S_TG → w = 0,5 (trên pixel S > 0; S = 0 cho w = 0 do +1e-6)", float(np.abs(w[pos] - 0.5).max()) < 1e-3,
    f"max|w−0,5| = {float(np.abs(w[pos] - 0.5).max()):.2e} trên {int(pos.sum())} px")

L = [f"# tests_rules.md: unit test fusion_rules.py ({now()})", "", "| test | kết quả | chi tiết |", "|---|---|---|"]
L += [f"| {n} | {'ĐẠT' if ok else '**TRƯỢT**'} | {d} |" for n, ok, d in res]
allok = all(ok for _, ok, _ in res)
L += ["", f"Tổng: {'ĐẠT tất cả' if allok else 'CÓ TEST TRƯỢT'} ({sum(ok for _, ok, _ in res)}/{len(res)})."]
(ROOT / "P4" / "P7" / "tests_rules.md").write_text("\n".join(L) + "\n", encoding="utf-8")
state_update(phase="C", step="C tests", done="C-tests" if allok else None, note=f"tests_rules all_ok={allok}")
sys.exit(0 if allok else 1)
