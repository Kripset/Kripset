"""Three-way capability verdicts and their multiplicity control.

Provenance (see docs/NEW_MATHS.md):

* RSR-derived (Definition B verdict layer, RSR Prop. 8(c) logic, spec v2.1,
  PROOF_AUDIT Claim 2): the single-unit rule ``verdict``.
* NEW: decision p-value ``qval`` (Def. N1), Sidak levels (Cor. N1a),
  clear-then-share ``proc_cts`` (Def./Thm N3, the default family-wise
  procedure, decided 2026-12-12), false-verdict-rate step-up ``proc_fvr``
  (Thm N4, not the default), decided-probability ceiling
  ``ceiling_decide_prob`` (Thm N5b), unseen set-valued reference
  ``verdict_unseen_reference`` (Thm N6, extends RSR Prop. 8(c)).
* ``proc_holm3`` is plain Holm on q. It is NOT valid for three-way verdicts
  (Prop. N2) and is kept only as a comparator.

Verdict codes: 0 = undecided (U), 1 = worse (D), 2 = better (I),
3 = no change (C).
"""
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

D, I, C, U = "D", "I", "C", "U"
LAB = {0: U, 1: D, 2: I, 3: C}


def A_fun(t, r):
    """A(t) = Phi(-t) + Phibar(2r + t): size at G=+-tau of the |Y|>tau+t*sigma test."""
    return norm.cdf(-t) + norm.sf(2 * r + t)


def c_of(r, a):
    """c(tau/sigma; a): root of Phi(-c)+Phibar(2r+c)=a (PROOF_AUDIT 2.1)."""
    r = np.asarray(r, float)
    out = np.empty_like(r)
    for i, ri in np.ndenumerate(r):
        target = ri
        out[i] = brentq(lambda t, ratio=target: A_fun(t, ratio) - a, norm.isf(a) - 1e-9, norm.isf(a / 2) + 1e-9)
    return out


def verdict(Y, s, tau, a):
    """Single-unit rule at level a. Returns code 0=U,1=D,2=I,3=C (vectorised)."""
    Y = np.asarray(Y, float); s = np.asarray(s, float)
    a = np.broadcast_to(np.asarray(a, float), Y.shape)
    out = np.zeros(Y.shape, int)
    ok = s > 0  # sigma=0 -> undecided (PROOF_AUDIT fix 5)
    r = np.where(ok, tau / np.where(ok, s, 1), 0)
    c = np.array([c_of(ri, ai) if o else np.inf for ri, ai, o in zip(r.ravel(), a.ravel(), ok.ravel())]).reshape(Y.shape)
    z = norm.isf(a)
    cs = np.where(ok, np.where(np.isfinite(c), c, 0) * s, np.inf)
    out[ok & (Y < -tau - cs)] = 1
    out[ok & (Y > tau + cs)] = 2
    out[ok & (np.abs(Y) < tau - z * s)] = 3
    return out


def qval(Y, s, tau):
    """NEW Def. N1: decision p-value q = inf{a: V(a) != U}, with its label.

    D possible iff a > A(t, r), t = (-Y - tau)/s ; I iff a > A((Y - tau)/s, r);
    C iff a > Phibar((tau - |Y|)/s).
    """
    Y = np.asarray(Y, float); s = np.asarray(s, float)
    q = np.ones(Y.shape); lab = np.zeros(Y.shape, int)
    ok = s > 0
    ss = np.where(ok, s, 1.0)
    r = tau / ss
    tD = (-Y - tau) / ss; tI = (Y - tau) / ss
    qD = np.where(tD > 0, A_fun(tD, r), 1.0)
    qI = np.where(tI > 0, A_fun(tI, r), 1.0)
    qC = np.where(np.abs(Y) < tau, norm.sf((tau - np.abs(Y)) / ss), 1.0)
    stack = np.stack([np.ones_like(qD), qD, qI, qC])
    lab = np.argmin(stack, axis=0)
    q = np.min(stack, axis=0)
    q = np.where(ok, q, 1.0); lab = np.where(ok & (q < 1), lab, 0)
    return q, lab


def truth_label(G, tau):
    G = np.asarray(G, float)
    return np.where(G < -tau, 1, np.where(G > tau, 2, 3))


# ---------- multiplicity procedures (all take q, lab arrays of shape (..., K)) ----------

def sidak_level(alpha, K):
    """NEW Cor. N1a: per-unit level giving worst-case family error exactly alpha."""
    return 1 - (1 - alpha) ** (1 / K)


def proc_fixed(q, lab, level):
    """Separable rule at per-unit level (Bonferroni: alpha/K; Sidak: 1-(1-alpha)^(1/K))."""
    return np.where(q <= level, lab, 0)


def proc_holm3(q, lab, alpha):
    """Naive Holm step-down on q (NOT valid in general: NEW Prop. N2). Reference only."""
    K = q.shape[-1]
    order = np.argsort(q, axis=-1)
    qs = np.take_along_axis(q, order, -1)
    thr = alpha / (K - np.arange(K))
    passed = np.cumprod(qs <= thr, axis=-1).astype(bool)
    dec_sorted = passed
    dec = np.zeros_like(passed)
    np.put_along_axis(dec, order, dec_sorted, -1)
    return np.where(dec, lab, 0)


def proc_cts(q, lab, alpha, ell=None):
    """NEW Def. N3, clear-then-share. Clear units: q <= ell. Unclear: decided if q <= (alpha - K*ell)/U."""
    K = q.shape[-1]
    if ell is None:
        ell = alpha / (10 * K)
    clear = q <= ell
    Ucount = K - clear.sum(-1, keepdims=True)
    alpha_p = (alpha - K * ell) / (1 + K * ell)  # NEW Thm N3 budget
    lvl = alpha_p / np.maximum(Ucount, 1)
    dec = clear | (q <= lvl)
    return np.where(dec, lab, 0)


def proc_fvr(q, lab, alpha):
    """NEW Thm N4: BH step-up on q at level alpha (false verdict rate <= alpha under independence)."""
    K = q.shape[-1]
    order = np.argsort(q, axis=-1)
    qs = np.take_along_axis(q, order, -1)
    ok = qs <= alpha * np.arange(1, K + 1) / K
    idx = np.arange(1, K + 1)
    R = np.max(np.where(ok, idx, 0), axis=-1, keepdims=True)
    dec = q <= alpha * R / K
    return np.where(dec, lab, 0)


# ---------- exact single-unit probabilities (for Theorem N1 and Lemma N3) ----------

def region_probs(G, s, tau, a):
    """P(D), P(I), P(C) at level a for Y~N(G,s^2)."""
    r = tau / s
    c = c_of(np.array(r), a).item()
    z = norm.isf(a)
    pD = norm.cdf((-tau - c * s - G) / s)
    pI = norm.sf((tau + c * s - G) / s)
    lo, hi = -tau + z * s, tau - z * s
    pC = max(norm.cdf((hi - G) / s) - norm.cdf((lo - G) / s), 0.0) if hi > lo else 0.0
    return pD, pI, pC


def wrong_prob(G, s, tau, a):
    pD, pI, pC = region_probs(G, s, tau, a)
    if G < -tau:
        return pI + pC
    if G > tau:
        return pD + pC
    return pD + pI


def ceiling_decide_prob(G, s, tau, a):
    """NEW Thm N5: upper bound on P(decided correctly-or-wrongly with the correct label) for ANY
    per-unit procedure whose wrong-verdict prob is <= a at every G. Uses UMP bounds:
      truth D (G<-tau): P(claim D) <= Phi((-tau-G)/s - z_{1-a})  (one-sided UMP, Karlin-Rubin)
      truth I: mirror.
      truth C (|G|<=tau): P(claim C) <= P_G(|Y|<Cc), Cc solves P_{tau}(|Y|<Cc)=a (Lehmann UMP
      equivalence test, TSH Thm 3.7.1)."""
    z = norm.isf(a)
    if G < -tau:
        return norm.cdf((-tau - G) / s - z)
    if G > tau:
        return norm.cdf((G - tau) / s - z)
    f = lambda Cc: norm.cdf((Cc - tau) / s) - norm.cdf((-Cc - tau) / s) - a
    if f(1e-12) >= 0:
        Cc = 0.0
    else:
        Cc = brentq(f, 1e-12, tau + 10 * s)
    return norm.cdf((Cc - G) / s) - norm.cdf((-Cc - G) / s)


def verdict_unseen_reference(y_new, s_new, r_lo, r_hi, tau, a):
    """NEW Def. N6 (Thm N6): verdict against an old score known only as [r_lo, r_hi].

    Wrong-verdict probability <= a + alpha_J when [r_lo, r_hi] contains the old
    accuracy with probability >= 1 - alpha_J (RSR Prop. 8(c) argument).
    """
    if not s_new > 0:
        return 0
    c = c_of(np.array(tau / s_new), a).item()
    z = norm.isf(a)
    if y_new - r_lo < -tau - c * s_new:
        return 1
    if y_new - r_hi > tau + c * s_new:
        return 2
    if (y_new - r_lo < tau - z * s_new) and (y_new - r_hi > -tau + z * s_new):
        return 3
    return 0
