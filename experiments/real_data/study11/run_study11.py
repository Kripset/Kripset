"""Study 11: hidden old version. Implements PREREG_STUDY11.md."""
import json, math, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold
from sklearn.neighbors import KNeighborsRegressor
H = Path(__file__).resolve().parent; S = H.parent
src = (S/"study8/run_study8.py").read_text()
ns = {}; exec(src[src.index("BBH = ["):src.index("sc = pd")], {"np": np}, ns)
C, COLS = ns["C"], ns["COLS"]
sc = pd.read_csv(S/"study8/subtask_scores.csv", index_col=0)
pr = pd.read_csv(S/"data/olb/olb_pairs.csv")[["fullname", "Base Model"]].drop_duplicates()
pr = pr[(pr["Base Model"] != "mistral-community/Mixtral-8x22B-v0.1") & pr.fullname.isin(sc.index) & pr["Base Model"].isin(sc.index)]
M, Y = sc.loc[pr["Base Model"], C].to_numpy(), sc.loc[pr.fullname, C].to_numpy()
ok = ~(np.isnan(M).any(1) | np.isnan(Y).any(1)); M, Y = M[ok], Y[ok]; g = pr["Base Model"].to_numpy()[ok]
ub = np.unique(g); A = [C.index("ifeval"), C.index("mmlu_pro")]; HI = [i for i in range(len(C)) if i not in A]
caps = {"BBH": "bbh_", "MATH": "math_", "MUSR": "musr_", "GPQA": "gpqa_"}; K = list(caps)
W = np.array([[COLS[c] if c.startswith(p) else 0 for c in C] for p in caps.values()], float); W /= W.sum(1, keepdims=True)
def wts(gr): _, inv, n = np.unique(gr, return_inverse=True, return_counts=True); return 1/n[inv]/len(n)
def by_base(x, gr=g): return pd.Series(np.asarray(x, float)).groupby(gr).mean().reindex(ub).to_numpy()
EST = ["population", "unchanged", "mean_shift", "anchored", "ridge", "knn"]
def run(Told, Tnew, tr, te, names):
    w = wts(g[tr]); dT = Tnew[tr]-Told[tr]; dP = (Y-M)[tr][:, A]
    mT, mP = w@dT, w@dP; out = {}
    if "population" in names: out["population"] = np.tile(w@Told[tr], (len(te), 1))
    if "unchanged" in names: out["unchanged"] = Tnew[te]
    if "mean_shift" in names: out["mean_shift"] = Tnew[te]-mT
    if "anchored" in names:
        X, Z = dP-mP, dT-mT; Spp = (X*w[:, None]).T@X; Shp = (Z*w[:, None]).T@X
        B = Shp@np.linalg.inv(Spp+0.1*np.trace(Spp)/2*np.eye(2))
        out["anchored"] = Tnew[te]-mT-((Y-M)[te][:, A]-mP)@B.T
    if "ridge" in names or "knn" in names:
        F = np.c_[Y, M[:, A]]; mu, sd = w@F[tr], F[tr].std(0)+1e-9; F = (F-mu)/sd
        if "ridge" in names:
            best = None
            for a in (.1, 1, 10, 100, 1000):
                e = 0
                for i, j in GroupKFold(5).split(F[tr], groups=g[tr]):
                    m = Ridge(alpha=a).fit(F[tr][i], Told[tr][i], sample_weight=wts(g[tr][i])*len(i))
                    e += (((m.predict(F[tr][j])-Told[tr][j])**2).mean(1)*w[j]).sum()
                if best is None or e < best[0]: best = (e, a)
            out["ridge"] = Ridge(alpha=best[1]).fit(F[tr], Told[tr], sample_weight=w*len(tr)).predict(F[te])
        if "knn" in names: out["knn"] = KNeighborsRegressor(10).fit(F[tr], Told[tr]).predict(F[te])
    return out
REPS = 20; err = {e: np.zeros((REPS, len(g))) for e in EST}
Mk, Yk = M@W.T, Y@W.T; gap = Yk-Mk
def label(x, t): return np.where(x < -t, -1, np.where(x > t, 1, 0))
TA = (0.02, 0.05); VN = ["mean_shift", "anchored", "ridge"]
wrong = {(v, t): np.zeros((REPS, len(g))) for v in VN for t in TA}; dec = {k: np.zeros((REPS, len(g))) for k in wrong}
deck = {k: np.zeros((REPS, len(g), 4)) for k in wrong}; cov = {v: np.zeros((REPS, len(g))) for v in VN}; hw = {v: [] for v in VN}
naive = {(v, t): np.zeros((REPS, len(g))) for v in VN for t in TA}
for rep in range(REPS):
    rng = np.random.default_rng(1100+rep); folds = np.array_split(rng.permutation(ub), 5)
    for fb in folds:
        te = np.where(np.isin(g, fb))[0]; tr = np.where(~np.isin(g, fb))[0]
        for e, p in run(M[:, HI], Y[:, HI], tr, te, EST).items(): err[e][rep, te] = ((p-M[te][:, HI])**2).mean(1)
        tb = rng.permutation(np.unique(g[tr])); E = np.where(np.isin(g, tb[:len(tb)//2]))[0]
        cal = np.array([rng.choice(np.where(g == b)[0]) for b in tb[len(tb)//2:]])
        al = np.r_[E, cal, te]; P = run(Mk, Yk, E, al, VN)
        for v, p in P.items():
            s = (p[:len(E)]-Mk[E]).std(0)+1e-9; R = np.sort((np.abs(p[len(E):len(E)+len(cal)]-Mk[cal])/s).max(1))
            r = math.ceil((len(cal)+1)*.9); q = R[r-1] if r <= len(cal) else np.inf
            mh = p[len(E)+len(cal):]; lo, hi = Yk[te]-mh-q*s, Yk[te]-mh+q*s; hw[v].append(q*s)
            cov[v][rep, te] = (np.abs(mh-Mk[te]) <= q*s+1e-12).all(1)
            for t in TA:
                L = np.where(hi < -t, -1, np.where(lo > t, 1, np.where((lo >= -t) & (hi <= t), 0, 9))); T = label(gap[te], t)
                wrong[v, t][rep, te] = ((L != 9) & (L != T)).any(1); dec[v, t][rep, te] = (L != 9).mean(1); deck[v, t][rep, te] = L != 9
                naive[v, t][rep, te] = (label(Yk[te]-mh, t) != T).mean(1)
res = dict(n_pairs=int(len(g)), n_bases=int(len(ub)), rmse={}, tests={}, verdicts={})
E_ = {e: by_base(err[e].mean(0)) for e in EST}
for e in EST: res["rmse"][e] = float(np.sqrt(E_[e].mean()))
for i, e in enumerate(["population", "unchanged", "mean_shift", "ridge"], 1):
    p = wilcoxon(E_["anchored"], E_[e], alternative="less").pvalue
    res["tests"][f"P{i}_vs_{e}"] = dict(p=float(p), p_reverse=float(wilcoxon(E_["anchored"], E_[e], alternative="greater").pvalue), bases_won=int((E_["anchored"] < E_[e]).sum()), mse_change=float(E_["anchored"].mean()/E_[e].mean()-1), pass_=bool(p < .0125))
rng = np.random.default_rng(5); bi = rng.integers(0, len(ub), (10000, len(ub)))
for (v, t) in wrong:
    b = by_base(wrong[v, t].mean(0)); d = by_base(dec[v, t].mean(0))
    res["verdicts"][f"{v}_{t}"] = dict(family_wrong=float(b.mean()), upper95=float(np.percentile(b[bi].mean(1), 95)), decided=float(d.mean()),
        decided_by_cap={k: float(by_base(deck[v, t][:, :, j].mean(0)).mean()) for j, k in enumerate(K)},
        joint_coverage=float(by_base(cov[v].mean(0)).mean()), median_halfwidth=dict(zip(K, np.median(hw[v], 0).round(4).tolist())),
        naive_wrong_per_call=float(by_base(naive[v, t].mean(0)).mean()))
for t in TA:
    res["tests"][f"V2_tau{t}"] = float(wilcoxon(by_base(dec["anchored", t].mean(0)), by_base(dec["mean_shift", t].mean(0)), alternative="greater", zero_method="zsplit").pvalue)
res["truth_share_tau0.02"] = {k: {str(l): float(by_base(label(gap, .02)[:, j] == l).mean()) for l in (-1, 0, 1)} for j, k in enumerate(K)}
json.dump(res, open(H/"study11_results.json", "w"), indent=1); print(json.dumps(res, indent=1))
