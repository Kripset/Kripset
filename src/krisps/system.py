"""Synthetic autonomous-service data-generating process."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .domain import Task, TruthLabel
from .interventions import SystemParameters


def process_task(task: Task, parameters: SystemParameters, rng: np.random.Generator, *,
                 environment_pressure: float = 0.0, noise_scale: float = 1.0) -> dict:
    """Generate observables from an explicit toy response model.

    Latency and cost respond to task demand and capacity. Success probability
    responds to capability, complexity and pressure. Configuration bias shifts
    measured quality without being classified as capability loss.
    """
    demand = 0.25 + 0.45 * task.intensity + 0.35 * task.complexity + 0.08 * np.log1p(task.input_size)
    pressure = max(0.0, demand / max(parameters.resource_capacity, 0.1) - 0.65) + environment_pressure
    latency_mean = (0.4 + 1.8 * demand / max(parameters.efficiency, 0.1)) * (1 + 0.8 * pressure)
    latency = max(0.01, float(rng.lognormal(np.log(latency_mean), 0.12 * noise_scale)))
    p_success = float(np.clip(parameters.capability - 0.28 * task.complexity - 0.22 * pressure, 0.01, 0.995))
    success = int(rng.random() < p_success)
    quality = float(np.clip(parameters.capability - 0.18 * task.complexity
                            + parameters.configuration_bias + rng.normal(0, 0.06 * noise_scale), 0, 1))
    resource_cost = max(0.001, demand * (0.35 + 0.65 / max(parameters.efficiency, 0.1))
                        + 0.3 * pressure + rng.normal(0, 0.025 * noise_scale))
    return {"time": task.time, "task_id": task.task_id, "category": task.category,
            "intensity": task.intensity, "complexity": task.complexity,
            "input_size": task.input_size, "latency": latency, "success": success,
            "quality": quality, "resource_cost": resource_cost}


def make_frames(rows: list[dict], truth: list[TruthLabel]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Create separate observation and truth tables to prevent label leakage."""
    return pd.DataFrame(rows), pd.DataFrame([label.__dict__ for label in truth])
