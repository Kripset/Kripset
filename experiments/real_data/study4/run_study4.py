import numpy as np, pandas as pd, json, sys
from pathlib import Path
from scipy.stats import chi2
H = Path(__file__).resolve().parent
B = ["IFEval", "BBH", "MATH Lvl 5", "GPQA", "MUSR", "MMLU-PRO"]
NC = {"IFEval": (541, 0), "BBH": (6511, .25), "MATH Lvl 5": (1324, 0), "GPQA": (1192, .25), "MUSR": (756, .30), "MMLU-PRO": (12032, .10)}
d = pd.read_csv(H.parent / "data/olb/olb_pairs.csv").dropna(subset=[f"{s}_{b}" for s in ("pre", "post") for b in B])
def se(sc, b):
    n, c = NC[b]; a = np.clip(c + (1 - c) * sc / 100, 1e-3, 1 - 1e-3); return 100 * np.sqrt(a * (1 - a) / n) / (1 - c)
def build(mult):
    sd = np.column_stack([np.hypot(se(d[f"pre_{b}"], b), se(d[f"post_{b}"], b)) for b in B]) * mult
    return np.column_stack([d[f"post_{b}"] - d[f"pre_{b}"] for b in B]) / sd
grp = d["Base Model"].to_numpy(); ug = np.unique(grp); p = len(B)
def eig(X):
    S = X.T @ X / len(X); w, V = np.linalg.eigh(S); return w, V
def khat(X):
    w, _ = eig(X); return int((w <= (1 + np.sqrt(p / len(X))) ** 2).sum())
def run(mult, full=True):
    X = build(mult); out = {"noise_mult": mult, "n": len(X), "groups": len(ug)}
    w, V = eig(X); k = khat(X); out["eigs"] = w.round(3).tolist(); out["mp_edge"] = round((1 + np.sqrt(p / len(X))) ** 2, 3); out["k"] = k
    rng = np.random.default_rng(4); ks = []
    for _ in range(200):
        g = rng.choice(ug, len(ug)); idx = np.concatenate([np.where(grp == x)[0] for x in g]); ks.append(khat(X[idx]))
    ks = np.array(ks); out["k_boot_mode_share"] = float(np.mean(ks == k)); out["PR1"] = bool(k >= 1 and out["k_boot_mode_share"] >= .8)
    out["L_hat"] = V[:, :k].round(3).tolist() if k else []
    if not full or k == 0: return out, X
    sh, cov, fa, flags = [], [], [], []
    for s in range(100):
        r = np.random.default_rng(100 + s); perm = r.permutation(ug); ntr = int(.6 * len(ug))
        tr = np.isin(grp, perm[:ntr]); te = ~tr
        kt = max(khat(X[tr]), 1); _, Vt = eig(X[tr]); L = Vt[:, :kt]
        Z = X[te] @ L; sh.append(((Z ** 2).sum() / (X[te] ** 2).sum(), kt / p)); cov.append(np.mean((Z ** 2).sum(1) <= chi2.ppf(.9, kt)))
        trg = perm[:ntr]; fit = np.isin(grp, trg[: ntr // 2]); cal = np.isin(grp, trg[ntr // 2:])
        kf = max(khat(X[fit]), 1); _, Vf = eig(X[fit]); Lf = Vf[:, :kf]
        sc = ((X[cal] @ Lf) ** 2).sum(1); q = np.sort(sc)[min(len(sc) - 1, int(np.ceil(.95 * (len(sc) + 1))) - 1)]
        st = ((X[te] @ Lf) ** 2).sum(1); fl = st > q; fa.append(fl.mean()); flags += list(np.where(te)[0][fl])
    sh = np.array(sh); rel = sh[:, 0] / sh[:, 1]
    out["PR2a_energy_share_median"] = float(np.median(sh[:, 0])); out["PR2a_random_share_median"] = float(np.median(sh[:, 1]))
    out["PR2a_ratio_median"] = float(np.median(rel)); out["PR2a_ratio_p90"] = float(np.quantile(rel, .9)); out["PR2a"] = bool(np.median(rel) < 1 and np.quantile(rel, .9) < 1)
    out["PR2b_cov_median"] = float(np.median(cov)); out["PR2b"] = bool(np.median(cov) >= .85)
    q = np.array([("Qwen" in g) for g in grp])
    if k:
        _, Va = eig(X[q]); _, Vb = eig(X[~q]); La, Lb = Va[:, :k], Vb[:, :k]
        ang = np.degrees(np.arccos(np.clip(np.linalg.svd(La.T @ Lb, compute_uv=False).min(), -1, 1)))
        rr = np.random.default_rng(9); rnd = []
        for _ in range(10000):
            Qa = np.linalg.qr(rr.standard_normal((p, k)))[0]; Qb = np.linalg.qr(rr.standard_normal((p, k)))[0]
            rnd.append(np.degrees(np.arccos(np.clip(np.linalg.svd(Qa.T @ Qb, compute_uv=False).min(), -1, 1))))
        out["PR3_angle"] = float(ang); out["PR3_random_p05"] = float(np.quantile(rnd, .05)); out["PR3"] = bool(ang < np.quantile(rnd, .05))
        out["PR3_n_qwen"] = int(q.sum()); out["PR3_n_other"] = int((~q).sum())
    out["novelty_false_alarm_median"] = float(np.median(fa))
    fc = pd.Series(flags).value_counts()
    d2 = d.assign(flag_rate=0.0); tested = pd.Series(0, index=d.index)
    out["flag_by_type"] = {}
    ft = pd.Series(flags).map(lambda i: d["Type"].iloc[i]).value_counts()
    out["top_flagged"] = [dict(model=d["fullname"].iloc[i], base=d["Base Model"].iloc[i], type=d["Type"].iloc[i], times=int(c),
                               delta=dict(zip(B, (d[[f"post_{b}" for b in B]].iloc[i].to_numpy() - d[[f"pre_{b}" for b in B]].iloc[i].to_numpy()).round(1).tolist())))
                          for i, c in fc.head(5).items()]
    out["flags_by_type_counts"] = ft.to_dict(); out["type_counts"] = d["Type"].value_counts().to_dict()
    return out, X
res = {}
for m in (1.0, 0.5, 2.0):
    o, X = run(m, full=(m == 1.0)); res[str(m)] = o
    print(json.dumps({k: v for k, v in o.items() if k not in ("top_flagged", "L_hat")}, default=str)[:1500]); sys.stdout.flush()
print(json.dumps(res["1.0"].get("top_flagged"), indent=1)); print("L_hat:", res["1.0"]["L_hat"])
json.dump(res, open(H / "study4_results.json", "w"), indent=1, default=str)
