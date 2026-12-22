"""Independent task workload generation."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from .domain import Task

CATEGORIES = ("routine", "reasoning", "tool_use")


def generate_workload(profile: str, n_tasks: int, rng: np.random.Generator, *,
                      change_at: int) -> list[Task]:
    """Generate workload covariates without access to system capability.

    Supported profiles: stable, increasing, spike, complexity_shift,
    composition_shift, bursty, seasonal, and mixed.
    """
    supported = {"stable", "increasing", "spike", "complexity_shift",
                 "composition_shift", "bursty", "seasonal", "mixed"}
    if profile not in supported:
        raise ValueError(f"unknown workload profile {profile!r}; choose from {sorted(supported)}")
    if n_tasks < 1 or not 0 <= change_at < n_tasks:
        raise ValueError("n_tasks must be positive and change_at must be within the run")

    tasks: list[Task] = []
    for t in range(n_tasks):
        post = t >= change_at
        intensity = float(np.clip(rng.normal(0.45, 0.12), 0.05, 0.95))
        complexity = float(np.clip(rng.normal(0.40, 0.15), 0.05, 0.98))
        if profile in {"increasing", "mixed"} and post:
            progress = (t - change_at + 1) / max(1, n_tasks - change_at)
            intensity = float(np.clip(intensity + 0.35 * progress, 0, 1))
        if profile == "spike" and change_at <= t < min(n_tasks, change_at + max(5, n_tasks // 10)):
            intensity = min(1.0, intensity + 0.5)
        if profile in {"complexity_shift", "mixed"} and post:
            complexity = min(1.0, complexity + 0.35)
        if profile == "bursty" and (t // 20) % 2:
            intensity = min(1.0, intensity + 0.4)
        if profile == "seasonal":
            intensity = float(np.clip(intensity + 0.25 * np.sin(2 * np.pi * t / 80), 0, 1))
        probs: Sequence[float] = (0.60, 0.25, 0.15)
        if profile in {"composition_shift", "mixed"} and post:
            probs = (0.25, 0.35, 0.40)
        category = str(rng.choice(CATEGORIES, p=probs))
        category_cost = {"routine": 0.0, "reasoning": 0.2, "tool_use": 0.3}[category]
        complexity = min(1.0, complexity + category_cost)
        tasks.append(Task(t, t, intensity, complexity, float(rng.lognormal(2.0, 0.45)), category))
    return tasks
