import numpy as np

from reference_integrity.domain import Task
from reference_integrity.interventions import SystemParameters, intervene
from reference_integrity.system import process_task
from reference_integrity.workload import generate_workload


def test_workload_profiles_do_not_mutate_system_parameters():
    before = SystemParameters()
    generate_workload("increasing", 50, np.random.default_rng(1), change_at=25)
    assert before == SystemParameters()


def test_workload_change_changes_inputs_not_system_capability():
    stable = generate_workload("stable", 100, np.random.default_rng(2), change_at=50)
    shifted = generate_workload("increasing", 100, np.random.default_rng(2), change_at=50)
    assert stable[75].intensity != shifted[75].intensity
    assert SystemParameters().capability == 0.82


def test_capability_intervention_changes_only_capability():
    original = SystemParameters()
    updated, events = intervene(original, "capability_loss", time=10)
    assert updated.capability < original.capability
    assert updated.efficiency == original.efficiency
    assert updated.resource_capacity == original.resource_capacity
    assert len(events) == 1 and events[0].kind == "capability_loss"


def test_task_outputs_include_observables_not_truth_labels():
    task = generate_workload("stable", 1, np.random.default_rng(4), change_at=0)[0]
    result = process_task(task, SystemParameters(), np.random.default_rng(5))
    assert {"latency", "success", "quality", "resource_cost"}.issubset(result)
    assert "capability_degraded" not in result


def test_higher_workload_increases_latency_without_changing_capability():
    low = Task(1, 1, 0.15, 0.2, 10.0, "routine")
    high = Task(2, 2, 0.90, 0.2, 10.0, "routine")
    params = SystemParameters()
    low_result = process_task(low, params, np.random.default_rng(19))
    high_result = process_task(high, params, np.random.default_rng(19))
    assert high_result["latency"] > low_result["latency"]
    assert params.capability == 0.82


def test_capability_loss_reduces_quality_under_identical_task_and_noise():
    task = Task(1, 1, 0.3, 0.2, 10.0, "routine")
    params = SystemParameters()
    degraded, _ = intervene(params, "capability_loss", time=1)
    before = process_task(task, params, np.random.default_rng(31))
    after = process_task(task, degraded, np.random.default_rng(31))
    assert after["quality"] < before["quality"]
