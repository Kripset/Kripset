"""Reproducible synthetic Route-2 benchmark for the equation-driven RSR core.

The first benchmark isolates the zero-forcing-offset linear case. It compares
the RSR alteration-centred estimate/set with the adapted state and cohort level
comparators. It is a synthetic mechanism check, not cloud trace validation.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np

from .rsr import (
    alteration_scores,
    finite_sample_upper_quantile,
    route2_centered_estimate,
    route2_centered_set,
    route2_offset_aware_estimate,
    route2_offset_aware_set,
)


def _stable_matrix(rng: np.random.Generator, dimension: int) -> np.ndarray:
    diagonal = 1.6 * np.eye(dimension)
    perturbation = 0.08 * rng.normal(size=(dimension, dimension))
    matrix = -(diagonal + perturbation)
    while np.max(np.linalg.eigvals(matrix).real) >= -0.4:
        perturbation = 0.08 * rng.normal(size=(dimension, dimension))
        matrix = -(diagonal + perturbation)
    return matrix


def _unit_matrix(rng: np.random.Generator, dimension: int) -> np.ndarray:
    matrix = rng.normal(size=(dimension, dimension))
    return matrix / np.linalg.norm(matrix, ord=2)


def _draw_person(rng: np.random.Generator, common: np.ndarray, personal_scale: float,
                 forcing_offset_scale: float) -> dict:
    dimension = common.shape[0]
    while True:
        healthy = _stable_matrix(rng, dimension)
        personal = personal_scale * _unit_matrix(rng, dimension)
        alteration = common + personal
        altered = healthy + alteration
        if np.max(np.linalg.eigvals(altered).real) < -0.05:
            break
    healthy_forcing = rng.normal(0.8, 0.2, size=dimension)
    offset = forcing_offset_scale * rng.normal(size=dimension)
    healthy_state = -np.linalg.solve(healthy, healthy_forcing)
    altered_state = -np.linalg.solve(altered, healthy_forcing + offset)
    return {"A": healthy, "A_prime": altered, "g": healthy_forcing,
            "g_prime": healthy_forcing + offset, "D": alteration, "b": offset,
            "m0": healthy_state, "ma": altered_state}


def run_replicate(*, seed: int, dimension: int, estimation_cohort: int,
                  calibration_cohort: int, targets: int, common_share: float,
                  alteration_scale: float, miscoverage: float,
                  forcing_offset_scale: float = 0.0) -> list[dict]:
    if dimension < 1 or min(estimation_cohort, calibration_cohort, targets) < 2:
        raise ValueError("dimension must be positive and all cohort sizes at least 2")
    if not 0 <= common_share <= 1 or alteration_scale < 0:
        raise ValueError("common_share must be in [0,1] and alteration_scale nonnegative")
    rng = np.random.default_rng(seed)
    common_direction = _unit_matrix(rng, dimension)
    common = alteration_scale * np.sqrt(common_share) * common_direction
    personal_scale = alteration_scale * np.sqrt(1.0 - common_share)
    estimation = [_draw_person(rng, common, personal_scale, forcing_offset_scale)
                  for _ in range(estimation_cohort)]
    calibration = [_draw_person(rng, common, personal_scale, forcing_offset_scale)
                   for _ in range(calibration_cohort)]
    dbar = np.mean([person["D"] for person in estimation], axis=0)
    bbar = np.mean([person["b"] for person in estimation], axis=0)
    calibration_scores = alteration_scores(
        np.asarray([person["D"] for person in calibration]), dbar
    )
    epsilon = finite_sample_upper_quantile(calibration_scores, miscoverage)
    epsilon_joint = finite_sample_upper_quantile(calibration_scores, miscoverage / 2.0)
    forcing_scores = np.asarray([
        np.linalg.norm(person["b"] - bbar) for person in calibration
    ])
    epsilon_g = finite_sample_upper_quantile(forcing_scores, miscoverage / 2.0)
    healthy_population = np.median(np.asarray([person["m0"] for person in estimation]), axis=0)
    cohort_shift = np.mean(np.asarray([person["m0"] - person["ma"] for person in estimation]), axis=0)

    records = []
    for target_id in range(targets):
        person = _draw_person(rng, common, personal_scale, forcing_offset_scale)
        current = person["ma"]
        estimates = {
            "adapted_state": current,
            "healthy_cohort_median": healthy_population,
            "cohort_mean_shift": current + cohort_shift,
            "rsr_route2_zero_offset": route2_centered_estimate(
                person["A_prime"], person["g_prime"], dbar
            ),
            "rsr_route2_offset_aware": route2_offset_aware_estimate(
                person["A_prime"], person["g_prime"], dbar, bbar
            ),
        }
        set_metrics = {}
        try:
            candidate_set = route2_centered_set(
                person["A_prime"], person["g_prime"], dbar, epsilon
            )
            set_metrics["rsr_route2_zero_offset"] = (
                candidate_set.bounded,
                candidate_set.contains(person["m0"]),
                float(
                2.0 * np.sqrt(max(candidate_set.radius_squared, 0.0)
                              * np.linalg.eigvalsh(np.linalg.inv(candidate_set.shape)).max())
                / max(np.linalg.norm(person["m0"]), 1e-12)
                ),
            )
        except ValueError:
            set_metrics["rsr_route2_zero_offset"] = (False, False, float("nan"))
        try:
            offset_set = route2_offset_aware_set(
                person["A_prime"], person["g_prime"], dbar, bbar,
                epsilon_joint, epsilon_g
            )
            bound_radius = offset_set.bounded_radius
            set_metrics["rsr_route2_offset_aware"] = (
                offset_set.bounded,
                offset_set.contains(person["m0"]),
                2.0 * bound_radius / max(np.linalg.norm(person["m0"]), 1e-12),
            )
        except ValueError:
            set_metrics["rsr_route2_offset_aware"] = (False, False, float("nan"))
        for method, estimate in estimates.items():
            is_bounded, contains_truth, set_width_relative = set_metrics.get(
                method, (np.nan, np.nan, np.nan)
            )
            records.append({
                "seed": seed,
                "common_share": common_share,
                "forcing_offset_scale": forcing_offset_scale,
                "target": target_id,
                "method": method,
                "relative_reference_error": float(
                    np.linalg.norm(estimate - person["m0"])
                    / max(np.linalg.norm(person["m0"]), 1e-12)
                ),
                "set_bounded": is_bounded,
                "set_contains_reference": contains_truth,
                "set_relative_diameter_bound": set_width_relative,
                "calibrated_alteration_spread": epsilon,
                "joint_calibrated_alteration_spread": epsilon_joint,
                "calibrated_forcing_spread": epsilon_g,
                "true_alteration_spread": float(np.linalg.norm(person["D"] - dbar, ord=2)),
            })
    return records


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _median(values: list[float]) -> float:
    finite = np.asarray([value for value in values if np.isfinite(value)], dtype=float)
    return float(np.median(finite)) if len(finite) else float("nan")


def _mean(values: list[float]) -> float:
    finite = np.asarray([value for value in values if np.isfinite(value)], dtype=float)
    return float(np.mean(finite)) if len(finite) else float("nan")


def _quantile(values: list[float], probability: float) -> float:
    finite = np.asarray([value for value in values if np.isfinite(value)], dtype=float)
    return float(np.quantile(finite, probability)) if len(finite) else float("nan")


def run_benchmark(config: dict, output: Path) -> tuple[list[dict], list[dict]]:
    output.mkdir(parents=True, exist_ok=True)
    records = []
    base_seed = int(config.get("seed", 271828))
    shares = tuple(float(value) for value in config.get("common_shares", [0, .25, .5, .75, 1]))
    offsets = tuple(float(value) for value in config.get("forcing_offset_scales", [0]))
    replicates = int(config.get("replicates", 40))
    for share_index, share in enumerate(shares):
        for offset_index, offset in enumerate(offsets):
            for replicate in range(replicates):
                seed = base_seed + 100_000 * share_index + 10_000 * offset_index + replicate
                records.extend(run_replicate(
                    seed=seed,
                    dimension=int(config.get("dimension", 4)),
                    estimation_cohort=int(config.get("estimation_cohort", 200)),
                    calibration_cohort=int(config.get("calibration_cohort", 200)),
                    targets=int(config.get("targets", 200)),
                    common_share=share,
                    alteration_scale=float(config.get("alteration_scale", 0.18)),
                    miscoverage=float(config.get("miscoverage", 0.1)),
                    forcing_offset_scale=offset,
                ))
    _write_csv(output / "rsr_route2_raw.csv", records)
    replicate_groups: dict[tuple, list[dict]] = {}
    for row in records:
        key = (row["seed"], row["common_share"], row["forcing_offset_scale"], row["method"])
        replicate_groups.setdefault(key, []).append(row)
    replicate = []
    for (seed, share, offset, method), rows in replicate_groups.items():
        coverage = [float(row["set_contains_reference"]) for row in rows
                    if isinstance(row["set_contains_reference"], (bool, np.bool_))]
        bounded = [float(row["set_bounded"]) for row in rows
                   if isinstance(row["set_bounded"], (bool, np.bool_))]
        replicate.append({
            "seed": seed, "common_share": share,
            "forcing_offset_scale": offset, "method": method,
            "median_relative_error": float(np.median(
                [row["relative_reference_error"] for row in rows]
            )),
            "set_coverage": float(np.mean(coverage)) if coverage else float("nan"),
            "bounded_fraction": float(np.mean(bounded)) if bounded else float("nan"),
            "median_set_relative_diameter": _median(
                [row["set_relative_diameter_bound"] for row in rows]
            ),
        })
    _write_csv(output / "rsr_route2_replicates.csv", replicate)
    summary_groups: dict[tuple, list[dict]] = {}
    for row in replicate:
        key = (row["common_share"], row["forcing_offset_scale"], row["method"])
        summary_groups.setdefault(key, []).append(row)
    summary = []
    for (share, offset, method), rows in summary_groups.items():
        errors = [row["median_relative_error"] for row in rows]
        coverage = [row["set_coverage"] for row in rows]
        bounded = [row["bounded_fraction"] for row in rows]
        diameters = [row["median_set_relative_diameter"] for row in rows]
        summary.append({
            "common_share": share, "forcing_offset_scale": offset, "method": method,
            "median_replicate_error": _median(errors),
            "replicate_error_q10": _quantile(errors, .10),
            "replicate_error_q90": _quantile(errors, .90),
            "mean_set_coverage": _mean(coverage),
            "bounded_fraction": _mean(bounded),
            "median_set_relative_diameter": _median(diameters),
            "replicates": len(rows),
        })
    _write_csv(output / "rsr_route2_summary.csv", summary)
    manifest = {
        "seed": base_seed,
        "replicates": replicates,
        "configuration": config,
        "scope": "synthetic linear Route-2, zero-offset and cohort-offset-aware methods",
        "claims": "descriptive only; no statistical superiority claims are computed",
    }
    (output / "rsr_route2_manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return records, summary


def main(argv: list[str] | None = None) -> None:
    import yaml

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    _, summary = run_benchmark(config, args.output)
    print(f"Wrote {len(summary)} Route-2 summary rows to {args.output}")


if __name__ == "__main__":
    main()
