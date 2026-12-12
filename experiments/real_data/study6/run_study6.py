"""Study 1: static Route 2 on real Open LLM Leaderboard base->fine-tune pairs.

Implements SPEC_STATIC_ROUTE2.md exactly. No simulated data.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.linear_model import Ridge
from sklearn.neighbors import KNeighborsRegressor
from sklearn.model_selection import GroupKFold
from scipy.stats import wilcoxon

HERE = Path(__file__).resolve().parent.parent / "study1"
DATA = HERE.parent / "data" / "olb"
B = ["IFEval", "BBH", "MATH Lvl 5", "GPQA", "MUSR", "MMLU-PRO"]
ALPHA, TAU, REPS, MIN_TYPE = 0.10, 1.0, 20, 20

pairs = pd.read_csv(DATA / "olb_pairs.csv")
raw = pd.read_parquet(DATA / "olb.parquet").drop_duplicates("fullname").set_index("fullname")
YA = pairs[[f"post_{b}" for b in B]].to_numpy(float)
Y0 = pairs[[f"pre_{b}" for b in B]].to_numpy(float)
D = YA - Y0
groups = pairs["Base Model"].to_numpy()
types = pairs["Type"].to_numpy()
n, p = YA.shape

# wrong reference: base of a different family with the closest parameter count
bases = sorted(set(groups))
bparams = raw.loc[bases, "#Params (B)"].astype(float)
family = {b: b.split("/")[0] + "/" + b.split("/")[1].split("-")[0] for b in bases}
wrong = {}
for b in bases:
    cand = [c for c in bases if family[c] != family[b]]
    wrong[b] = min(cand, key=lambda c: abs(bparams[c] - bparams[b]))
Ywrong = np.array([raw.loc[wrong[g], B].to_numpy(float) for g in groups])


def q_conformal(scores, alpha):
    k = int(np.ceil((len(scores) + 1) * (1 - alpha)))
    return np.inf if k > len(scores) else float(np.sort(scores)[k - 1])


def whitener(deltas):
    cov = np.cov(deltas.T) + 0.1 * np.eye(p)
    vals, vecs = np.linalg.eigh(cov)
    inv_sqrt = vecs @ np.diag(vals ** -0.5) @ vecs.T
    sqrt = vecs @ np.diag(vals ** 0.5) @ vecs.T
    return inv_sqrt, sqrt


one = np.ones(p) / p
C = lambda y: y @ one  # leaderboard average


def verdict(lo_gap, hi_gap):
    if hi_gap < -TAU:
        return "degraded"
    if lo_gap > -TAU:
        return "continuous"
    return "undecided"


true_verdict = np.where(C(YA) - C(Y0) < -TAU, "degraded", "continuous")
rows = []
for rep in range(REPS):
    rng = np.random.default_rng(1000 + rep)
    for fold, (tr, te) in enumerate(GroupKFold(5).split(YA, groups=groups)):
        tg = np.unique(groups[tr]); rng.shuffle(tg)
        est_g = set(tg[: len(tg) // 2])
        est = tr[np.isin(groups[tr], list(est_g))]
        cal = tr[~np.isin(groups[tr], list(est_g))]
        dbar = D[est].mean(0)
        inv_sqrt, sqrt = whitener(D[est])
        eps_e = q_conformal(np.linalg.norm(D[cal] - dbar, axis=1), ALPHA)
        eps_m = q_conformal(np.linalg.norm((D[cal] - dbar) @ inv_sqrt, axis=1), ALPHA)
        box = np.array([q_conformal(np.abs(D[cal, j] - dbar[j]), ALPHA / p) for j in range(p)])
        # type-matched
        tstat = {}
        for t in np.unique(types[te]):
            e_t, c_t = est[types[est] == t], cal[types[cal] == t]
            if len(e_t) >= MIN_TYPE and len(c_t) >= MIN_TYPE:
                db = D[e_t].mean(0)
                tstat[t] = (db, q_conformal(np.linalg.norm(D[c_t] - db, axis=1), ALPHA))
        # ridge / knn with type one-hot
        Xf = lambda idx: np.hstack([YA[idx], pd.get_dummies(pd.Categorical(types[idx], categories=sorted(set(types)))).to_numpy(float)])
        ridge = Ridge(alpha=10.0).fit(Xf(est), Y0[est])
        knn = KNeighborsRegressor(10).fit(YA[est], Y0[est])
        eps_r = q_conformal(np.linalg.norm(Y0[cal] - ridge.predict(Xf(cal)), axis=1), ALPHA)
        eps_k = q_conformal(np.linalg.norm(Y0[cal] - knn.predict(YA[cal]), axis=1), ALPHA)
        pr, pk = ridge.predict(Xf(te)), knn.predict(YA[te])
        c = YA[te] - dbar
        for name, P in (("ridge", pr), ("knn", pk)):
            v = P - c; dist = np.linalg.norm(v, axis=1); f = np.minimum(1, eps_e / np.maximum(dist, 1e-12))
            Pp = c + f[:, None] * v
            cov = np.linalg.norm(Y0[te] - c, axis=1) <= eps_e
            e0 = ((P - Y0[te]) ** 2).sum(1); e1 = ((Pp - Y0[te]) ** 2).sum(1)
            for k, i in enumerate(te):
                rows.append(dict(rep=rep, fold=fold, i=i, est=name, covered=bool(cov[k]), active=bool(dist[k] > eps_e),
                                 se_raw=e0[k], se_proj=e1[k], dist_to_ball=max(0.0, np.linalg.norm(Y0[i] - c[k]) - eps_e)))
R = pd.DataFrame(rows)
out = {}
for name, q in R.groupby("est"):
    cv = q[q.covered]; viol = int((cv.se_proj > cv.se_raw + 1e-9).sum())
    unc = q[~q.covered]; inc = np.sqrt(unc.se_proj) - np.sqrt(unc.se_raw)
    p = float(wilcoxon(q.se_proj, q.se_raw, alternative="less").pvalue) if (q.se_proj != q.se_raw).any() else 1.0
    out[name] = dict(units=len(q), coverage=float(q.covered.mean()), active_share=float(q.active.mean()), P61_violations=viol,
                     rmse_raw=float(np.sqrt(q.se_raw.mean())), rmse_proj=float(np.sqrt(q.se_proj.mean())), P62_p=p, P62=bool(p < 0.05),
                     max_increase_uncovered=float(inc.max()) if len(unc) else 0.0,
                     bound_ok=bool((inc <= unc.dist_to_ball + 1e-9).all()) if len(unc) else True)
print(json.dumps(out, indent=1)); json.dump(out, open(Path(__file__).resolve().parent / "study6_results.json", "w"), indent=1)
