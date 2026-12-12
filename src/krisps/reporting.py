"""Small publication-oriented plots for the synthetic benchmark outputs."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def plot_trajectory(observations: pd.DataFrame, change_at: int, title: str, path: Path,
                    window: int = 25) -> None:
    """Plot workload and rolling observed metrics with the known change point."""
    path.parent.mkdir(parents=True, exist_ok=True)
    frame = observations.sort_values("time").set_index("time")
    rolling = frame[["intensity", "complexity", "latency", "success", "quality", "resource_cost"]].rolling(
        window=window, min_periods=max(1, window // 3)
    ).mean()
    fig, axes = plt.subplots(3, 1, figsize=(10, 9), sharex=True, constrained_layout=True)
    axes[0].plot(rolling.index, rolling["intensity"], label="workload intensity")
    axes[0].plot(rolling.index, rolling["complexity"], label="task complexity")
    axes[0].set_ylabel("workload")
    axes[0].legend(loc="best")
    for metric in ("latency", "success", "quality", "resource_cost"):
        axes[1].plot(rolling.index, rolling[metric], label=metric)
    axes[1].set_ylabel("observed metrics")
    axes[1].legend(loc="best", ncol=2)
    axes[2].plot(frame.index, frame["latency"], alpha=0.18, color="tab:blue", label="latency (task)")
    axes[2].plot(rolling.index, rolling["latency"], color="tab:blue", label=f"latency rolling mean ({window})")
    axes[2].set_ylabel("latency")
    axes[2].set_xlabel("task index")
    for axis in axes:
        axis.axvline(change_at, color="black", linestyle="--", linewidth=1, label="change point")
    axes[2].legend(loc="best")
    fig.suptitle(title)
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_comparison(summary: pd.DataFrame, path: Path) -> None:
    """Compare false-positive rate and recall across scenario/method pairs."""
    path.parent.mkdir(parents=True, exist_ok=True)
    scenarios = list(summary["scenario"].drop_duplicates())
    methods = list(summary["method"].drop_duplicates())
    fig, axes = plt.subplots(1, 2, figsize=(13, 5), constrained_layout=True)
    width = 0.8 / max(1, len(methods))
    positions = range(len(scenarios))
    for i, method in enumerate(methods):
        rows = summary.set_index(["scenario", "method"])
        fpr = [rows.loc[(scenario, method), "fpr_mean"] for scenario in scenarios]
        recall = [rows.loc[(scenario, method), "recall_mean"] for scenario in scenarios]
        offset = (i - (len(methods) - 1) / 2) * width
        axes[0].bar([p + offset for p in positions], fpr, width=width, label=method)
        axes[1].bar([p + offset for p in positions], recall, width=width, label=method)
    axes[0].set_title("False-positive rate")
    axes[1].set_title("Recall for capability loss")
    for axis in axes:
        axis.set_xticks(list(positions), scenarios, rotation=35, ha="right")
        axis.set_ylim(0, 1)
        axis.legend()
    fig.suptitle("Synthetic baseline comparison — exploratory, not validation")
    fig.savefig(path, dpi=150)
    plt.close(fig)
