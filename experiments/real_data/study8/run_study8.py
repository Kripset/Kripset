"""Study 8: preserved structure at subtask resolution. Implements PREREG_STUDY8.md exactly."""
import sys, json, numpy as np, pandas as pd
from pathlib import Path
from scipy import integrate, optimize, stats

H = Path(__file__).resolve().parent
S = H.parent
BBH = ["boolean_expressions", "causal_judgement", "date_understanding", "disambiguation_qa", "formal_fallacies",
       "geometric_shapes", "hyperbaton", "logical_deduction_five_objects", "logical_deduction_seven_objects",
       "logical_deduction_three_objects", "movie_recommendation", "navigate", "object_counting", "penguins_in_a_table",
       "reasoning_about_colored_objects", "ruin_names", "salient_translation_error_detection", "snarks",
       "sports_understanding", "temporal_sequences", "tracking_shuffled_objects_five_objects",
       "tracking_shuffled_objects_seven_objects", "tracking_shuffled_objects_three_objects", "web_of_lies"]
NB = {"causal_judgement": 187, "penguins_in_a_table": 146, "snarks": 178}
COLS = {f"bbh_{t}": NB.get(t, 250) for t in BBH}
COLS.update({"math_algebra_hard": 307, "math_counting_and_prob_hard": 123, "math_geometry_hard": 132,
             "math_intermediate_algebra_hard": 280, "math_num_theory_hard": 154, "math_prealgebra_hard": 193,
             "math_precalculus_hard": 135, "musr_murder_mysteries": 250, "musr_object_placements": 256,
             "musr_team_allocation": 250, "gpqa_extended": 546, "ifeval": 541, "mmlu_pro": 12032})
C = list(COLS); N = np.array([COLS[c] for c in C], float)
MUSR = ["musr_murder_mysteries", "musr_object_placements", "musr_team_allocation"]

sc = pd.read_csv(H / "subtask_scores.csv", index_col=0)
pairs = pd.read_csv(S / "data/olb/olb_pairs.csv")[["fullname", "Base Model", "Type"]]
pairs = pairs[pairs["Base Model"] != "mistral-community/Mixtral-8x22B-v0.1"]
pairs = pairs[pairs.fullname.isin(sc.index) & pairs["Base Model"].isin(sc.index)]
pre = sc.loc[pairs["Base Model"], C].to_numpy(); post = sc.loc[pairs.fullname, C].to_numpy()
ok = ~(np.isnan(pre).any(1) | np.isnan(post).any(1))
pairs, pre, post = pairs[ok].reset_index(drop=True), pre[ok], post[ok]
grp = pairs["Base Model"].to_numpy(); ug = np.unique(grp)


def whiten(pre, post, n):
    pb = np.clip((pre + post) / 2, 0.5 / n, 1 - 0.5 / n)
    return (post - pre) / np.sqrt(2 * pb * (1 - pb) / n)


Z = whiten(pre, post, N)


def mp_median(g):
    a, b = (1 - np.sqrt(g)) ** 2, (1 + np.sqrt(g)) ** 2
    f = lambda x: np.sqrt(max((b - x) * (x - a), 0)) / (2 * np.pi * g * x)
    return optimize.brentq(lambda m: integrate.quad(f, a, m)[0] - 0.5, a + 1e-12, b)


def fit(X, sigma2=None):
    n, p = X.shape; Sm = X.T @ X / n
    w, V = np.linalg.eigh(Sm)
    s2 = np.median(w) / mp_median(p / n) if sigma2 is None else sigma2
    r = int((w > s2 * (1 + np.sqrt(p / n)) ** 2).sum())
    return w, V, s2, r, p - r


def analyse(X, label, out, sigma2=None):
    p = X.shape[1]
    w, V, s2, r, k = fit(X, sigma2)
    o = dict(p=p, n=len(X), eigs=w.round(3).tolist(), sigma2=s2, edge=s2 * (1 + np.sqrt(p / len(X))) ** 2, r=r, k=k)
    rng = np.random.default_rng(8); ks = []
    for _ in range(200):
        g = rng.choice(ug, len(ug)); idx = np.concatenate([np.where(grp == x)[0] for x in g])
        ks.append(fit(X[idx], sigma2)[4])
    ks = np.array(ks); o["boot_within1"] = float((np.abs(ks - k) <= 1).mean())
    o["boot_k_q"] = np.percentile(ks, [5, 50, 95]).tolist()
    o["H8.1_pass"] = bool(k >= 1 and o["boot_within1"] >= 0.8)
    shares, energy, kk = [], [], []
    for s in range(100):
        rr = np.random.default_rng(800 + s); perm = rr.permutation(ug); tr = np.isin(grp, perm[:int(.6 * len(ug))])
        w2, V2, s22, r2, k2 = fit(X[tr], sigma2); kk.append(k2)
        if k2 == 0: shares.append(0.0); energy.append(np.nan); continue
        L = V2[:, :k2]; q = ((X[~tr] @ L) ** 2).sum(1)
        shares.append(float((q / s22 <= stats.chi2.ppf(.9, k2)).mean()))
        energy.append(float(q.sum() / (X[~tr] ** 2).sum()) / (k2 / p))
    o["PR2b_median_share"] = float(np.median(shares)); o["PR2b_share_q10_q90"] = np.percentile(shares, [10, 90]).tolist()
    o["H8.2_pass"] = bool(o["PR2b_median_share"] >= 0.85)
    o["PR2a_energy_over_random_median"] = float(np.nanmedian(energy)); o["split_k_median"] = float(np.median(kk))
    out[label] = o
    return o, V, k


out = {"n_pairs": int(len(Z)), "n_bases": int(len(ug)), "columns": C}
o, V, k = analyse(Z, "all_selfcal", out)
analyse(Z, "all_fixedscale", out, sigma2=1.0)

# H8.3 transfer (self-calibrated, pooled k)
q = np.array(["Qwen" in g for g in grp])
def sub(X, kk):
    return np.linalg.eigh(X.T @ X / len(X))[1][:, :kk]
p = Z.shape[1]
if 0 < k < p:
    A, B = sub(Z[q], k), sub(Z[~q], k)
    sim = float((np.linalg.svd(A.T @ B, compute_uv=False) ** 2).mean())
    rr = np.random.default_rng(9); rnd = []
    for _ in range(2000):
        Qa = np.linalg.qr(rr.standard_normal((p, k)))[0]; Qb = np.linalg.qr(rr.standard_normal((p, k)))[0]
        rnd.append((np.linalg.svd(Qa.T @ Qb, compute_uv=False) ** 2).mean())
    out["H8.3"] = dict(k=k, n_qwen=int(q.sum()), n_other=int((~q).sum()), similarity=sim,
                       random_p95=float(np.percentile(rnd, 95)), random_median=float(np.median(rnd)),
                       pass_=bool(sim > np.percentile(rnd, 95)))
else:
    out["H8.3"] = dict(k=k, pass_=False, note="k is 0 or p; transfer undefined")

# H8.4 informative subtasks (base scores only)
bs = sc.loc[ug, C].to_numpy()
se_b = np.median(np.sqrt(bs * (1 - bs) / N), axis=0)
inf = bs.std(0, ddof=1) >= 2 * se_b
out["informative"] = {c: bool(f) for c, f in zip(C, inf)}
out["informative_ratio"] = {c: float(x) for c, x in zip(C, bs.std(0, ddof=1) / se_b)}
analyse(Z[:, inf], "informative_selfcal", out)

# H8.5 sensitivity control on the GPQA-MUSR plane
wm = np.array([COLS[m] for m in MUSR], float)
def musr_pool(df): return (df[MUSR].to_numpy() * wm).sum(1) / wm.sum()
base_tab = pd.DataFrame({"gpqa": sc.loc[ug, "gpqa_extended"].to_numpy(), "musr": musr_pool(sc.loc[ug])}, index=ug)
head_b = base_tab[(base_tab.gpqa > base_tab.gpqa.median()) & (base_tab.musr > base_tab.musr.median())].index
hg = np.isin(grp, head_b)
pre_m = musr_pool(sc.loc[pairs["Base Model"]]); post_m = musr_pool(sc.loc[pairs.fullname])
zm = whiten(pre_m, post_m, wm.sum())
zg = Z[:, C.index("gpqa_extended")]
s2 = out["all_selfcal"]["sigma2"]
h5 = dict(n_head_bases=int(len(head_b)), n_head_pairs=int(hg.sum()), head_bases=list(head_b))
for name, z, col in (("GPQA", zg, base_tab.gpqa), ("MUSR", zm, base_tab.musr)):
    nn = 546 if name == "GPQA" else wm.sum()
    a = col.loc[head_b].to_numpy()
    Sb = float(a.std(ddof=1) / np.median(np.sqrt(a * (1 - a) / nn)))
    Vf = float((z[hg] ** 2).mean() / s2); Vf_all = float((z ** 2).mean() / s2)
    verdict = "insensitive benchmark" if Sb < 3 else ("preserved capability" if Vf <= 1.5 else "not preserved")
    h5[name] = dict(S_b=Sb, V_f_head=Vf, V_f_all=Vf_all, verdict=verdict)
fam = {}
for i, c in enumerate(C):
    b = c.split("_")[0]; fam.setdefault(b, []).append(float((Z[hg, i] ** 2).mean() / s2))
h5["V_f_head_by_benchmark_mean"] = {b: float(np.mean(v)) for b, v in fam.items()}
h5["V_f_head_by_subtask"] = {c: float((Z[hg, i] ** 2).mean() / s2) for i, c in enumerate(C)}
out["H8.5"] = h5

json.dump(out, open(H / "study8_results.json", "w"), indent=1, default=float)
for key in ("all_selfcal", "all_fixedscale", "informative_selfcal"):
    d = out[key]; print(key, {x: d[x] for x in d if x != "eigs"})
print("H8.3", out["H8.3"]); print("informative n =", int(inf.sum()), [c for c, f in zip(C, inf) if not f])
print("H8.5", {k_: v for k_, v in h5.items() if k_ not in ("head_bases", "V_f_head_by_subtask")})
