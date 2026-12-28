"""CP0+ A4 (read-only): MSRS split counts, night152 / clean98 rebuild, dev sets, z-bar source. -> audit\\a4_splits.json + .md"""
import json, re
from pathlib import Path

MS = Path(r"W:\RGB2Thermal\ThermalGen\datasets_raw\MSRS")
C1 = Path(r"W:\RGB2Thermal\P4\C1\msrs"); P5C1 = Path(r"W:\RGB2Thermal\P4\P5\C1"); P6 = Path(r"W:\RGB2Thermal\P4\P6")
OUT = Path(r"W:\RGB2Thermal\audit")
R = {}
def stems(d): return sorted(p.stem for p in Path(d).iterdir() if p.suffix.lower() in (".png", ".jpg"))
def fr(s): return int(re.match(r"(\d+)", s).group(1))

tr, te = stems(MS / "train" / "vi"), stems(MS / "test" / "vi")
R["msrs_counts"] = {"train": len(tr), "train_D": sum(s.endswith("D") for s in tr), "train_N": sum(s.endswith("N") for s in tr),
                    "test": len(te), "test_D": sum(s.endswith("D") for s in te), "test_N": sum(s.endswith("N") for s in te),
                    "detection_vi": len(stems(MS / "detection" / "vi"))}
man = sorted(Path(it["name"]).stem for it in json.loads((C1 / "manifest_night152.json").read_text(encoding="utf-8"))["items"])
testN = [s for s in te if s.endswith("N")]
n30 = stems(C1 / "rgb_night30")
R["night152"] = {"n_manifest": len(man), "n_test_N": len(testN), "manifest_subset_of_testN": set(man) <= set(testN),
                 "testN_not_in_manifest": sorted(set(testN) - set(man)),
                 "testN_minus_manifest_equals_C1_rgb_night30": sorted(set(testN) - set(man)) == n30,
                 "rgb_night152_dir_equals_manifest": stems(C1 / "rgb_night152") == man}
cj = json.loads((P6 / "night152_clean" / "night152_clean.json").read_text(encoding="utf-8"))
keep = sorted(cj["keep"])
# (a) documented rule: best-SSIM MSRS-train match within +-3 frame numbers -> drop
nd = {}
for line in (P6 / "cpu" / "neardup" / "neardup.csv").read_text(encoding="utf-8").splitlines()[1:]:
    t, _, _, _, best = line.split(",")
    nd[t] = best.split("/")[-1]
keep_a = sorted(s for s in man if abs(fr(s) - fr(nd[s])) > 3)
# (b) pure file-name rule: any MSRS-train file (D or N) within +-3 frame numbers -> drop
trf = [fr(s) for s in tr]; trfN = [fr(s) for s in tr if s.endswith("N")]
keep_b = sorted(s for s in man if all(abs(fr(s) - f) > 3 for f in trf))
keep_bN = sorted(s for s in man if all(abs(fr(s) - f) > 3 for f in trfN))
R["clean98"] = {"json_n_keep": len(keep), "json_rule": cj.get("rule"), "subset_of_night152": set(keep) <= set(man),
                "rule_a_bestSSIM_match_pm3": {"n": len(keep_a), "identical_to_json": keep_a == keep,
                                              "only_rule": sorted(set(keep_a) - set(keep)), "only_json": sorted(set(keep) - set(keep_a))},
                "rule_b_any_train_frame_pm3": {"n": len(keep_b), "identical_to_json": keep_b == keep,
                                               "only_rule": sorted(set(keep_b) - set(keep))[:20], "only_json": sorted(set(keep) - set(keep_b))[:20]},
                "rule_b_any_train_NIGHT_frame_pm3": {"n": len(keep_bN), "identical_to_json": keep_bN == keep}}
# V04 dev sets
v30 = stems(P5C1 / "val30_night" / "rgb_all")
def near(a, pool, k=3): return sorted(s for s in a if any(abs(fr(s) - fr(p)) <= k and s != p for p in pool))
R["V04"] = {"C1_rgb_night30": {"n": len(n30), "in_MSRS_test": set(n30) <= set(te), "in_MSRS_train": len(set(n30) & set(tr)),
                               "exact_overlap_night152": len(set(n30) & set(man)), "within_pm3_frames_of_night152": len(near(n30, man)),
                               "within_pm3_frames_of_train": len(near(n30, tr)), "names": n30},
            "P5_C1_val30_night": {"n": len(v30), "in_MSRS_train": len(set(v30) & set(tr)), "in_MSRS_test": len(set(v30) & set(te)),
                                  "exact_overlap_night152": len(set(v30) & set(man)), "within_pm3_frames_of_night152": len(near(v30, man)),
                                  "names": v30},
            "P5_C1_train_night": {"n": len(stems(P5C1 / "train_night" / "rgb_all")),
                                  "overlap_val30": len(set(stems(P5C1 / "train_night" / "rgb_all")) & set(v30)),
                                  "all_in_MSRS_train": set(stems(P5C1 / "train_night" / "rgb_all")) <= set(tr)}}
try:
    import torch
    z = torch.load(r"W:\RGB2Thermal\P4\P5\core_sanity\overfit\train_night_latent_mean.pt", map_location="cpu")
    R["V05_zbar_file"] = {k: (v.tolist() if hasattr(v, "tolist") else v) for k, v in z.items()}
except Exception as e:  # noqa
    R["V05_zbar_file"] = {"error": repr(e)}
(OUT / "a4_splits.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
print(json.dumps({k: (v if k != "V04" else {kk: {x: y for x, y in vv.items() if x != "names"} for kk, vv in v.items()}) for k, v in R.items()}, indent=1))
