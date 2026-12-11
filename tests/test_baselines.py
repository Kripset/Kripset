import numpy as np

from reference_integrity.baselines import static_baseline, workload_conditioned
from reference_integrity.evaluation import binary_metrics
from reference_integrity.experiment import simulate_scenario


def test_monitors_receive_no_ground_truth_labels():
    observations, _truth = simulate_scenario("capability_loss", seed=7, pre_tasks=80, post_tasks=40)
    assert "capability_degraded" not in observations
    assert len(static_baseline(observations, 80).predictions) == 40
    assert len(workload_conditioned(observations, 80).predictions) == 40


def test_binary_metrics_perfect_predictions():
    metrics = binary_metrics(np.array([False, True]), np.array([False, True]))
    assert metrics["recall"] == 1.0
    assert metrics["false_positive_rate"] == 0.0
