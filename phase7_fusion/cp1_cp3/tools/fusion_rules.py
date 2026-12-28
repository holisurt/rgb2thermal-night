"""CP1 Phase C (D24): fusion rules E1-E7 (new module). Everything at 256 px, float64; outputs through to_u8 (D20).
Inputs per image: tg, b (gray uint8/float 256x256 loaded with struct_eval.load_gray), rgb (256x256x3 uint8, same crop).
B' = tone_match(B, TG) exactly as D20 (fusion_region.tone_match). No parameter is chosen on any test domain (D24).

Notation (D24):
  z_X = (X - G*X) / (sqrt(G*X^2 - (G*X)^2) + 1), G = Gaussian sigma 8 px (scipy gaussian_filter, mode reflect)
  hot_blobs_rule(X): EVAL-v1 rule (>= max(p98.5, mu + 3 sd), >= 15 px), but if mu + 3 sd >= 255 the threshold is p98.5
  L = dilate(5 px) of {max RGB channel >= 245}  (ellipse 11x11)
  softmask(K) = dilate ellipse 7x7 (grey dilation of the weight map) -> Gaussian sigma 2 -> clip [0, 1]
"""
import sys
from pathlib import Path
import numpy as np
import cv2
from scipy import ndimage as ndi
from scipy.ndimage import gaussian_filter

sys.path.insert(0, r"W:\RGB2Thermal\P4\thera_pid_kit")
from fusion_region import tone_match, to_u8  # noqa: E402  (D20 definitions, not re-implemented)

SIG_Z = 8.0
K7 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
K11 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))


def zloc(x, s=SIG_Z):
    x = np.asarray(x, np.float64)
    m = gaussian_filter(x, s); v = np.maximum(gaussian_filter(x * x, s) - m * m, 0)
    return (x - m) / (np.sqrt(v) + 1.0)


def hot_blobs_rule(x):
    x = np.asarray(x, np.float64)
    t3 = x.mean() + 3 * x.std(); p = np.percentile(x, 98.5)
    thr = p if t3 >= 255 else max(p, t3)
    lab, n = ndi.label(x >= thr)
    return [lab == k for k in range(1, n + 1) if (lab == k).sum() >= 15]


def lamp_mask(rgb):
    hard = (np.asarray(rgb).max(axis=2) >= 245).astype(np.uint8)
    return cv2.dilate(hard, K11) > 0


def softmask(weight_map):
    w = cv2.dilate(np.asarray(weight_map, np.float64), K7)   # grey dilation (= binary dilation for a 0/1 map)
    return np.clip(gaussian_filter(w, 2.0), 0, 1)


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


# ---------------------------------------------------------------- rules
def e1(tg, bp, alpha):
    return (1 - alpha) * tg + alpha * bp


def e2_mask(tg, b, bp, rgb, variant, L=None, return_info=False):
    """variant 'a' (agreement, weighted), 'b' (lamp filter), 'c' (= a + b). Blobs from B (raw; relative threshold)."""
    L = lamp_mask(rgb) if L is None else L
    ztg = zloc(tg)
    W = np.zeros(tg.shape, np.float64); info = []
    for blob in hot_blobs_rule(b):
        keep, s = True, 1.0
        if variant in ("a", "c"):
            med = float(np.median(ztg[blob]))
            keep = med > 0; s = float(sigmoid(med / 0.25))
        if keep and variant in ("b", "c"):
            if (blob & L).sum() >= 0.2 * blob.sum():
                keep = False
        info.append((int(blob.sum()), keep, s))
        if keep:
            W = np.maximum(W, s * blob)
    m = softmask(W)
    return (m, info) if return_info else m


def e2(tg, b, bp, rgb, variant, base, L=None):
    m = e2_mask(tg, b, bp, rgb, variant, L)
    return m * bp + (1 - m) * base, m


def e3_weight_raw(tg, bp, p=1):
    sb, st = np.maximum(0, zloc(bp)), np.maximum(0, zloc(tg))
    if p == "inf":
        return (sb > st).astype(np.float64), sb, st
    return sb ** p / (sb ** p + st ** p + 1e-6), sb, st


def e3(tg, bp, rgb, p=1, L=None):
    L = lamp_mask(rgb) if L is None else L
    w, _, _ = e3_weight_raw(tg, bp, p)
    w = gaussian_filter(w, 2.0); w[L] = 0.0
    return w * bp + (1 - w) * tg, w


def lap_blend(a, g, m, levels=4):
    """Burt & Adelson 1983: Laplacian pyramids of a (foreground B') and g (background), Gaussian pyramid of m."""
    ga, gg, gm = [a.astype(np.float64)], [g.astype(np.float64)], [m.astype(np.float64)]
    for _ in range(levels - 1):
        ga.append(cv2.pyrDown(ga[-1])); gg.append(cv2.pyrDown(gg[-1])); gm.append(cv2.pyrDown(gm[-1]))
    out = None
    for k in range(levels - 1, -1, -1):
        if k == levels - 1:
            la, lg = ga[k], gg[k]
        else:
            sz = (ga[k].shape[1], ga[k].shape[0])
            la = ga[k] - cv2.pyrUp(ga[k + 1], dstsize=sz); lg = gg[k] - cv2.pyrUp(gg[k + 1], dstsize=sz)
        blend = gm[k] * la + (1 - gm[k]) * lg
        out = blend if out is None else cv2.pyrUp(out, dstsize=(blend.shape[1], blend.shape[0])) + blend
    return out


def e4(tg, b, bp, rgb, base, L=None, m=None):
    m = e2_mask(tg, b, bp, rgb, "c", L) if m is None else m
    return lap_blend(bp, base, m), m


def e5(tgs, bps):
    """tgs, bps: lists (K seeds) of TG_k and B'_k (B'_k tone-matched to TG_k). Returns (E5, R2-K, w)."""
    T = np.stack(tgs).astype(np.float64); B = np.stack(bps).astype(np.float64)
    mt, mb = T.mean(0), B.mean(0); vt, vb = T.var(0, ddof=1), B.var(0, ddof=1)
    w = gaussian_filter(vt / (vt + vb + 1e-6), 2.0)
    return w * mb + (1 - w) * mt, 0.5 * mt + 0.5 * mb, w


def ens(xs):
    return np.mean(np.stack(xs).astype(np.float64), 0)


# ---------------------------------------------------------------- one image: every per-seed rule config
RULES_SEED = (["TG", "B", "Bp"] + [f"E1_a{a:.1f}" for a in np.round(np.arange(0.1, 1.0, 0.1), 1)] +
              [f"E2{v}-{g}" for v in "abc" for g in ("TG", "R2")] + ["E3_p1", "E3_pinf", "E4-TG", "E4-R2"])


def all_rules(tg_u8, b_u8, rgb_u8):
    """-> dict name -> uint8 image (TG and B returned unchanged), plus dict of masks for montage."""
    tg = tg_u8.astype(np.float64); b = b_u8.astype(np.float64)
    bp = tone_match(b, tg); L = lamp_mask(rgb_u8)
    r2 = 0.5 * tg + 0.5 * bp
    out = {"TG": tg_u8, "B": b_u8, "Bp": to_u8(bp)}
    for a in np.round(np.arange(0.1, 1.0, 0.1), 1):
        out[f"E1_a{a:.1f}"] = to_u8(e1(tg, bp, a))
    masks = {}
    for v in "abc":
        m = e2_mask(tg, b, bp, rgb_u8, v, L)
        masks[f"E2{v}"] = m
        out[f"E2{v}-TG"] = to_u8(m * bp + (1 - m) * tg); out[f"E2{v}-R2"] = to_u8(m * bp + (1 - m) * r2)
    out["E3_p1"] = to_u8(e3(tg, bp, rgb_u8, 1, L)[0]); out["E3_pinf"] = to_u8(e3(tg, bp, rgb_u8, "inf", L)[0])
    out["E4-TG"] = to_u8(lap_blend(bp, tg, masks["E2c"])); out["E4-R2"] = to_u8(lap_blend(bp, r2, masks["E2c"]))
    out["R2"] = out["E1_a0.5"]
    return out, masks, L
