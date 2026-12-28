"""CP3 C1 (D29): rule E8 "gated recovery" (new file; fusion_rules.py imported, NOT modified).
Start from R2 = 0.5 TG + 0.5 B' (B' = tone_match(B, TG), D20). Blobs of each source S in {TG, B'} with the D24 fusion-time rule
fusion_rules.hot_blobs_rule (EVAL-v1 threshold, p98.5 fallback). A blob of S is SINGLE-SOURCE when its 3-px dilation (ellipse
7x7, as cp2_mech C1) touches no 3-px-dilated blob of the other source. For a single-source blob with median z_S >= kappa
(z_S = fusion_rules.zloc, the D24 local z, sigma 8) S is pasted at full strength:
  m_S = softmask(union of the qualifying single-source blobs of S)   (fusion_rules.softmask: dilate 7x7 -> Gaussian 2 -> clip)
  where m_TG > 0 and m_B > 0 at the same pixel both are set to 0 (overlap -> keep R2); then m_TG + m_B <= 1 everywhere
  F = m_B * B' + m_TG * TG + (1 - m_B - m_TG) * R2
kappa = inf -> no blob qualifies -> F == R2 exactly (unit test: bit-identical after to_u8)."""
import sys
import numpy as np
import cv2
sys.path.insert(0, r"W:\RGB2Thermal\P4\P7\tools")
import fusion_rules as F

K3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
GRID = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0]


def dil(m):
    return cv2.dilate(m.astype(np.uint8), K3) > 0


def singles(tg, bp):
    """-> (list of (mask, median z_TG) for single-source TG blobs, same for B')"""
    tg = np.asarray(tg, np.float64); bp = np.asarray(bp, np.float64)
    bt, bb = F.hot_blobs_rule(tg), F.hot_blobs_rule(bp)
    dt, db = [dil(b) for b in bt], [dil(b) for b in bb]
    zt, zb = F.zloc(tg), F.zloc(bp)
    st = [(b, float(np.median(zt[b]))) for b, d in zip(bt, dt) if not any((d & e).any() for e in db)]
    sb = [(b, float(np.median(zb[b]))) for b, d in zip(bb, db) if not any((d & e).any() for e in dt)]
    return st, sb


def masks(shape, st, sb, kappa):
    wt = np.zeros(shape, np.float64); wb = np.zeros(shape, np.float64)
    for b, med in st:
        if med >= kappa:
            wt[b] = 1.0
    for b, med in sb:
        if med >= kappa:
            wb[b] = 1.0
    mt = F.softmask(wt) if wt.any() else wt
    mb = F.softmask(wb) if wb.any() else wb
    ov = (mt > 0) & (mb > 0)
    mt[ov] = 0.0; mb[ov] = 0.0
    return mt, mb


def e8(tg, bp, kappa, pre=None):
    """tg, bp float arrays (256x256). pre = singles(tg, bp) to reuse across kappas. -> (F float, mt, mb)"""
    tg = np.asarray(tg, np.float64); bp = np.asarray(bp, np.float64)
    r2 = 0.5 * tg + 0.5 * bp
    st, sb = pre if pre is not None else singles(tg, bp)
    mt, mb = masks(tg.shape, st, sb, kappa)
    return mb * bp + mt * tg + (1.0 - mb - mt) * r2, mt, mb


def selftest():
    """kappa = inf -> bit-identical to R2; overlap -> R2; kappa 0 pastes every single-source blob; masks sum <= 1."""
    from struct_eval import load_gray
    from pathlib import Path
    R = Path(r"W:\RGB2Thermal\P4")
    names = ["00008N", "00012N", "00020N"]
    res = {}
    for s in names:
        tg = load_gray(R / "runs" / "thermalgen_L2e20_msrsN_s42" / f"{s}.png", 256).astype(np.float64)
        b = load_gray(R / "P5" / "runs" / "thera_vlm4b_night_darkinit_night152_s42" / f"{s}.png", 256).astype(np.float64)
        bp = F.tone_match(b, tg); r2 = F.to_u8(0.5 * tg + 0.5 * bp)
        f_inf, mt, mb = e8(tg, bp, float("inf"))
        res[f"{s}_inf_bitidentical"] = bool(np.array_equal(F.to_u8(f_inf), r2))
        pre = singles(tg, bp)
        f0, mt0, mb0 = e8(tg, bp, 0.0, pre)
        res[f"{s}_k0_sum_le_1"] = bool((mt0 + mb0 <= 1 + 1e-12).all())
        res[f"{s}_k0_no_overlap"] = bool(not ((mt0 > 0) & (mb0 > 0)).any())
        res[f"{s}_n_single_tg_b"] = (len(pre[0]), len(pre[1]))
        # pasted region equals the source exactly where the mask is 1
        full_t = mt0 >= 1 - 1e-12
        res[f"{s}_k0_full_mask_equals_TG"] = bool(np.allclose(f0[full_t], tg[full_t])) if full_t.any() else "no full-mask pixel"
    # synthetic overlap: identical blob in both sources -> matched, not single -> F = R2
    z = np.full((256, 256), 50.0); z[100:110, 100:110] = 250
    st, sb = singles(z, z)
    res["synthetic_shared_blob_not_single"] = (len(st) == 0 and len(sb) == 0)
    t2 = np.full((256, 256), 50.0); t2[20:30, 20:30] = 250; b2 = np.full((256, 256), 50.0); b2[200:210, 200:210] = 250
    t2 += np.random.default_rng(0).normal(0, 1, t2.shape); b2 += np.random.default_rng(1).normal(0, 1, b2.shape)
    f2, mt2, mb2 = e8(t2, b2, 0.5)
    r22 = 0.5 * t2 + 0.5 * b2   # centre of each single blob: F within 1% of the source, R2 is 50% away
    res["synthetic_single_pasted"] = bool(abs(f2[25, 25] - t2[25, 25]) < 0.01 * abs(t2[25, 25] - r22[25, 25]) and
                                          abs(f2[205, 205] - b2[205, 205]) < 0.01 * abs(b2[205, 205] - r22[205, 205]))
    res["synthetic_mask_centre"] = (float(mt2[25, 25]), float(mb2[205, 205]))
    res["all_pass"] = all(v is True for k, v in res.items() if k.endswith(("bitidentical", "sum_le_1", "no_overlap", "not_single", "pasted")))
    return res


if __name__ == "__main__":
    import json
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, r"W:\RGB2Thermal\P4\thera_pid_kit")
    r = selftest(); print(json.dumps(r, indent=1))
    from pathlib import Path
    Path(r"W:\RGB2Thermal\P4\P7\tests_e8_cp3.json").write_text(json.dumps(r, indent=1), encoding="utf-8")
