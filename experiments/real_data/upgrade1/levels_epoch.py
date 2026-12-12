# Epoch Benchmarking Hub (CC BY 4.0): decided share at 1/5/10% (no held-out truth: per-item logs are behind a verification wall)
import glob, numpy as np, pandas as pd
from pathlib import Path
from scipy.stats import norm as N
from scipy.optimize import brentq
D = Path(__file__).resolve().parent.parent / "data/epoch/bd"; TAU = 0.02
meta = pd.read_csv(D / "model_metadata.csv").dropna(subset=["model_version", "model_group", "date"])
rows = []
for f in glob.glob(str(D / "*.csv")):
    name = Path(f).stem
    if name.endswith("_external") or name in ("model_metadata", "benchmark_metadata"): continue
    d = pd.read_csv(f)
    if not {"Model version", "mean_score", "stderr"} <= set(d.columns): continue
    d = d.dropna(subset=["mean_score", "stderr"])
    d = d.groupby("Model version").agg(score=("mean_score", "max"), se=("stderr", "first")).reset_index()  # best run per version
    d["bench"] = name; rows.append(d)
S = pd.concat(rows).merge(meta[["model_version", "model_group", "date"]], left_on="Model version", right_on="model_version")
S = S[(S.score.between(0, 1)) & (S.se > 0)]
pairs = []
for gname, q in S.groupby("model_group"):
    vers = q.groupby("model_version").date.first().sort_values()
    v = list(vers.index)
    for o, n in zip(v[:-1], v[1:]):
        a = q[q.model_version == o].set_index("bench"); b = q[q.model_version == n].set_index("bench")
        sh = a.index.intersection(b.index)
        if len(sh) >= 3:
            for k in sh:
                pairs.append(dict(group=gname, old=o, new=n, bench=k, K=len(sh), kind="configuration" if vers[o] == vers[n] else "update",
                                  G=b.score[k] - a.score[k], s=np.hypot(a.se[k], b.se[k])))
P = pd.DataFrame(pairs)
def cdir(r, A):
    f = lambda c: N.cdf(-c) + N.sf(2 * r + c) - A
    return brentq(f, 0, 12)
def verdict(m, s, A):
    z1 = N.ppf(1 - A); c = cdir(TAU / s, A)
    if m < -TAU - c * s: return "degraded"
    if m > TAU + c * s: return "improved"
    if -TAU + z1 * s < m < TAU - z1 * s: return "continuous"
    return "undecided"
def interval(m, s, A):
    z2 = N.ppf(1 - A / 2); lo, hi = m - z2 * s, m + z2 * s
    return "degraded" if hi < -TAU else "improved" if lo > TAU else "continuous" if (lo >= -TAU and hi <= TAU) else "undecided"
out = []
for FW in [0.01, 0.05, 0.10]:
    P[f"test_{FW}"] = [verdict(m, s, FW / K) for m, s, K in zip(P.G, P.s, P.K)]
    P[f"int_{FW}"] = [interval(m, s, FW / K) for m, s, K in zip(P.G, P.s, P.K)]
    for kind, q in [("all", P)] + list(P.groupby("kind")):
        out.append(dict(level=FW, kind=kind, units=len(q), pairs=q[["old", "new"]].drop_duplicates().shape[0],
                        decided_test=(q[f"test_{FW}"] != "undecided").mean(), decided_interval=(q[f"int_{FW}"] != "undecided").mean(),
                        degraded=(q[f"test_{FW}"] == "degraded").mean(), improved=(q[f"test_{FW}"] == "improved").mean(),
                        continuous=(q[f"test_{FW}"] == "continuous").mean()))
O = pd.DataFrame(out); pd.set_option("display.width", 250)
print("groups:", P.group.nunique(), " median sigma:", round(P.s.median(), 4))
print(O.round(3).to_string(index=False))
O.to_csv(Path(__file__).resolve().parent / "levels_epoch.csv", index=False); P.to_csv(Path(__file__).resolve().parent / "epoch_units.csv", index=False)
