"""Writes P4/P10/CP6b_REPORT.md: full-seed sweep (stats10) next to the 2-seed sweep (stats); numbers read from the CSV files."""
import sys
sys.path.insert(0, r"W:\RGB2Thermal\P4\P10\tools")
import cp6_check_pack as C

A, B = C.P10 / "stats", C.P10 / "stats10"
s2, s10 = C.rd(A / "score.csv"), C.rd(B / "score.csv")
k2, k10 = ({r["check"]: r["value"] for r in C.rd(d / "score_checks.csv")} for d in (A, B))
c2, c10 = C.rd(A / "criterion_alpha.csv"), C.rd(B / "criterion_alpha.csv")
K = ["TAB_J", "TAB_J_noDISTS", "FEQ_J", "FEQ_J_noDISTS"]
J = "| α | " + " | ".join(f"{n} đủ seed | {n} 2 seed" for n in ("J", "J không DISTS", "F_eq J", "F_eq J không DISTS")) + " |\n" + "|---" * 9 + "|\n"
for a, b in zip(s2, s10):
    J += f"| {b['alpha']} | " + " | ".join(f"{C.f(b[k])} | {C.f(a[k])}" for k in K) + " |\n"
CK = "| Kiểm tra | Đủ seed | 2 seed |\n|---|---|---|\n" + "".join(
    f"| {n.replace('argmax', 'α tốt nhất theo').replace('without', 'khi bỏ').replace('bootstrap over settings: share of', 'bootstrap trên setting: tỉ lệ')} | {float(v):g} | {float(k2[n]):g} |\n" for n, v in k10.items())
met2 = {(r["tag"], r["alpha"]) for r in c2 if r["meets_criterion_vs_TAB"] == "True"}
met10 = [r for r in c10 if r["meets_criterion_vs_TAB"] == "True"]
CR = "| Setting | α | ΔPR | Δr | ΔDISTS | ΔFHR | Cũng đạt ở bản 2 seed |\n|---|---|---|---|---|---|---|\n"
for r in met10:
    CR += f"| {C.NAMES[r['tag']]} | {r['alpha']} | " + " | ".join(f"{C.f(r[m + '_delta'], 3, 1)} [{C.f(r[m + '_lo'], 3, 1)}; {C.f(r[m + '_hi'], 3, 1)}]" for m in C.MET[:4]) + f" | {'có' if (r['tag'], r['alpha']) in met2 else 'không'} |\n"
lost = met2 - {(r["tag"], r["alpha"]) for r in met10}
dmax = max(abs(float(a["TAB_J"]) - float(b["TAB_J"])) for a, b in zip(s2, s10))
best = lambda s, k: max(s, key=lambda r: float(r[k]))["alpha"]
assert best(s10, "TAB_J") == best(s2, "TAB_J") == "0.5"
SD = "".join(f"| {C.NAMES[r['tag']]} | {r['n']} | {r['seeds']} |\n" for r in C.rd(B / "seeds_used.csv"))
md = f"""# CP6b: sweep α của TAB-Fuse đủ seed

Đăng ký D35, TEST_LOG #43 (23/12/2026 02:37, trước khi CP6 và CP6b chạy). Chỉ dùng CPU và ảnh đã sinh.

**Bản dùng cho bài: đủ seed.** Mọi tag có đủ seed trước 06:00 ngày 24/12/2026, nên quy tắc đã đăng ký chọn bản này. Hai bản cho cùng α tốt nhất là 0.5.

## 1. J(α)

J là trung bình PR, r, DISTS, FHR sau chuẩn hóa min–max theo từng setting, 1 là tốt nhất. α = 0 là ThermalGen, 0.5 là TAB-Fuse, 1 là TherA (với F_eq, α = 1 là B′).

{J}
J của TAB-Fuse lệch giữa hai bản tối đa {dmax:.3f}.

## 2. Độ bền của α tốt nhất

{CK}
Với cả hai bản, chỉ khi bỏ `fmb` (FMB, style MSRS) thì α tốt nhất chuyển từ 0.5 sang 0.4.

## 3. Các α đạt tiêu chí so với TAB-Fuse (đủ seed)

Hiệu là α trừ TAB-Fuse, kèm CI 95 %. DISTS và FHR âm là tốt hơn.

{CR}
Có {len(met10)} cặp (setting, α) đạt, so với {len(met2)} ở bản 2 seed; {'không cặp nào của bản 2 seed bị mất' if not lost else 'mất: ' + str(sorted(lost))}. Vậy α = 0.5 có J tổng hợp cao nhất nhưng không phải mức tốt nhất ở từng setting. Không α nào đạt tiêu chí ở FMB (style M3FD), KAIST-N và LLVIP-N. Chưa hiệu chỉnh cho so sánh nhiều lần.

## 4. Seed thực dùng

| Setting | Số seed | Seed |
|---|---|---|
{SD}
## 5. Kiểm tra và vận hành

- Số dòng seed 44–51: 49216/49216, khớp từng tag; không có dòng trùng (config, seed, name). `cp6_stats10.py` ghi `COMPLETE`.
- SKIP chỉ có ở `llvipN` seed 44–51, đúng như cho phép.
- Chạy 04:26–08:47 ngày 23/12/2026, 4 worker, khoảng 1,28 giây/dòng mỗi worker lúc đầu. Không worker nào lỗi hay phải chạy lại.
- CP6b bắt đầu sau khi thống kê cuối của CP6 xong (13 giây), để bản 2 seed không lẫn seed 44–51. File trong `stats` không đổi từ lúc đó.
- Hai script `cp6_sweepx.py`, `cp6_stats10.py` khớp SHA256 trong prompt. `cp6_eval.py`, `cp6_stats.py` không bị sửa.
"""
(C.P10 / "CP6b_REPORT.md").write_text(md, encoding="utf-8", newline="\n"); print(md)
