"""CAFT-2: Cohort-Anchored Flip Test guard for scoring artefacts.

A reusable conformal guard that tests whether an upgrade's item flips look
like a real capability change. Use it as a pre-verdict guard, not a verdict.
Input is paired item-level right/wrong answers (yA, yB) plus cohort item
difficulties (b), so it works for closed API models and open-weight models
alike; weights are never required. If a harness/scorer change is unknown,
the guard flags the upgrade as pipeline-suspect instead of letting a
capability verdict be issued on artefactual flips.

Example:
    from krisps.caft2 import CAFT2Guard, extract_features

    guard = CAFT2Guard()
    guard.fit(calibration_units)   # list of dicts with "s" key (feature dict)
    decision = guard.decide(test_features)
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
from scipy.special import expit
from scipy.stats import spearmanr

__all__ = [
    "CAFT2Calibrator",
    "CAFT2Features",
    "CAFT2Guard",
    "conf_p",
    "extract_features",
    "fit_theta",
    "fit_transition",
    "rasch_jml",
    "t_break",
    "t_leak",
]

CLIP = (0.005, 0.995)

BREAK_FEATURES = ("C1_tbreak_cond", "C7_neg_lossslope")
LEAK_FEATURES = ("C4_tleak_rasch", "C2_tleak_cond")


# ------------------------------------------------------------------
# Low-level model fits
# ------------------------------------------------------------------
def rasch_jml(Y: np.ndarray, iters: int = 60, min_resp: int = 10) -> np.ndarray:
    """Estimate Rasch item difficulties (JML). Y: models × items; nan = missing."""
    Y = np.asarray(Y, float)
    obs = ~np.isnan(Y)
    keep = obs.sum(0) >= min_resp
    Yk, Ok = np.where(obs, Y, 0.0)[:, keep], obs[:, keep]
    th = np.zeros(Yk.shape[0])
    b = np.zeros(Yk.shape[1])
    for _ in range(iters):
        P = expit(th[:, None] - b[None, :]) * Ok
        W = P * (1 - P)
        th += ((Yk - P) * Ok).sum(1) / np.maximum(W.sum(1), 1e-6)
        th = np.clip(th, -8, 8)
        P = expit(th[:, None] - b[None, :]) * Ok
        W = P * (1 - P)
        b -= ((Yk - P) * Ok).sum(0) / np.maximum(W.sum(0), 1e-6)
        b = np.clip(b - b.mean(), -8, 8)
    out = np.full(Y.shape[1], np.nan)
    out[keep] = b
    return out


def fit_theta(y: np.ndarray, b: np.ndarray, iters: int = 50) -> float:
    th = 0.0
    for _ in range(iters):
        p = expit(th - b)
        w = (p * (1 - p)).sum()
        th = float(np.clip(th + (y - p).sum() / max(w, 1e-6), -8, 8))
    return th


def fit_transition(yA: np.ndarray, yB: np.ndarray, b: np.ndarray, iters: int = 60):
    """ML transition model P(yB=1|yA,b)=sigma(thB - b + kappa*(2yA-1))."""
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


def t_break(y: np.ndarray, p: np.ndarray) -> float:
    p = np.clip(p, *CLIP)
    return float(((p - y) / (1 - p)).sum() / np.sqrt((p / (1 - p)).sum()))


def t_leak(y: np.ndarray, p: np.ndarray) -> float:
    p = np.clip(p, *CLIP)
    return float(((y - p) / p).sum() / np.sqrt(((1 - p) / p).sum()))


def lz(y: np.ndarray, p: np.ndarray) -> float:
    p = np.clip(p, *CLIP)
    l0 = (y * np.log(p) + (1 - y) * np.log(1 - p)).sum()
    e = (p * np.log(p) + (1 - p) * np.log(1 - p)).sum()
    v = (p * (1 - p) * np.log(p / (1 - p)) ** 2).sum()
    return float((l0 - e) / np.sqrt(v))


def _slope(x: np.ndarray, y: np.ndarray) -> float:
    if y.sum() == 0 or y.sum() == len(y):
        return 0.0
    X = np.column_stack([np.ones_like(x), (x - x.mean()) / (x.std() + 1e-9)])
    beta = np.zeros(2)
    for _ in range(25):
        p = expit(X @ beta)
        W = p * (1 - p)
        H = (X * W[:, None]).T @ X + 1e-4 * np.eye(2)
        beta = np.clip(beta + np.linalg.solve(H, X.T @ (y - p)), -10, 10)
    return float(beta[1])


def conf_p(t: float, cal: np.ndarray) -> float:
    cal = np.asarray(cal)
    return float((1 + (cal >= t).sum()) / (len(cal) + 1))


# ------------------------------------------------------------------
# Feature extraction
# ------------------------------------------------------------------
def extract_features(yA: np.ndarray, yB: np.ndarray, b: np.ndarray) -> dict[str, float]:
    """Compute all CAFT-2 candidate + baseline features for one upgrade pair."""
    f: dict[str, float] = {}
    _, kap, _, p = fit_transition(yA, yB, b)
    f["C1_tbreak_cond"] = t_break(yB, p)
    f["C2_tleak_cond"] = t_leak(yB, p)

    thA = fit_theta(yA, b)
    thB = fit_theta(yB, b)
    pA = expit(thA - b)
    pB = expit(thB - b)
    f["C3_tbreak_rasch"] = t_break(yB, pB)
    f["C4_tleak_rasch"] = t_leak(yB, pB)

    q = np.quantile(b, [0.2, 0.8])
    easy = b <= q[0]
    hard = b >= q[1]
    a1 = yA == 1
    a0 = yA == 0
    f["C5_easyloss"] = float((a1 & easy & (yB == 0)).sum() / max((a1 & easy).sum(), 1))
    f["C6_hardgain"] = float((a0 & hard & (yB == 1)).sum() / max((a0 & hard).sum(), 1))
    f["C7_neg_lossslope"] = -_slope(b[a1], (yB[a1] == 0).astype(float)) if a1.sum() > 20 else 0.0
    f["C8_gainslope"] = _slope(b[a0], (yB[a0] == 1).astype(float)) if a0.sum() > 20 else 0.0

    flips = (yA != yB).astype(float)
    f["C9_neg_spearman_flip_absb"] = -float(spearmanr(np.abs(b - thB), flips).statistic) if flips.std() > 0 else 0.0

    rA, rB = yA - pA, yB - pB
    f["C11_neg_residcorr"] = -float(np.corrcoef(rA, rB)[0, 1]) if rA.std() > 0 and rB.std() > 0 else 0.0
    f["C12_swap_kappa"] = -kap
    f["B6_lzB"] = -lz(yB, pB)
    f["B1_dacc"] = abs(float(yB.mean() - yA.mean()))

    lossrate = (a1 & (yB == 0)).sum() / max(a1.sum(), 1)
    f["C13_easyloss_ratio"] = f["C5_easyloss"] / max(lossrate, 1e-3)
    gainrate = (a0 & (yB == 1)).sum() / max(a0.sum(), 1)
    f["C14_hardgain_ratio"] = f["C6_hardgain"] / max(gainrate, 1e-3)

    b01 = ((yA == 1) & (yB == 0)).sum()
    b10 = ((yA == 0) & (yB == 1)).sum()
    f["B2_mcnemar"] = abs(b01 - b10) / np.sqrt(max(b01 + b10, 1))

    return f


# ------------------------------------------------------------------
# Data classes
# ------------------------------------------------------------------
@dataclass
class CAFT2Features:
    """Container for extracted CAFT-2 features."""
    values: dict[str, float] = field(default_factory=dict)

    def __getitem__(self, key: str) -> float:
        return self.values[key]

    def keys(self):
        return self.values.keys()


# ------------------------------------------------------------------
# Conformal calibrator
# ------------------------------------------------------------------
class CAFT2Calibrator:
    """Conformal calibrator using side-combined CAFT-2 scores."""

    def __init__(self, alpha: float = 0.05) -> None:
        self.alpha = alpha
        self._cal_break: np.ndarray | None = None
        self._cal_leak: np.ndarray | None = None

    def fit(self, calibration_scores: Sequence[Mapping[str, float]]) -> None:
        if not calibration_scores:
            raise ValueError("At least one calibration score is required.")

        feature_names = calibration_scores[0].keys()
        calibration_values = {
            name: np.array([score[name] for score in calibration_scores])
            for name in feature_names
        }
        cal_break = np.array([
            self._side_score(score, BREAK_FEATURES, calibration_values)
            for score in calibration_scores
        ])
        cal_leak = np.array([
            self._side_score(score, LEAK_FEATURES, calibration_values)
            for score in calibration_scores
        ])
        self._cal_break = cal_break
        self._cal_leak = cal_leak

    @staticmethod
    def _side_score(s: Mapping[str, float], cols: tuple[str, ...], cal_scores_vals: dict[str, np.ndarray]) -> float:
        return float(np.mean([(cal_scores_vals[c] < s[c]).mean() for c in cols]))

    def decide(self, test_scores: Mapping[str, float]) -> dict[str, Any]:
        if self._cal_break is None or self._cal_leak is None:
            raise RuntimeError("Calibrator not fitted. Call fit() first.")

        cb = self._side_score(test_scores, BREAK_FEATURES, {c: self._cal_break for c in BREAK_FEATURES})
        cl = self._side_score(test_scores, LEAK_FEATURES, {c: self._cal_leak for c in LEAK_FEATURES})
        pb = conf_p(cb, self._cal_break)
        pl = conf_p(cl, self._cal_leak)
        return {
            "CAFT2": 2 * min(pb, pl) <= self.alpha,
            "attr": "break" if pb <= pl else "leak",
            "p_break": pb,
            "p_leak": pl,
        }


# ------------------------------------------------------------------
# High-level guard
# ------------------------------------------------------------------
class CAFT2Guard:
    """CAFT-2 artefact guard. Calibrate on training units, then decide on test units.

    Example:
        guard = CAFT2Guard(alpha=0.05)
        guard.fit(calibration_units)   # list of dicts with "s" key
        decision = guard.decide(test_feature_dict)
    """

    def __init__(self, alpha: float = 0.05) -> None:
        self.calibrator = CAFT2Calibrator(alpha=alpha)

    def fit(self, calibration_units: Sequence[Mapping[str, Any]]) -> None:
        """calibration_units: list of dicts, each with "s" key holding feature dict."""
        scores = [u["s"] for u in calibration_units]
        self.calibrator.fit(scores)

    def decide(self, test_features: Mapping[str, float]) -> dict[str, Any]:
        """test_features: feature dict from extract_features()."""
        return self.calibrator.decide(test_features)
