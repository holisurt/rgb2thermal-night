"""CP5 Pha V.5 figure: F_qual one LLVIP-N row (RGB, GT, TG, B, R2, E8 κ=3), seed 42, image drawn at random (seed 0) among images with
>= 1 hot person (same rule and style as cp3_final.f_qual) -> P4/P9/figs/F_qual_llvip.png (300 dpi) + .pdf"""
import json, random, sys
import numpy as np
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"W:\RGB2Thermal\P4\P9\tools")
import cp5_eval as CE   # noqa: E402
import cp3_final as CF  # noqa: E402
import fusion_rules as F   # noqa: E402
import e8_cp3 as E8        # noqa: E402
import eval_adapter as EA  # noqa: E402
from struct_eval import load_gray   # noqa: E402
from cp5_common import P9   # noqa: E402

plt = CF._plt()
D = CE.E.Domain("llvipN"); tgd, bd = CE.C3.C2.tg_dir("llvipN", 42, False), CE.E.b_dir("llvipN", 42)
cand = [s for s in sorted(D.names) if (tgd / f"{s}.png").exists() and (bd / f"{s}.png").exists()
        and any(o["cls"] == "person" and EA.objz(D.item(s)["ge"], o["core"], o["ring"]) > 0.25 for o in D.item(s)["objs"])]
s = random.Random(0).choice(cand)
it = D.item(s); g = it["g"].astype(np.float64)
tg = load_gray(tgd / f"{s}.png", 256).astype(np.float64); b = load_gray(bd / f"{s}.png", 256).astype(np.float64)
bp = F.tone_match(b, tg); r2 = F.to_u8(0.5 * tg + 0.5 * bp); e8 = F.to_u8(E8.e8(tg, bp, 3.0)[0])
lo, hi = np.percentile(g, [1, 99])
cols = ["RGB", "GT (thermal)", "TG (style LLVIP)", "B (TherA-B)", "R2", "E8, κ=3 (expl.)"]
fig, axs = plt.subplots(1, 6, figsize=(1.75 * 6, 2.25))
for j, im in enumerate([it["rgb256"], g, tg, b, r2, e8]):
    ax = axs[j]; ax.grid(False)
    ax.imshow(im) if j == 0 else ax.imshow(im, cmap="gray", vmin=lo, vmax=hi)
    ax.set_xticks([]); ax.set_yticks([]); [sp.set_visible(False) for sp in ax.spines.values()]
    ax.set_title(cols[j], fontsize=8.5, color=CF.INK)
axs[0].set_ylabel("LLVIP-N (V2)", fontsize=8.5, color=CF.INK)
fig.text(0.01, 0.01, f"Seed 42; image {s} drawn at random (seed 0) among {len(cand)} images with ≥ 1 hot person. Thermal panels share the GT p1–p99 range. "
         "TG has seen LLVIP in training (in-distribution for TG).", fontsize=6.5, color=CF.INK2)
fig.tight_layout(rect=(0, 0.06, 1, 1))
(P9 / "figs").mkdir(parents=True, exist_ok=True)
fig.savefig(P9 / "figs" / "F_qual_llvip.png", dpi=300); fig.savefig(P9 / "figs" / "F_qual_llvip.pdf")
(P9 / "figs" / "F_qual_llvip_pick.json").write_text(json.dumps({"name": s, "n_candidates": len(cand)}), encoding="utf-8")
print("F_qual_llvip", s, len(cand))
