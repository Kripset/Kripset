"""Cohort-Anchored Flip Test (CAFT) and baselines. See PREREG_DETECTOR.md.

NEW: cohort-anchored transition model (Def D2), directional conditional-fit
scores (Def D3), CAFT decision (Def D4). Baselines B1-B7 as pre-registered.
"""
import numpy as np
from scipy.special import expit, logit

CLIP = (0.005, 0.995)


# ---------- Def D1: Rasch difficulties from a cohort (JML) ----------
def rasch_jml(Y, iters=60, min_resp=10):
    """Y: models x items array with nan for missing. Returns b (nan for dropped items)."""
    Y = np.asarray(Y, float)
    obs = ~np.isnan(Y)
    keep = obs.sum(0) >= min_resp
    Yk, Ok = np.where(obs, Y, 0.0)[:, keep], obs[:, keep]
    th = np.zeros(Yk.shape[0]); b = np.zeros(Yk.shape[1])
    for _ in range(iters):
        P = expit(th[:, None] - b[None, :]) * Ok
        W = P * (1 - P)
        th += ((Yk - P) * Ok).sum(1) / np.maximum(W.sum(1), 1e-6)
        th = np.clip(th, -8, 8)
        P = expit(th[:, None] - b[None, :]) * Ok
        W = P * (1 - P)
        b -= ((Yk - P) * Ok).sum(0) / np.maximum(W.sum(0), 1e-6)
        b = np.clip(b - b.mean(), -8, 8)
    out = np.full(Y.shape[1], np.nan); out[keep] = b
    return out


def fit_theta(y, b, iters=50):
    th = 0.0
    for _ in range(iters):
        p = expit(th - b); w = (p * (1 - p)).sum()
        th = float(np.clip(th + (y - p).sum() / max(w, 1e-6), -8, 8))
    return th


# ---------- Def D2: transition model ----------
def fit_transition(yA, yB, b, iters=60):
    """ML for P(yB=1|yA,b)=sigma(thB - b + kappa*(2yA-1)). Returns thB, kappa, se_kappa, p."""
    X = np.column_stack([np.ones_like(b), 2 * yA - 1.0])
    beta = np.zeros(2)
    for _ in range(iters):
        p = expit(X @ beta - b)
        W = p * (1 - p)
        H = (X * W[:, None]).T @ X + 1e-6 * np.eye(2)
        g = X.T @ (yB - p)
        step = np.linalg.solve(H, g)
        beta = np.clip(beta + step, -12, 12)
        if np.abs(step).max() < 1e-8:
            break
    p = expit(X @ beta - b)
    H = (X * (p * (1 - p))[:, None]).T @ X + 1e-6 * np.eye(2)
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return beta[0], beta[1], se[1], p


# ---------- Def D3: directional scores ----------
def t_break(y, p):
    p = np.clip(p, *CLIP)
    return ((p - y) / (1 - p)).sum() / np.sqrt((p / (1 - p)).sum())


def t_leak(y, p):
    p = np.clip(p, *CLIP)
    return ((y - p) / p).sum() / np.sqrt(((1 - p) / p).sum())


def caft_scores(yA, yB, b):
    _, kap, _, p = fit_transition(yA, yB, b)
    return {"break": t_break(yB, p), "leak": t_leak(yB, p), "swap": -kap}


# ---------- Def D4: conformal decision ----------
def conf_p(t, cal):
    cal = np.asarray(cal)
    return (1 + (cal >= t).sum()) / (len(cal) + 1)


def caft_decide(scores, cal, alpha=0.05):
    ps = {k: conf_p(scores[k], cal[k]) for k in ("break", "leak", "swap")}
    k = min(ps, key=ps.get)
    return 3 * ps[k] <= alpha, k, ps


# ---------- Baselines ----------
def lz(y, p):
    p = np.clip(p, *CLIP)
    l0 = (y * np.log(p) + (1 - y) * np.log(1 - p)).sum()
    e = (p * np.log(p) + (1 - p) * np.log(1 - p)).sum()
    v = (p * (1 - p) * np.log(p / (1 - p)) ** 2).sum()
    return (l0 - e) / np.sqrt(v)


def page_hinkley(x, delta=0.005):
    # two-sided max PH statistic
    m = np.cumsum(x) / np.arange(1, len(x) + 1)
    up = np.cumsum(x - m - delta); dn = np.cumsum(m - x - delta)
    return max((up - np.minimum.accumulate(up)).max(), (dn - np.minimum.accumulate(dn)).max())


def cusum(x, p0):
    s = x - p0
    c = np.cumsum(s)
    return max((c - np.minimum.accumulate(c)).max(), (np.maximum.accumulate(c) - c).max())


def cp_lr(x):
    """max over split points of Bernoulli likelihood-ratio for one mean change."""
    n = len(x); c = np.cumsum(x); k = np.arange(1, n)
    s1 = c[:-1]; s2 = c[-1] - s1
    def ll(s, m):
        q = np.clip(s / m, 1e-12, 1 - 1e-12)
        return s * np.log(q) + (m - s) * np.log(1 - q)
    q0 = np.clip(c[-1] / n, 1e-12, 1 - 1e-12)
    l0 = c[-1] * np.log(q0) + (n - c[-1]) * np.log(1 - q0)
    return float((ll(s1, k) + ll(s2, n - k) - l0).max())


def baseline_scores(yA, yB, b, rng):
    n = len(yA)
    d = abs(yB.mean() - yA.mean())
    b01 = ((yA == 1) & (yB == 0)).sum(); b10 = ((yA == 0) & (yB == 1)).sum()
    mcn = abs(b01 - b10) / np.sqrt(max(b01 + b10, 1))
    order = rng.permutation(n)
    x = np.concatenate([yA[order], yB[order]]).astype(float)
    thA = fit_theta(yA, b); thB = fit_theta(yB, b)
    lzA = lz(yA, expit(thA - b)); lzB = lz(yB, expit(thB - b))
    return {"B1_dacc": d, "B2_mcnemar": mcn, "B3_pagehinkley": page_hinkley(x),
            "B4_cusum": cusum(x, yA.mean()), "B5_cplr": cp_lr(x),
            "B6_lzB": -lzB, "B7_dlz": lzA - lzB}
