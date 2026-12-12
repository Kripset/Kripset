"""Exploratory candidate search (after the pre-registered CAFT v1 failed).
Uses TRAINING labs only. Leave-one-lab-out: calibrate on the other training labs'
genuine units, measure false alarms and injected-artefact power on the left-out lab.
Nothing here touches the held-out (TEST) labs.
Usage: python explore_candidates.py helm_items.csv.gz out.json
"""
import sys, json
import numpy as np, pandas as pd
from scipy.special import expit
from scipy.stats import spearmanr
from caft import rasch_jml, fit_theta, fit_transition, t_break, t_leak, lz, conf_p
from run_caft import TRAIN, GROUPS, lab

DELTAS = [0.05, 0.10]
SEEDS = 10


def slope(x, y):
    """logistic-regression slope of y on standardized x (2 Newton-safe iterations via IRLS)."""
    if y.sum() == 0 or y.sum() == len(y):
        return 0.0
    X = np.column_stack([np.ones_like(x), (x - x.mean()) / (x.std() + 1e-9)])
    beta = np.zeros(2)
    for _ in range(25):
        p = expit(X @ beta); W = p * (1 - p)
        H = (X * W[:, None]).T @ X + 1e-4 * np.eye(2)
        beta = np.clip(beta + np.linalg.solve(H, X.T @ (y - p)), -10, 10)
    return float(beta[1])


def features(yA, yB, b):
    f = {}
    _, kap, _, p = fit_transition(yA, yB, b)
    f["C1_tbreak_cond"] = t_break(yB, p); f["C2_tleak_cond"] = t_leak(yB, p)
    thA, thB = fit_theta(yA, b), fit_theta(yB, b)
    pA, pB = expit(thA - b), expit(thB - b)
    f["C3_tbreak_rasch"] = t_break(yB, pB); f["C4_tleak_rasch"] = t_leak(yB, pB)
    q = np.quantile(b, [0.2, 0.8]); easy, hard = b <= q[0], b >= q[1]
    a1 = (yA == 1); a0 = (yA == 0)
    f["C5_easyloss"] = ((a1 & easy & (yB == 0)).sum() / max((a1 & easy).sum(), 1))
    f["C6_hardgain"] = ((a0 & hard & (yB == 1)).sum() / max((a0 & hard).sum(), 1))
    # loss slope on b among A-correct: genuine -> positive; break -> flat
    f["C7_neg_lossslope"] = -slope(b[a1], (yB[a1] == 0).astype(float)) if a1.sum() > 20 else 0.0
    f["C8_gainslope"] = slope(b[a0], (yB[a0] == 1).astype(float)) if a0.sum() > 20 else 0.0
    flips = (yA != yB).astype(float)
    f["C9_neg_spearman_flip_absb"] = -spearmanr(np.abs(b - thB), flips).statistic if flips.std() > 0 else 0.0
    rA, rB = yA - pA, yB - pB
    f["C11_neg_residcorr"] = -float(np.corrcoef(rA, rB)[0, 1]) if rA.std() > 0 and rB.std() > 0 else 0.0
    f["C12_swap_kappa"] = -kap
    f["B6_lzB"] = -lz(yB, pB)
    f["B1_dacc"] = abs(yB.mean() - yA.mean())
    # normalised easy-loss: easy-loss rate divided by overall loss rate among A-correct
    lossrate = (a1 & (yB == 0)).sum() / max(a1.sum(), 1)
    f["C13_easyloss_ratio"] = f["C5_easyloss"] / max(lossrate, 1e-3)
    gainrate = (a0 & (yB == 1)).sum() / max(a0.sum(), 1)
    f["C14_hardgain_ratio"] = f["C6_hardgain"] / max(gainrate, 1e-3)
    return f


def main(path, out):
    d = pd.read_csv(path)
    d["group"] = d.scenario.str.split(":").str[0]
    d["item"] = d.scenario.str.replace(",stop=none", "", regex=False) + "|" + d.instance.astype(str)
    d = d.sort_values("release").drop_duplicates(["model", "item"], keep="last")
    mats = {g: d[d.group == g].pivot(index="model", columns="item", values="correct") for g in GROUPS}
    models = sorted(d.model.unique())
    bc = {}

    def diff(g, excl):
        k = (g, tuple(sorted(excl)))
        if k not in bc:
            M = mats[g]; bc[k] = pd.Series(rasch_jml(M.loc[[m for m in M.index if lab(m) not in excl]].values), index=M.columns)
        return bc[k]

    rows = []
    for lb, pairs in TRAIN.items():
        for a, bb in pairs:
            A, B = f"{lb}_{a}", f"{lb}_{bb}"
            for g in GROUPS:
                M = mats[g]
                if A not in M.index or B not in M.index:
                    continue
                row = M.loc[[A, B]].T.join(diff(g, {lb}).rename("b")).dropna()
                if len(row) < 200:
                    continue
                yA, yB, b = row.iloc[:, 0].values.astype(float), row.iloc[:, 1].values.astype(float), row.b.values
                rows.append(dict(lab=lb, A=A, B=B, g=g, kind="null", delta=0, **features(yA, yB, b)))
                for kind in ("break", "leak"):
                    pool = np.where(yB == (1 if kind == "break" else 0))[0]
                    for dl in DELTAS:
                        m = int(round(dl * len(yB)))
                        if len(pool) < m:
                            continue
                        for sd in range(SEEDS):
                            rng = np.random.default_rng(sd + 7919 * len(rows))
                            y2 = yB.copy(); y2[rng.choice(pool, m, replace=False)] = 0 if kind == "break" else 1
                            rows.append(dict(lab=lb, A=A, B=B, g=g, kind=kind, delta=dl, **features(yA, y2, b)))
                best = None
                for C in models:
                    if lab(C) == lb or C not in M.index:
                        continue
                    r2 = M.loc[[A, B, C]].T.join(diff(g, {lb, lab(C)}).rename("b")).dropna()
                    if len(r2) < 200:
                        continue
                    gap = abs(r2.iloc[:, 2].mean() - r2.iloc[:, 1].mean())
                    if gap <= 0.03 and (best is None or gap < best[0]):
                        best = (gap, C, r2)
                if best:
                    r2 = best[2]
                    rows.append(dict(lab=lb, A=A, B=best[1], g=g, kind="swap", delta=0,
                                     **features(r2.iloc[:, 0].values.astype(float), r2.iloc[:, 2].values.astype(float), r2.b.values)))
    df = pd.DataFrame(rows)
    df.to_csv(out.replace(".json", "_features.csv"), index=False)
    feats = [c for c in df.columns if c.startswith(("C", "B"))]
    res = {}
    for f in feats:
        fa = hits = {}
        tot = {"fa": [0, 0]}
        for L in TRAIN:
            cal = df[(df.kind == "null") & (df.lab != L)][f].values
            sub = df[df.lab == L]
            for _, r in sub.iterrows():
                key = "fa" if r.kind == "null" else f"{r.kind}_{r.delta}"
                tot.setdefault(key, [0, 0])
                tot[key][0] += int(conf_p(r[f], cal) <= 0.05); tot[key][1] += 1
        res[f] = {k: round(v[0] / max(v[1], 1), 3) for k, v in tot.items()}
        res[f]["n"] = {k: v[1] for k, v in tot.items()}
    json.dump(res, open(out, "w"), indent=1)
    for f in feats:
        print(f.ljust(26), {k: v for k, v in res[f].items() if k != "n"})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
