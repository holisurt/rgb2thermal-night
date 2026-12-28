"""Selection baselines for TAB-Fuse (Experiment 3, V14).

Question: with the same paired calibration images, how does the analytical rule, Eq. (7), compare with simply
measuring the candidates on the calibration images and keeping the best one?

Input : selection_inputs.csv, one row per setting x image x seed
        r_T, r_B, r_AVG, r_TAB  Pearson correlation of ThermalGen, TherA (night), (T+B)/2 and TAB-Fuse with the real image
                                (evaluation code of the project, 8-bit outputs)
        rho_stored              r(T,B) measured on the images; only for seeds whose outputs were stored (2 to 10)
        rho_fit                 r(T,B) recovered for every seed by least squares from the 9 measured fusions, Eq. (3)
        cluster                 scene/sequence cluster (MSRS: every image is its own unit)
Output: selection_baseline_results.csv, selection_baseline_summary.csv

Protocol: seeds are averaged per image; 2,000 random splits of whole clusters; calibration = half of the clusters, or
clusters drawn until at least N images are reached; every method sees the same splits. Selection uses calibration means
only; scores are means over the remaining clusters. Ties are broken in the order T, B, fused (none occurred).
Usage: python selection_baselines.py [--splits 2000]
"""
import argparse, numpy as np, pandas as pd
S = ['MSRS', 'FMB (M3FD)', 'FMB (MSRS)', 'M3FD', 'KAIST', 'LLVIP']
C = ['r_T', 'r_B', 'r_AVG', 'r_TAB']                      # common candidate pool
METHODS = {'A best single': [0, 1], 'B direct (T,B,TAB)': [0, 1, 3], 'C direct (T,B,AVG)': [0, 1, 2], 'D rule Eq.(7)': [0, 1, 3]}
FIXED = {'always T': 0, 'always B': 1, 'always AVG': 2, 'always TAB': 3}


def rule(rt, rb, rho):
    """Eq. (4) and Eq. (7). Returns 0 = T, 1 = B, 3 = TAB. Vectorised."""
    with np.errstate(divide='ignore', invalid='ignore'):
        a = np.clip((rb - rho * rt) / ((1 - rho) * (rt + rb)), 0, 1)
        ac = 1 / (2 + np.sqrt(2 * (1 + rho)))
    out = np.where(a <= ac, 0, np.where(a >= 1 - ac, 1, 3))
    bad = (rt + rb <= 0) | (rho >= 1)                     # outside the stated conditions: fall back to best single
    return np.where(bad, np.where(rb > rt, 1, 0), out), int(bad.sum())


def main(n, seed=0):
    d = pd.read_csv('selection_inputs.csv', dtype={'image': str, 'cluster': str})
    D = {}
    for s in S:
        p = d[d.setting == s].groupby('image', sort=True).agg(cluster=('cluster', 'first'), **{c: (c, 'mean') for c in C},
                                                             rho_stored=('rho_stored', 'mean'), rho_fit=('rho_fit', 'mean'))
        units = p.cluster.unique(); X = p[C + ['rho_stored', 'rho_fit']].to_numpy(); u = p.cluster.map({c: i for i, c in enumerate(units)}).to_numpy()
        G = np.zeros((len(units), X.shape[1])); np.add.at(G, u, X); D[s] = (G, np.bincount(u).astype(float))
    rows, per = [], {}
    rng = np.random.default_rng(seed)
    for mode in ('half', 20, 5, 10, 40):
        for s in S:
            G, k = D[s]; m = len(k); W = np.zeros((n, m), bool)
            for i in range(n):
                q = rng.permutation(m)
                W[i, q[:m // 2] if mode == 'half' else q[:np.searchsorted(np.cumsum(k[q]), mode) + 1]] = True
            nc = W @ k; cal = (W @ G) / nc[:, None]; ev = (~W @ G) / (~W @ k)[:, None]; E = ev[:, :4]; idx = np.arange(n)
            best = E.max(1)
            pick = {'A best single': cal[:, [0, 1]].argmax(1), 'B direct (T,B,TAB)': np.array([0, 1, 3])[cal[:, [0, 1, 3]].argmax(1)],
                    'C direct (T,B,AVG)': np.array([0, 1, 2])[cal[:, [0, 1, 2]].argmax(1)]}
            pick['D rule Eq.(7)'], bad = rule(cal[:, 0], cal[:, 1], cal[:, 4])
            pick['D rule, rho all seeds'], _ = rule(cal[:, 0], cal[:, 1], cal[:, 5])
            for f, j in FIXED.items(): pick[f] = np.full(n, j)
            for name, p in pick.items():
                pool = METHODS.get(name, [0, 1, 3] if name.startswith('D') else list(range(4))); r = E[idx, p]
                own = E[:, pool].max(1); per[mode, s, name] = (r, best - r, p)
                rows.append(dict(calibration=mode, setting=s, method=name, mean_cal_images=nc.mean(), clusters=m, heldout_r=r.mean(),
                                 heldout_r_p2_5=np.percentile(r, 2.5), heldout_r_p97_5=np.percentile(r, 97.5), own_pool='+'.join(C[j][2:] for j in pool),
                                 accuracy_own_pool=100 * (r >= own).mean(), regret_own_pool=(own - r).mean(), regret_common_oracle=(best - r).mean(),
                                 share_T=(p == 0).mean(), share_B=(p == 1).mean(), share_AVG=(p == 2).mean(), share_TAB=(p == 3).mean(), out_of_domain=bad if name.startswith('D') else 0))
            rows.append(dict(calibration=mode, setting=s, method='agreement rule = direct B', accuracy_own_pool=100 * (pick['D rule Eq.(7)'] == pick['B direct (T,B,TAB)']).mean()))
    R = pd.DataFrame(rows); R.to_csv('selection_baseline_results.csv', index=False, float_format='%.5f')
    w = {'FMB (M3FD)': .125, 'FMB (MSRS)': .125, 'M3FD': .25, 'KAIST': .25, 'LLVIP': .25}; out = []
    for mode in ('half', 20, 5, 10, 40):
        M = {}
        for name in list(METHODS) + ['D rule, rho all seeds'] + list(FIXED):
            a = R[(R.calibration == mode) & (R.method == name)].set_index('setting')
            M[name] = sum(v * per[mode, s, name][0] for s, v in w.items())
            out.append(dict(calibration=mode, method=name, mean_heldout_r=M[name].mean(), acc_own_mean6=a.accuracy_own_pool.mean(), acc_own_min6=a.accuracy_own_pool.min(),
                            regret_own=sum(v * a.regret_own_pool[s] for s, v in w.items()), regret_common=sum(v * a.regret_common_oracle[s] for s, v in w.items())))
        for x in ('A best single', 'B direct (T,B,TAB)', 'C direct (T,B,AVG)'):
            z = M['D rule Eq.(7)'] - M[x]; out.append(dict(calibration=mode, method=f'D - {x[0]}', mean_heldout_r=z.mean(), split_p2_5=np.percentile(z, 2.5), split_p97_5=np.percentile(z, 97.5), share_splits_better=(z > 0).mean(), share_splits_worse=(z < 0).mean()))
    Q = pd.DataFrame(out); Q.to_csv('selection_baseline_summary.csv', index=False, float_format='%.5f'); return R, Q


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--splits', type=int, default=2000); R, Q = main(ap.parse_args().splits)
    pd.set_option('display.width', 250); print(Q.round(4).to_string())
    for m in ('half', 20):
        x = R[(R.calibration == m)]; print('\n', m); print(x.pivot(index='method', columns='setting', values='accuracy_own_pool')[S].round(1).to_string()); print(x.pivot(index='method', columns='setting', values='heldout_r')[S].round(4).to_string())
