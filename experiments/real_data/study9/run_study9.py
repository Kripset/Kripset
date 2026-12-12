"""Study 9: re-baseline horizon (RSR Prop. 7) on the OSF GPT-4o series. Implements PREREG_STUDY9.md."""
import glob, json, re, math
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm as N
from scipy.optimize import brentq

H = Path(__file__).resolve().parent
OUT = H.parent / "data/osf/out/output"
A = 0.10; z1, z90, z95 = N.ppf(1 - A), N.ppf(.90), N.ppf(.95)


def score(ans, correct="D", options=("A", "B", "C", "D")):  # authors' rule (as Study 3)
    sel = [s.strip() for s in str(ans).split(",") if s.strip()]
    if not sel or any(s not in options for s in sel):
        return 0.0
    return (float(correct in sel) + sum(o not in sel for o in options if o != correct)) / len(options)


rows = []
for f in glob.glob(str(OUT / "*.json")):
    m = re.match(r"(\d{4})_(\d{2})_(\d{2})_(\d{2})_(\d{2})_(\d{2})_", Path(f).name)
    try: ans = json.load(open(f)).get("antwortoption", "")
    except Exception: ans = ""
    rows.append((pd.Timestamp(*map(int, m.groups())), score(ans)))
df = pd.DataFrame(rows, columns=["ts", "score"]).sort_values("ts")
df["day"] = df.ts.dt.floor("D")
days = np.array(sorted(df.day.unique())); D_ = len(days)
df["d"] = df.day.map({d: i for i, d in enumerate(days)})
tp = df.groupby(["d", "ts"]).score.mean().reset_index()  # time-point means (cluster unit)
y = df.groupby("d").score.mean().to_numpy()
fit, chk = np.arange(44), np.arange(44, D_)


def cluster_mean_se(dset):
    v = tp[tp.d.isin(dset)].score.to_numpy()
    return v.mean(), (v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan)


# 1. constant-drift self-check: OLS + Newey-West(3)
t = fit.astype(float); X = np.c_[np.ones_like(t), t]; yf = y[fit]
beta = np.linalg.lstsq(X, yf, rcond=None)[0]; e = yf - X @ beta
XtXi = np.linalg.inv(X.T @ X); Sg = (X * e[:, None]).T @ (X * e[:, None])
for L in range(1, 4):
    w = 1 - L / 4; G = (X[L:] * e[L:, None]).T @ (X[:-L] * e[:-L, None]); Sg += w * (G + G.T)
se_nw = math.sqrt((XtXi @ Sg @ XtXi)[1, 1]); g_hat = beta[1]; g_U = abs(g_hat) + z90 * se_nw

# 2. random-walk self-check: variogram fit + moving-block bootstrap
def D_of(series):
    ks = np.arange(1, 11); V = np.array([np.mean((series[k:] - series[:-k]) ** 2) for k in ks])
    return np.polyfit(ks, V, 1)[0]
D_hat = D_of(yf); rng = np.random.default_rng(9); Ds = []
inc = np.diff(yf)
for _ in range(2000):  # bootstrap the level series by moving blocks of the series itself
    starts = rng.integers(0, len(yf) - 5 + 1, size=int(np.ceil(len(yf) / 5)))
    s = np.concatenate([yf[a:a + 5] for a in starts])[:len(yf)]
    Ds.append(D_of(s))
D_U = max(float(np.percentile(Ds, 90)), 0.0)

res = dict(n_days=int(D_), runs=int(len(df)), fit_mean=float(yf.mean()), g_hat=float(g_hat), se_nw=se_nw, g_U=g_U,
           D_hat=float(D_hat), D_U=D_U, budgets={})
m_ref = cluster_mean_se(fit)[0]


def cdir(r):
    f = lambda c: max(N.cdf(-c) + N.sf(2 * r + c), N.cdf(-2 * r - c) + N.sf(c)) - A
    return brentq(f, 0, 10)


def verdict(m, s, tau):
    if not s > 0: return "undecided"
    c = cdir(tau / s)
    if m < -tau - c * s: return "degraded"
    if m > tau + c * s: return "improved"
    if -tau + z1 * s < m < tau - z1 * s: return "continuous"
    return "undecided"


def schedule(Hd, tau):
    out = []
    ref_days = fit if Hd is None else None
    last = 44
    for s in chk:
        if Hd is not None and (s - 44) % Hd == 0:
            last = s; ref_days = np.arange(s - 7, s)
        mr, sr = cluster_mean_se(ref_days); md, sd = cluster_mean_se([s])
        out.append(verdict(md - mr, math.sqrt(sr ** 2 + sd ** 2), tau))
    o = pd.Series(out)
    return dict(wrong=float(o.isin(["degraded", "improved"]).mean()), continuous=float((o == "continuous").mean()),
                undecided=float((o == "undecided").mean()))


for b in (0.02, 0.01, 0.05):
    hc = b / g_U if g_U > 0 else math.inf
    hr = b * b / D_U if D_U > 0 else math.inf
    sg = min(hc, hr)
    viol = elig = 0; worst = 0.0
    for s in chk:
        if s - 44 > sg: continue
        w = np.arange(max(s - 3, 0), min(s + 4, D_))
        m, se = cluster_mean_se(w); elig += 1; ex = abs(m - m_ref) - b
        worst = max(worst, abs(m - m_ref)); viol += ex > z95 * se
    Hd = 44 if not np.isfinite(sg) else int(min(44, max(1, math.ceil(sg))))
    r = dict(s_g_const=hc, s_g_rw=hr, s_g=sg, H=Hd, C1_eligible=elig, C1_violations=int(viol),
             C1_rate=viol / elig if elig else None, C1_pass=bool(elig and viol / elig <= 0.10), worst_abs_drift=worst,
             C2_schedule=schedule(Hd, b), C2_never=schedule(None, b), C2_daily=schedule(1, b))
    r["C2_pass"] = bool(r["C2_schedule"]["wrong"] <= 0.10)
    res["budgets"][str(b)] = r
json.dump(res, open(H / "study9_results.json", "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
