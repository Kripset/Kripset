import numpy as np
import pytest

from krisps.monitoring import (
    CapabilityStatus,
    ReferenceEvolutionLedger,
    ReferenceStatus,
    ReferenceUpdateStatus,
    assess_linear_capability_continuity,
    assess_reference_validity,
    union_bound_miscoverage,
)
from krisps.rsr import Ellipsoid, OffsetBoundedSet, RSRModelError


def ellipsoid(center: float, radius: float = 1.0) -> Ellipsoid:
    return Ellipsoid(
        center=np.array([center]),
        shape=np.array([[1.0]]),
        radius_squared=radius**2,
        alteration_bound=0.2,
        smallest_singular_value=1.0,
    )


def test_reference_validity_is_set_compatibility_with_three_valued_abstention():
    reference_set = ellipsoid(0.0)

    assert assess_reference_validity(
        np.array([0.5]), reference_set, miscoverage_level=0.05
    ).status is ReferenceStatus.VALID
    assert assess_reference_validity(
        np.array([2.0]), reference_set, miscoverage_level=0.05
    ).status is ReferenceStatus.INVALID
    assert assess_reference_validity(
        np.array([0.0]), reference_set, miscoverage_level=0.05,
        premises_satisfied=False,
    ).status is ReferenceStatus.UNDECIDABLE
    assert assess_reference_validity(
        np.array([0.0]),
        Ellipsoid(np.array([0.0]), np.array([[1.0]]), -1.0, 0.2, 1.0),
        miscoverage_level=0.05,
    ).status is ReferenceStatus.UNDECIDABLE
    assert assess_reference_validity(
        np.array([0.0]),
        Ellipsoid(np.array([0.0]), np.array([[0.0]]), 1.0, 0.2, 1.0),
        miscoverage_level=0.05,
    ).status is ReferenceStatus.UNDECIDABLE


def test_validity_reports_set_alpha_without_claiming_verdict_error_bound():
    verdict = assess_reference_validity(
        np.array([0.0]), ellipsoid(0.0), miscoverage_level=0.05
    )

    assert verdict.nominal_miscoverage == pytest.approx(0.05)
    assert "compatible" in verdict.reason


def test_evolution_ledger_accepts_set_compatible_update_within_lifetime_budgets():
    ledger = ReferenceEvolutionLedger.start(
        np.array([0.0]),
        ellipsoid(0.0),
        movement_scales=np.array([1.0]),
        max_cumulative_movement=0.5,
        lifetime_miscoverage_budget=0.15,
        initial_miscoverage_level=0.05,
    )

    result = ledger.propose(
        np.array([0.4]),
        ellipsoid(0.4),
        miscoverage_level=0.05,
    )

    assert result.status is ReferenceUpdateStatus.ADMISSIBLE
    assert result.step_movement == pytest.approx(0.4)
    assert result.cumulative_movement == pytest.approx(0.4)
    assert ledger.current_reference == pytest.approx(np.array([0.4]))


def test_movement_budget_is_checked_before_spending_miscoverage_budget():
    ledger = ReferenceEvolutionLedger.start(
        np.array([0.0]),
        ellipsoid(0.0),
        movement_scales=np.array([1.0]),
        max_cumulative_movement=0.5,
        lifetime_miscoverage_budget=0.2,
        initial_miscoverage_level=0.05,
    )
    first = ledger.propose(
        np.array([0.4]), ellipsoid(0.4), miscoverage_level=0.05
    )
    second = ledger.propose(
        np.array([0.8]), ellipsoid(0.8), miscoverage_level=0.05
    )

    assert first.status is ReferenceUpdateStatus.ADMISSIBLE
    assert second.status is ReferenceUpdateStatus.REJECTED
    assert "cumulative movement budget" in second.reason
    assert ledger.current_reference == pytest.approx(np.array([0.4]))
    assert ledger.cumulative_movement == pytest.approx(0.4)
    assert ledger.cumulative_miscoverage_spent == pytest.approx(0.1)


def test_movement_rejection_takes_precedence_when_both_budgets_are_exceeded():
    ledger = ReferenceEvolutionLedger.start(
        np.array([0.0]),
        ellipsoid(0.0),
        movement_scales=np.array([1.0]),
        max_cumulative_movement=0.5,
        lifetime_miscoverage_budget=0.1,
        initial_miscoverage_level=0.05,
    )

    result = ledger.propose(
        np.array([0.8]), ellipsoid(0.8), miscoverage_level=0.06
    )

    assert result.status is ReferenceUpdateStatus.REJECTED
    assert "cumulative movement budget" in result.reason
    assert result.step_movement == pytest.approx(0.8)
    assert ledger.cumulative_miscoverage_spent == pytest.approx(0.05)


@pytest.mark.parametrize(
    ("next_set", "premises_satisfied"),
    [
        (ellipsoid(0.1), False),
        (Ellipsoid(np.array([0.1]), np.array([[1.0]]), -1.0, 0.2, 1.0), True),
    ],
    ids=["premises-rejected", "set-unavailable"],
)
def test_unevaluated_update_spends_neither_budget(next_set, premises_satisfied):
    ledger = ReferenceEvolutionLedger.start(
        np.array([0.0]),
        ellipsoid(0.0),
        movement_scales=np.array([1.0]),
        max_cumulative_movement=0.5,
        lifetime_miscoverage_budget=0.2,
        initial_miscoverage_level=0.05,
    )

    result = ledger.propose(
        np.array([0.1]),
        next_set,
        miscoverage_level=0.05,
        premises_satisfied=premises_satisfied,
    )

    assert result.status is ReferenceUpdateStatus.UNDETERMINED
    assert ledger.current_reference == pytest.approx(np.array([0.0]))
    assert ledger.cumulative_movement == 0.0
    assert ledger.cumulative_miscoverage_spent == pytest.approx(0.05)


def test_evolution_ledger_abstains_when_lifetime_alpha_budget_would_be_exceeded():
    ledger = ReferenceEvolutionLedger.start(
        np.array([0.0]),
        ellipsoid(0.0),
        movement_scales=np.array([1.0]),
        max_cumulative_movement=1.0,
        lifetime_miscoverage_budget=0.1,
        initial_miscoverage_level=0.05,
    )

    result = ledger.propose(
        np.array([0.1]), ellipsoid(0.1), miscoverage_level=0.06
    )

    assert result.status is ReferenceUpdateStatus.UNDETERMINED
    assert "miscoverage budget" in result.reason
    assert ledger.current_reference == pytest.approx(np.array([0.0]))
    assert ledger.cumulative_miscoverage_spent == pytest.approx(0.05)


def test_evolution_ledger_charges_alpha_for_rejected_compatible_set_check():
    ledger = ReferenceEvolutionLedger.start(
        np.array([0.0]),
        ellipsoid(0.0),
        movement_scales=np.array([1.0]),
        max_cumulative_movement=10.0,
        lifetime_miscoverage_budget=0.2,
        initial_miscoverage_level=0.05,
    )

    result = ledger.propose(
        np.array([3.0]), ellipsoid(0.0), miscoverage_level=0.05
    )

    assert result.status is ReferenceUpdateStatus.REJECTED
    assert ledger.cumulative_miscoverage_spent == pytest.approx(0.1)
    assert ledger.current_reference == pytest.approx(np.array([0.0]))


def test_evolution_ledger_rejects_unvalidated_initial_reference():
    with pytest.raises(RSRModelError, match="initially valid"):
        ReferenceEvolutionLedger.start(
            np.array([2.0]),
            ellipsoid(0.0),
            movement_scales=np.array([1.0]),
            max_cumulative_movement=1.0,
            lifetime_miscoverage_budget=0.2,
            initial_miscoverage_level=0.05,
        )


def test_ellipsoid_capability_interval_uses_exact_support_extrema():
    reference_set = Ellipsoid(
        center=np.zeros(2),
        shape=np.diag([4.0, 1.0]),
        radius_squared=1.0,
        alteration_bound=0.2,
        smallest_singular_value=1.0,
    )
    verdict = assess_linear_capability_continuity(
        current_state=np.array([1.0, 0.0]),
        weights=np.array([1.0, 0.0]),
        reference_set=reference_set,
        tolerance=0.1,
        miscoverage_level=0.05,
    )

    assert verdict.status is CapabilityStatus.CONTINUITY
    assert verdict.gap_lower == pytest.approx(0.5)
    assert verdict.gap_upper == pytest.approx(1.5)
    assert verdict.exact_reference_range is True


def test_capability_interval_certifies_degradation_or_abstains_at_boundary():
    reference_set = ellipsoid(0.0)
    degraded = assess_linear_capability_continuity(
        np.array([-2.0]), np.array([1.0]), reference_set,
        tolerance=0.1, miscoverage_level=0.05,
    )
    boundary = assess_linear_capability_continuity(
        np.array([-1.1]), np.array([1.0]), reference_set,
        tolerance=0.1, miscoverage_level=0.05,
    )

    assert degraded.status is CapabilityStatus.DEGRADATION_CERTIFIED
    assert degraded.gap_upper == pytest.approx(-1.0)
    assert boundary.status is CapabilityStatus.UNDETERMINED
    assert boundary.gap_upper == pytest.approx(-0.1)


def test_offset_set_capability_interval_is_conservative_and_abstains_if_unbounded():
    reference_set = OffsetBoundedSet(
        dynamics=-np.eye(1),
        residual_forcing=np.array([1.0]),
        alteration_bound=0.2,
        forcing_bound=0.05,
    )
    verdict = assess_linear_capability_continuity(
        np.array([1.0]), np.array([1.0]), reference_set,
        tolerance=0.0, miscoverage_level=0.05,
    )
    unbounded = OffsetBoundedSet(
        dynamics=-np.eye(1),
        residual_forcing=np.array([1.0]),
        alteration_bound=1.0,
        forcing_bound=0.05,
    )
    abstention = assess_linear_capability_continuity(
        np.array([1.0]), np.array([1.0]), unbounded,
        tolerance=0.0, miscoverage_level=0.05,
    )

    assert verdict.status is CapabilityStatus.UNDETERMINED
    assert verdict.exact_reference_range is False
    assert verdict.gap_lower <= 0 <= verdict.gap_upper
    assert abstention.status is CapabilityStatus.UNDETERMINED
    assert abstention.gap_lower is None


def test_union_bound_sums_marginal_levels_and_caps_at_one():
    assert union_bound_miscoverage([0.01, 0.02]) == pytest.approx(0.03)
    assert union_bound_miscoverage([0.8, 0.4]) == 1.0
