"""Tests for krisps.verdict. Each test names the result it checks (docs/NEW_MATHS.md)."""
import numpy as np
import pytest
from scipy.stats import norm

from krisps.verdict import (
    c_of,
    ceiling_decide_prob,
    proc_cts,
    proc_fixed,
    proc_fvr,
    qval,
    region_probs,
    sidak_level,
    truth_label,
    verdict,
    verdict_unseen_reference,
    wrong_prob,
)

ALPHA, TAU = 0.10, 0.02


def test_c_bounds_proof_audit_2_1():
    for r in [0.1, 0.5, 1, 2, 5]:
        c = c_of(np.array(r), 0.05).item()
        assert norm.isf(0.05) - 1e-9 <= c <= norm.isf(0.025) + 1e-9


def test_qval_matches_rule_lemma_N1():
    rng = np.random.default_rng(0)
    Y = rng.normal(0, 0.05, 2000)
    s = rng.uniform(0.003, 0.05, 2000)
    q, lab = qval(Y, s, TAU)
    for a in [0.001, 0.0125, 0.05, 0.1]:
        assert np.array_equal(verdict(Y, s, TAU, a), np.where(q <= a, lab, 0))


def test_zero_sigma_is_undecided():
    _q, lab = qval(np.array([0.5]), np.array([0.0]), TAU)
    assert lab[0] == 0 and verdict(np.array([0.5]), np.array([0.0]), TAU, 0.1)[0] == 0


def test_single_unit_error_attains_a_at_boundary_claim2():
    for r in [0.5, 1, 2, 4]:
        assert wrong_prob(r, 1.0, r, 0.05) == pytest.approx(0.05, abs=1e-9)
        for G in np.linspace(-r - 5, r + 5, 201):
            assert wrong_prob(G, 1.0, r, 0.05) <= 0.05 + 1e-12


def test_worst_case_family_error_theorem_N1():
    K = 8
    assert 1 - (1 - sidak_level(ALPHA, K)) ** K == pytest.approx(ALPHA)
    assert 1 - (1 - ALPHA / K) ** K == pytest.approx(0.09573, abs=1e-5)


def _mc_family_error(proc, G, tau=4.0, n=200_000, seed=1):
    rng = np.random.default_rng(seed)
    G = np.broadcast_to(G, (n, len(G)))
    Y = G + rng.standard_normal(G.shape)
    q, lab = qval(Y, np.ones_like(Y), tau)
    v = proc(q, lab)
    wrong = (v > 0) & (v != truth_label(G, tau))
    return wrong.any(-1).mean(), ((v > 0).mean())


@pytest.mark.parametrize("G", [
    np.full(8, 4.0),                      # all at +tau
    np.array([4.0] * 2 + [-12.0] * 6),    # 2 at boundary, rest far (CTS frees budget)
    np.array([4.0, -4.0 - 1e-9] * 4),     # alternating boundaries
])
def test_cts_family_error_theorem_N3(G):
    fw, _ = _mc_family_error(lambda q, l: proc_cts(q, l, ALPHA), G)
    assert fw <= ALPHA + 3 * np.sqrt(ALPHA * (1 - ALPHA) / 200_000)


def test_cts_decides_at_least_bonferroni_when_units_are_clear():
    G = np.array([4.0] * 2 + [-12.0] * 6)
    _, d_cts = _mc_family_error(lambda q, l: proc_cts(q, l, ALPHA), G)
    _, d_bon = _mc_family_error(lambda q, l: proc_fixed(q, l, ALPHA / 8), G)
    assert d_cts > d_bon


def test_fvr_controls_false_verdict_rate_theorem_N4():
    rng = np.random.default_rng(2)
    n, K, tau = 100_000, 8, 2.0
    G = np.broadcast_to(np.array([tau] * 4 + [-tau - 8] * 4), (n, K))
    Y = G + rng.standard_normal((n, K))
    q, lab = qval(Y, np.ones_like(Y), tau)
    v = proc_fvr(q, lab, ALPHA)
    dec = v > 0
    V = (dec & (v != truth_label(G, tau))).sum(-1)
    assert (V / np.maximum(dec.sum(-1), 1)).mean() <= ALPHA + 0.003


def test_ceiling_bounds_actual_rule_theorem_N5b():
    for r in [0.5, 2, 4]:
        for G in np.linspace(-r - 4, r + 4, 41):
            pD, pI, pC = region_probs(G, 1.0, r, 0.05)
            assert pD + pI + pC <= 0.05 + ceiling_decide_prob(G, 1.0, r, 0.05) + 1e-9


def test_unseen_reference_error_theorem_N6():
    rng = np.random.default_rng(3)
    a = aJ = 0.025
    p_old, p_new, n = 0.70, 0.68, 400  # gap exactly at -tau: hardest case
    zJ = norm.isf(aJ / 2)
    wrong = 0
    R = 4000
    for _ in range(R):
        po = rng.binomial(n, p_old) / n
        se_o = np.sqrt(po * (1 - po) / n)
        pn = rng.binomial(n, p_new) / n
        s = np.sqrt(pn * (1 - pn) / n)
        v = verdict_unseen_reference(pn, s, po - zJ * se_o, po + zJ * se_o, TAU, a)
        wrong += v in (1, 2)  # truth is "no change" at G = -tau
    assert wrong / R <= a + aJ + 3 * np.sqrt(0.05 * 0.95 / R)


def test_lemma_N3_proven_cases_on_grid():
    """Lemma N3, all cases (truth outside and inside the band): proven in NEW_MATHS.md §4."""
    def probs(G, t, x):
        c = c_of(np.array(t), x).item()
        z = norm.isf(x)
        pD = norm.cdf(-t - c - G)
        pI = norm.sf(t + c - G)
        lo, hi = -t + z, t - z
        pC = np.clip(norm.cdf(hi - G) - norm.cdf(lo - G), 0, None) if hi > lo else 0 * G
        wrong = np.where(G < -t, pI + pC, np.where(G > t, pD + pC, pD + pI))
        return wrong, pD + pI + pC
    for t in [0.2, 1.0, 2.0, 4.0]:
        G = np.linspace(-t - 8, t + 8, 3201)
        for ell in [1e-4, 0.00125, 0.01]:
            eL, dL = probs(G, t, ell)
            for a in [ell, 0.0125, 0.05, 0.1, 0.25]:
                eA, _ = probs(G, t, a)
                assert np.all((eA - eL) - a * (1 - dL) <= a * ell + 1e-12)
