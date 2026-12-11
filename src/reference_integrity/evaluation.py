"""Detection metrics for post-change flags against hidden synthetic truth."""

from __future__ import annotations

import numpy as np


def binary_metrics(actual: np.ndarray, predicted: np.ndarray) -> dict[str, float | int]:
    """Return confusion counts, precision/recall/F1, and false-positive rate."""
    actual, predicted = np.asarray(actual, dtype=bool), np.asarray(predicted, dtype=bool)
    if actual.shape != predicted.shape:
        raise ValueError("actual and predicted arrays must have identical shapes")
    tp, fp = int(np.sum(actual & predicted)), int(np.sum(~actual & predicted))
    tn, fn = int(np.sum(~actual & ~predicted)), int(np.sum(actual & ~predicted))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn, "precision": precision,
            "recall": recall, "f1": f1,
            "false_positive_rate": fp / (fp + tn) if fp + tn else 0.0}


def detection_delay(actual: np.ndarray, predicted: np.ndarray) -> float:
    """Tasks from first true degradation to first alert; NaN if never detected."""
    true_idx = np.flatnonzero(np.asarray(actual, dtype=bool))
    alert_idx = np.flatnonzero(np.asarray(predicted, dtype=bool))
    if not len(true_idx):
        return float("nan")
    later = alert_idx[alert_idx >= true_idx[0]]
    return float(later[0] - true_idx[0]) if len(later) else float("nan")


def bootstrap_mean_interval(values: np.ndarray, seed: int = 0, resamples: int = 2000,
                            confidence: float = 0.95) -> tuple[float, float]:
    """Percentile interval over independent replicate-level scores."""
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if not len(values):
        return float("nan"), float("nan")
    if not 0 < confidence < 1 or resamples < 1:
        raise ValueError("confidence must be in (0, 1) and resamples must be positive")
    rng = np.random.default_rng(seed)
    draws = rng.choice(values, size=(resamples, len(values)), replace=True).mean(axis=1)
    alpha = (1 - confidence) / 2
    low, high = np.quantile(draws, [alpha, 1 - alpha])
    return float(low), float(high)
