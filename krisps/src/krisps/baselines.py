"""Baseline monitoring comparators; no ground-truth columns are accepted."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

METRICS = ("latency", "success", "quality", "resource_cost")
WORKLOAD = ("intensity", "complexity", "input_size", "category")


@dataclass
class MonitorResult:
    predictions: pd.DataFrame
    model_name: str


def _scale(frame: pd.DataFrame, metric: str) -> float:
    return max(float(frame[metric].std(ddof=1)), 1e-6)


def static_baseline(observations: pd.DataFrame, calibration_end: int,
                    threshold: float = 3.0) -> MonitorResult:
    """Flag deviations from fixed pre-change means/SDs, one row per task."""
    _validate(observations, calibration_end)
    calibration = observations[observations.time < calibration_end]
    post = observations[observations.time >= calibration_end].copy()
    zscores = []
    for metric in METRICS:
        center, scale = float(calibration[metric].mean()), _scale(calibration, metric)
        zscores.append(np.abs((post[metric].to_numpy() - center) / scale))
    post["score"] = np.max(np.vstack(zscores), axis=0)
    post["alert"] = post.score > threshold
    return MonitorResult(post[["time", "score", "alert"]], "static")


def workload_conditioned(observations: pd.DataFrame, calibration_end: int,
                         threshold: float = 3.0) -> MonitorResult:
    """Fit pre-change workload regressions; do not read labels/future rows."""
    _validate(observations, calibration_end)
    calibration = observations[observations.time < calibration_end]
    post = observations[observations.time >= calibration_end].copy()
    transformer = ColumnTransformer(
        [("category", OneHotEncoder(handle_unknown="ignore"), ["category"]),
         ("numeric", StandardScaler(), ["intensity", "complexity", "input_size"])],
        remainder="drop",
    )
    scores = []
    for metric in METRICS:
        model = make_pipeline(transformer, LinearRegression())
        model.fit(calibration[list(WORKLOAD)], calibration[metric])
        residual = post[metric].to_numpy() - model.predict(post[list(WORKLOAD)])
        scores.append(np.abs(residual / _scale(calibration, metric)))
    post["score"] = np.max(np.vstack(scores), axis=0)
    post["alert"] = post.score > threshold
    return MonitorResult(post[["time", "score", "alert"]], "workload_conditioned")


def _validate(observations: pd.DataFrame, calibration_end: int) -> None:
    required = {"time", *METRICS, *WORKLOAD}
    missing = required.difference(observations.columns)
    if missing:
        raise ValueError(f"observations missing required columns: {sorted(missing)}")
    if not 0 < calibration_end < len(observations):
        raise ValueError("calibration_end must split calibration and evaluation data")
    forbidden = {"capability_degraded", "structure_changed"}.intersection(observations.columns)
    if forbidden:
        raise ValueError(f"monitor inputs must not include ground-truth labels: {sorted(forbidden)}")
