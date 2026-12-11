"""Paired, seeded experiment runner; observed data and truth are stored apart."""

from __future__ import annotations

from pathlib import Path
import json

import numpy as np
import pandas as pd

from .baselines import static_baseline, workload_conditioned
from .domain import TruthLabel
from .evaluation import binary_metrics, bootstrap_mean_interval, detection_delay
from .interventions import SystemParameters, intervene
from .system import make_frames, process_task
from .workload import generate_workload
from .reporting import plot_comparison, plot_trajectory

SCENARIOS = {
    "none": ("stable", "none"),
    "workload_only": ("increasing", "none"),
    "capability_loss": ("stable", "capability_loss"),
    "capability_gain": ("stable", "capability_gain"),
    "configuration_shift": ("stable", "configuration_shift"),
    "mixed_workload_and_loss": ("increasing", "capability_loss"),
    "composition_shift": ("composition_shift", "none"),
}


def simulate_scenario(name: str, seed: int, pre_tasks: int = 500, post_tasks: int = 500,
                      noise_scale: float = 1.0) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return observation and truth frames for one reproducible synthetic run."""
    if name not in SCENARIOS:
        raise ValueError(f"unknown scenario {name!r}; choose from {sorted(SCENARIOS)}")
    profile, change_kind = SCENARIOS[name]
    n_total = pre_tasks + post_tasks
    rng = np.random.default_rng(seed)
    tasks = generate_workload(profile, n_total, rng, change_at=pre_tasks)
    params = SystemParameters()
    rows: list[dict] = []
    labels: list[TruthLabel] = []
    for task in tasks:
        events = []
        if task.time == pre_tasks:
            params, events = intervene(params, change_kind, task.time)
        rows.append(process_task(task, params, rng, noise_scale=noise_scale))
        labels.append(TruthLabel(
            time=task.time,
            workload_changed=profile != "stable" and task.time >= pre_tasks,
            structure_changed=change_kind != "none" and task.time >= pre_tasks,
            capability_degraded=change_kind == "capability_loss" and task.time >= pre_tasks,
            capability_improved=change_kind == "capability_gain" and task.time >= pre_tasks,
            event_ids=tuple(event.event_id for event in events),
        ))
    return make_frames(rows, labels)


def run_experiments(config: dict, output: Path) -> pd.DataFrame:
    """Run identical seeds/scenarios through both baselines and save evidence."""
    output.mkdir(parents=True, exist_ok=True)
    raw_dir = output / "raw"
    raw_dir.mkdir(exist_ok=True)
    figure_dir = output / "figures"
    figure_dir.mkdir(exist_ok=True)
    seed, reps = int(config["seed"]), int(config["replicates"])
    pre, post = int(config["pre_tasks"]), int(config["post_tasks"])
    threshold = float(config["alert_threshold"])
    scenarios = config.get("scenarios", list(SCENARIOS))
    records: list[dict] = []
    for scenario in scenarios:
        if scenario not in SCENARIOS:
            raise ValueError(f"unknown scenario in config: {scenario}")
        for replicate in range(reps):
            run_seed = seed + 100_003 * list(SCENARIOS).index(scenario) + replicate
            obs, truth = simulate_scenario(scenario, run_seed, pre, post,
                                          float(config.get("noise_scale", 1.0)))
            stem = f"{scenario}-{replicate:04d}"
            obs.to_csv(raw_dir / f"{stem}-observations.csv", index=False)
            truth.to_csv(raw_dir / f"{stem}-truth.csv", index=False)
            if replicate == 0:
                plot_trajectory(obs, pre, f"{scenario}: synthetic trajectory", figure_dir / f"{scenario}-trajectory.png")
            degraded = truth.loc[truth.time >= pre, "capability_degraded"].to_numpy(dtype=bool)
            methods = (static_baseline(obs, pre, threshold),
                       workload_conditioned(obs, pre, threshold))
            for result in methods:
                predicted = result.predictions.alert.to_numpy(dtype=bool)
                metrics = binary_metrics(degraded, predicted)
                metrics.update({"scenario": scenario, "replicate": replicate, "seed": run_seed,
                                "method": result.model_name,
                                "detection_delay": detection_delay(degraded, predicted)})
                records.append(metrics)
    results = pd.DataFrame(records)
    results.to_csv(output / "replicate_metrics.csv", index=False)
    summary = results.groupby(["scenario", "method"], as_index=False).agg(
        fpr_mean=("false_positive_rate", "mean"), recall_mean=("recall", "mean"),
        precision_mean=("precision", "mean"), f1_mean=("f1", "mean"),
        delay_mean=("detection_delay", "mean"), replicates=("replicate", "count"),
    )
    for i, row in summary.iterrows():
        subset = results[(results.scenario == row.scenario) & (results.method == row.method)]
        for metric in ("false_positive_rate", "recall", "precision", "f1"):
            low, high = bootstrap_mean_interval(
                subset[metric].to_numpy(), seed=seed + i * 101 + len(metric)
            )
            summary.loc[i, f"{metric}_ci_low"] = low
            summary.loc[i, f"{metric}_ci_high"] = high
    summary.to_csv(output / "summary.csv", index=False)
    plot_comparison(summary, figure_dir / "method-comparison.png")
    manifest = {"seed": seed, "replicates": reps, "pre_tasks": pre, "post_tasks": post,
                "threshold": threshold, "scenarios": scenarios,
                "note": "Synthetic results only; not operational validation."}
    (output / "run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return summary
