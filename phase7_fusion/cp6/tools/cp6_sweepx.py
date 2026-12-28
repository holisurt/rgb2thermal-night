"""CP6b: the same TAB_a<a> sweep as cp6_eval.py for seeds 44..51 (cp6_eval imported, NOT modified). Tags without all sources are skipped.
  python cp6_sweepx.py --part i/4 --until 2026-12-24T06:00:00     -> P4/P10/eval/<tag>/sweep_s<seed>_p<i>/"""
import argparse, sys, time
sys.path.insert(0, r"W:\RGB2Thermal\P4\P10\tools")
import cp6_eval as M

SEEDS = tuple(range(44, 52))


def run(part, until):
    """cp6_eval.run with cmd 'sweep' and seeds 44..51"""
    i, n = (int(x) for x in part.split("/"))
    t0, done = time.time(), 0
    for seed in SEEDS:
        for tag in M.TAGS:
            dom, td, bd = M.dirs(tag, seed); D = M.E.Domain(dom)
            if not all((td / f"{s}.png").exists() and (bd / f"{s}.png").exists() for s in D.names):
                if i == 0:
                    print("SKIP incomplete source:", tag, seed, flush=True)
                continue
            W = M.E.Writer(M.OUT / tag / f"sweep_s{seed}_p{i}")
            for s in D.names[i::n]:
                if until and time.strftime("%Y-%m-%dT%H:%M:%S") >= until:
                    print("STOP at deadline:", tag, seed, s, flush=True); return
                t, b = M.pair(td, bd, s)
                todo = {f"TAB_a{a}": M.F.to_u8(M.f_tab(t, b, a)) for a in M.ALPHAS if (f"TAB_a{a}", s) not in W.done}
                if todo:
                    M.E.eval_set(D, W, seed, s, todo, set(todo)); done += len(todo)
            print(time.strftime("%H:%M:%S"), tag, seed, part, "rows", done, f"{(time.time() - t0) / max(done, 1):.2f} s/row", flush=True)
    print("DONE sweepx", part, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--part", required=True); ap.add_argument("--until", default="")
    a = ap.parse_args(); run(a.part, a.until)
