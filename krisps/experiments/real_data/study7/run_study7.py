import numpy as np, pandas as pd, json
from pathlib import Path
from scipy.stats import norm as N, binomtest
from scipy.optimize import brentq
H = Path(__file__).resolve().parent
exec(open(H.parent / "study23/run_study2.py").read().split("def label(g)")[0].replace('HERE = Path(__file__).resolve().parent', f'HERE = Path("{H.parent / "study23"}")'))
A = 0.10 / 8; TAU = 0.02; z1 = N.ppf(1 - A)
def cdir(r): return brentq(lambda c: N.cdf(-c) + N.sf(2 * r + c) - A, 0, 12)
def lab(g): return "degraded" if g < -TAU else ("improved" if g > TAU else "continuous")
def verdict(m, s):
    if s == 0: return "undecided"
    c = cdir(TAU / s)
    return "degraded" if m < -TAU - c * s else "improved" if m > TAU + c * s else "continuous" if -TAU + z1 * s < m < TAU - z1 * s else "undecided"
rows = []
for fam, (old, new) in PAIRS.items():
    for rep in range(200):
        rng = np.random.default_rng(rep)
        for t, tab in tables.items():
            x = tab[[old, new]].dropna().to_numpy(); idx = rng.permutation(len(x)); a, b = x[idx[:len(x)//2]], x[idx[len(x)//2:]]
            truth = lab(b[:, 1].mean() - b[:, 0].mean()); Nb = min(200, len(a))
            vo, vn = a[:, 0].var(ddof=1), a[:, 1].var(ddof=1)
            ney = np.sqrt(vo) / (np.sqrt(vo) + np.sqrt(vn)) if vo + vn > 0 else 0.5
            for rule, sh in [("old10", .10), ("old25", .25), ("old50", .50), ("neyman", ney)]:
                no = int(np.clip(round(sh * Nb), 2, Nb - 2)); nn = Nb - no
                perm = rng.permutation(len(a))
                if no + nn <= len(a): io, inn = perm[:no], perm[no:no + nn]
                else: io, inn = perm[:no], rng.permutation(len(a))[:nn]
                o, n_ = a[io, 0], a[inn, 1]
                s = np.sqrt(o.var(ddof=1) / no + n_.var(ddof=1) / nn)
                v = verdict(n_.mean() - o.mean(), s)
                rows.append(dict(fam=fam, rep=rep, task=t, rule=rule, verdict=v, truth=truth))
R = pd.DataFrame(rows); R["decided"] = R.verdict != "undecided"; R["error"] = R.decided & (R.verdict != R.truth)
def wil(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; return (p + z * z / (2 * n) + z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / d
summ = R.groupby("rule").agg(decided=("decided", "mean"), error=("error", "mean"), n=("error", "size"), k=("error", "sum"))
summ["err_up95"] = [wil(k, n) for k, n in zip(summ.k, summ.n)]; summ["P72_valid"] = summ.err_up95 <= A
W = R.pivot_table(index=["fam", "rep", "task"], columns="rule", values="decided", aggfunc="first")
out = {"summary": summ.round(4).reset_index().to_dict("records")}
for other in ("old25", "old10"):
    better = int((W.neyman & ~W[other]).sum()); worse = int((~W.neyman & W[other]).sum())
    out[f"neyman_vs_{other}"] = dict(better=better, worse=worse, p_one_sided=float(binomtest(better, better + worse, alternative="greater").pvalue) if better + worse else 1.0)
print(json.dumps(out, indent=1, default=float)); json.dump(out, open(H / "study7_results.json", "w"), indent=1, default=float)
