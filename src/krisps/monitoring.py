"""Provisional monitoring decisions derived only from calibrated RSR sets.

These routines implement the research proposal in
``docs/RSR_GROUNDED_MONITORING.md``. They do not turn nominal set coverage into
a general classification-error guarantee for arbitrary operational references.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from enum import Enum

import numpy as np

from krisps.rsr import Ellipsoid, OffsetBoundedSet, RSRModelError, is_hurwitz

ReferenceSet = Ellipsoid | OffsetBoundedSet


class ReferenceStatus(str, Enum):
    """Three-valued set-compatibility status for a declared reference."""

    VALID = "valid"
    INVALID = "invalid"
    UNDECIDABLE = "undecidable"


class ReferenceUpdateStatus(str, Enum):
    """Outcome of the bounded cumulative reference-evolution gate."""

    ADMISSIBLE = "admissible"
    REJECTED = "rejected"
    UNDETERMINED = "undetermined"


class CapabilityStatus(str, Enum):
    """Outcome of a linear capability-gap interval check."""

    CONTINUITY = "continuity"
    DEGRADATION_CERTIFIED = "degradation_certified"
    UNDETERMINED = "undetermined"


@dataclass(frozen=True)
class ReferenceValidityVerdict:
    status: ReferenceStatus
    nominal_miscoverage: float
    reason: str


@dataclass(frozen=True)
class ReferenceUpdateVerdict:
    status: ReferenceUpdateStatus
    nominal_miscoverage: float
    step_movement: float | None
    cumulative_movement: float
    cumulative_miscoverage_spent: float
    reason: str


@dataclass(frozen=True)
class CapabilityIntervalVerdict:
    status: CapabilityStatus
    gap_lower: float | None
    gap_upper: float | None
    tolerance: float
    nominal_miscoverage: float
    exact_reference_range: bool | None
    reason: str


def assess_reference_validity(
    reference: np.ndarray,
    reference_set: ReferenceSet,
    *,
    miscoverage_level: float,
    premises_satisfied: bool = True,
) -> ReferenceValidityVerdict:
    """Classify reference compatibility with a bounded, nonempty RSR set.

    ``VALID`` means only that the reference is in the returned set;
    ``INVALID`` means it is outside. The set's nominal coverage is reported as
    metadata, not as a calibrated error rate for this binary compatibility test.
    Empty/unbounded sets and rejected route premises produce abstention.
    """
    alpha = _validate_miscoverage(miscoverage_level)
    if not premises_satisfied:
        return ReferenceValidityVerdict(
            ReferenceStatus.UNDECIDABLE, alpha, "route premises were rejected"
        )
    unavailable = _set_unavailable_reason(reference_set)
    if unavailable is not None:
        return ReferenceValidityVerdict(ReferenceStatus.UNDECIDABLE, alpha, unavailable)

    candidate = _finite_vector(reference, "reference")
    expected_shape = _reference_dimension(reference_set)
    if candidate.shape != (expected_shape,):
        raise RSRModelError("reference dimension must match the RSR set")
    if reference_set.contains(candidate):
        return ReferenceValidityVerdict(
            ReferenceStatus.VALID, alpha, "reference is compatible with the RSR set"
        )
    return ReferenceValidityVerdict(
        ReferenceStatus.INVALID, alpha, "reference is outside the RSR set"
    )


class ReferenceEvolutionLedger:
    """Gate reference updates with RSR membership and lifetime budgets.

    The initial reference must be set-compatible. Each accepted update must be
    compatible with its next-window RSR set, remain within a predeclared total
    path-movement budget, and fit within a lifetime union-bound miscoverage
    budget. ``movement_scales`` standardizes state dimensions before the path
    length is measured. This prevents an unbounded chain of individually small
    updates under the declared metric; it does not establish causal attribution
    or make arbitrary-reference membership a calibrated classification test.
    """

    def __init__(
        self,
        initial_reference: np.ndarray,
        movement_scales: np.ndarray,
        max_cumulative_movement: float,
        lifetime_miscoverage_budget: float,
        initial_miscoverage_level: float,
    ) -> None:
        initial = _finite_vector(initial_reference, "initial_reference")
        scales = _finite_vector(movement_scales, "movement_scales")
        if scales.shape != initial.shape or np.any(scales <= 0):
            raise RSRModelError("movement_scales must be positive and match the reference")
        movement_budget = float(max_cumulative_movement)
        alpha_budget = float(lifetime_miscoverage_budget)
        alpha = _validate_miscoverage(initial_miscoverage_level)
        if not np.isfinite(movement_budget) or movement_budget < 0:
            raise RSRModelError("max_cumulative_movement must be finite and nonnegative")
        if not np.isfinite(alpha_budget) or not 0 < alpha_budget <= 1:
            raise RSRModelError("lifetime_miscoverage_budget must be in (0, 1]")
        if alpha > alpha_budget:
            raise RSRModelError("initial set exceeds the lifetime miscoverage budget")

        self._current_reference = initial.copy()
        self._movement_scales = scales.copy()
        self._max_cumulative_movement = movement_budget
        self._lifetime_miscoverage_budget = alpha_budget
        self._cumulative_movement = 0.0
        self._cumulative_miscoverage_spent = alpha

    @classmethod
    def start(
        cls,
        initial_reference: np.ndarray,
        initial_reference_set: ReferenceSet,
        *,
        movement_scales: np.ndarray,
        max_cumulative_movement: float,
        lifetime_miscoverage_budget: float,
        initial_miscoverage_level: float,
        premises_satisfied: bool = True,
    ) -> ReferenceEvolutionLedger:
        """Create a ledger only from an initially compatible reference."""
        verdict = assess_reference_validity(
            initial_reference,
            initial_reference_set,
            miscoverage_level=initial_miscoverage_level,
            premises_satisfied=premises_satisfied,
        )
        if verdict.status is not ReferenceStatus.VALID:
            raise RSRModelError(
                "evolution ledger requires an initially valid reference: " + verdict.reason
            )
        return cls(
            initial_reference,
            movement_scales,
            max_cumulative_movement,
            lifetime_miscoverage_budget,
            initial_miscoverage_level,
        )

    @property
    def current_reference(self) -> np.ndarray:
        return self._current_reference.copy()

    @property
    def cumulative_movement(self) -> float:
        return self._cumulative_movement

    @property
    def cumulative_miscoverage_spent(self) -> float:
        return self._cumulative_miscoverage_spent

    @property
    def remaining_miscoverage_budget(self) -> float:
        return max(
            0.0,
            self._lifetime_miscoverage_budget - self._cumulative_miscoverage_spent,
        )

    def propose(
        self,
        proposed_reference: np.ndarray,
        next_reference_set: ReferenceSet,
        *,
        miscoverage_level: float,
        premises_satisfied: bool = True,
    ) -> ReferenceUpdateVerdict:
        """Evaluate and, only if admissible, commit one candidate to the ledger.

        Membership in the next RSR set is the alteration-bound check: for the
        supported sets, the declared dynamics/forcing bounds are already part
        of their membership inequality. Every evaluated bounded-set comparison
        spends its alpha level, including rejected candidates.
        """
        alpha = _validate_miscoverage(miscoverage_level)
        candidate = _finite_vector(proposed_reference, "proposed_reference")
        if candidate.shape != self._current_reference.shape:
            raise RSRModelError("proposed reference dimension changed")
        movement_before = self._cumulative_movement
        alpha_before = self._cumulative_miscoverage_spent

        if not premises_satisfied:
            return self._update_verdict(
                ReferenceUpdateStatus.UNDETERMINED,
                alpha,
                None,
                "route premises were rejected; update was not evaluated",
            )
        unavailable = _set_unavailable_reason(next_reference_set)
        if unavailable is not None:
            return self._update_verdict(
                ReferenceUpdateStatus.UNDETERMINED,
                alpha,
                None,
                unavailable,
            )
        if alpha_before + alpha > self._lifetime_miscoverage_budget + 1e-12:
            return self._update_verdict(
                ReferenceUpdateStatus.UNDETERMINED,
                alpha,
                None,
                "update would exceed the lifetime miscoverage budget",
            )

        # An in-scope set comparison has been made, so charge its alpha whether
        # the candidate is accepted or rejected.
        self._cumulative_miscoverage_spent += alpha
        validity = assess_reference_validity(
            candidate,
            next_reference_set,
            miscoverage_level=alpha,
            premises_satisfied=True,
        )
        if validity.status is ReferenceStatus.INVALID:
            return self._update_verdict(
                ReferenceUpdateStatus.REJECTED,
                alpha,
                None,
                "candidate is outside the next RSR set",
            )

        step_movement = float(
            np.linalg.norm((candidate - self._current_reference) / self._movement_scales)
        )
        proposed_total = movement_before + step_movement
        if proposed_total > self._max_cumulative_movement + 1e-12:
            return self._update_verdict(
                ReferenceUpdateStatus.REJECTED,
                alpha,
                step_movement,
                "candidate exceeds the lifetime cumulative movement budget",
            )

        self._current_reference = candidate.copy()
        self._cumulative_movement = proposed_total
        return self._update_verdict(
            ReferenceUpdateStatus.ADMISSIBLE,
            alpha,
            step_movement,
            "candidate is set-compatible and within both lifetime budgets",
        )

    def _update_verdict(
        self,
        status: ReferenceUpdateStatus,
        alpha: float,
        step_movement: float | None,
        reason: str,
    ) -> ReferenceUpdateVerdict:
        return ReferenceUpdateVerdict(
            status,
            alpha,
            step_movement,
            self._cumulative_movement,
            self._cumulative_miscoverage_spent,
            reason,
        )


def assess_linear_capability_continuity(
    current_state: np.ndarray,
    weights: np.ndarray,
    reference_set: ReferenceSet,
    *,
    tolerance: float,
    miscoverage_level: float,
    premises_satisfied: bool = True,
) -> CapabilityIntervalVerdict:
    """Bound ``C(current)-C(m0)`` for the declared linear functional ``w.T m``.

    Ellipsoids use exact support-function extrema. Offset-bounded sets use a
    conservative Euclidean outer-radius bound. Uncertainty in the supplied
    current state and in ``weights`` is not propagated by this prototype.
    """
    alpha = _validate_miscoverage(miscoverage_level)
    tau = float(tolerance)
    if not np.isfinite(tau) or tau < 0:
        raise RSRModelError("tolerance must be finite and nonnegative")
    if not premises_satisfied:
        return _undetermined_capability(
            tau, alpha, "route premises were rejected", None
        )
    unavailable = _set_unavailable_reason(reference_set)
    if unavailable is not None:
        return _undetermined_capability(tau, alpha, unavailable, None)

    current = _finite_vector(current_state, "current_state")
    capability_weights = _finite_vector(weights, "weights")
    dimension = _reference_dimension(reference_set)
    if current.shape != (dimension,) or capability_weights.shape != (dimension,):
        raise RSRModelError("current_state and weights must match the RSR set dimension")

    reference_range = _linear_reference_range(reference_set, capability_weights)
    if reference_range is None:
        return _undetermined_capability(
            tau, alpha, "linear capability bounds could not be established", None
        )
    reference_min, reference_max, exact = reference_range
    current_capability = float(capability_weights @ current)
    gap_lower = current_capability - reference_max
    gap_upper = current_capability - reference_min
    boundary = -tau
    numerical_tolerance = 1e-12 * max(
        1.0, abs(gap_lower), abs(gap_upper), abs(boundary)
    )
    if gap_lower > boundary + numerical_tolerance:
        status = CapabilityStatus.CONTINUITY
        reason = "the entire capability-gap interval exceeds the degradation tolerance"
    elif gap_upper < boundary - numerical_tolerance:
        status = CapabilityStatus.DEGRADATION_CERTIFIED
        reason = "the entire capability-gap interval is below the degradation tolerance"
    else:
        status = CapabilityStatus.UNDETERMINED
        reason = "the capability-gap interval crosses the decision boundary"
    return CapabilityIntervalVerdict(
        status,
        gap_lower,
        gap_upper,
        tau,
        alpha,
        exact,
        reason,
    )


def union_bound_miscoverage(miscoverage_levels: Iterable[float]) -> float:
    """Return the union-bound sum for already justified marginal error bounds.

    This helper performs only the arithmetic. It does not establish the route
    premises or that any supplied level is a verdict-error guarantee.
    """
    levels = np.asarray(list(miscoverage_levels), dtype=float)
    if levels.ndim != 1 or not np.all(np.isfinite(levels)):
        raise RSRModelError("miscoverage levels must be a finite sequence")
    if np.any(levels <= 0) or np.any(levels >= 1):
        raise RSRModelError("each miscoverage level must be in (0, 1)")
    return min(1.0, float(np.sum(levels)))


def _linear_reference_range(
    reference_set: ReferenceSet,
    weights: np.ndarray,
) -> tuple[float, float, bool] | None:
    if isinstance(reference_set, Ellipsoid):
        try:
            inverse_weight = np.linalg.solve(reference_set.shape, weights)
        except np.linalg.LinAlgError:
            return None
        support_squared = float(weights @ inverse_weight)
        if support_squared < -1e-10:
            return None
        half_width = float(
            np.sqrt(max(0.0, reference_set.radius_squared * support_squared))
        )
        center_value = float(weights @ reference_set.center)
        return center_value - half_width, center_value + half_width, True

    if isinstance(reference_set, OffsetBoundedSet):
        try:
            center = -np.linalg.solve(
                reference_set.dynamics, reference_set.residual_forcing
            )
        except np.linalg.LinAlgError:
            return None
        sigma_min = float(np.linalg.svd(reference_set.dynamics, compute_uv=False)[-1])
        gap = sigma_min - reference_set.alteration_bound
        if gap <= 0:
            return None
        radius = float(
            (
                reference_set.alteration_bound * np.linalg.norm(center)
                + reference_set.forcing_bound
            )
            / gap
        )
        if not np.isfinite(radius):
            return None
        center_value = float(weights @ center)
        half_width = float(np.linalg.norm(weights) * radius)
        return center_value - half_width, center_value + half_width, False
    return None


def _undetermined_capability(
    tolerance: float,
    alpha: float,
    reason: str,
    exact: bool | None,
) -> CapabilityIntervalVerdict:
    return CapabilityIntervalVerdict(
        CapabilityStatus.UNDETERMINED,
        None,
        None,
        tolerance,
        alpha,
        exact,
        reason,
    )


def _set_unavailable_reason(reference_set: ReferenceSet) -> str | None:
    if isinstance(reference_set, Ellipsoid):
        if reference_set.center.ndim != 1 or reference_set.center.size == 0:
            return "ellipsoid dimensions are invalid"
        if reference_set.shape.shape != (
            reference_set.center.size,
            reference_set.center.size,
        ):
            return "ellipsoid dimensions are invalid"
        if not np.all(np.isfinite(reference_set.center)) or not np.all(
            np.isfinite(reference_set.shape)
        ):
            return "ellipsoid parameters are non-finite"
        if not np.isfinite(reference_set.radius_squared) or reference_set.radius_squared < 0:
            return "reference set is empty or unbounded"
        if (
            not np.isfinite(reference_set.alteration_bound)
            or reference_set.alteration_bound < 0
            or not np.isfinite(reference_set.smallest_singular_value)
            or reference_set.smallest_singular_value <= 0
            or reference_set.smallest_singular_value <= reference_set.alteration_bound
        ):
            return "ellipsoid alteration bound is invalid or does not guarantee boundedness"
        if not np.allclose(reference_set.shape, reference_set.shape.T, atol=1e-10):
            return "ellipsoid shape is not symmetric"
        if np.min(np.linalg.eigvalsh(reference_set.shape)) <= 0:
            return "reference set is unbounded"
        return None

    if isinstance(reference_set, OffsetBoundedSet):
        dynamics = reference_set.dynamics
        forcing = reference_set.residual_forcing
        if (
            dynamics.ndim != 2
            or dynamics.shape[0] == 0
            or dynamics.shape[0] != dynamics.shape[1]
        ):
            return "offset-set dynamics dimensions are invalid"
        if forcing.shape != (dynamics.shape[0],):
            return "offset-set forcing dimensions are invalid"
        if not np.all(np.isfinite(dynamics)) or not np.all(np.isfinite(forcing)):
            return "offset-set parameters are non-finite"
        if (
            not np.isfinite(reference_set.alteration_bound)
            or not np.isfinite(reference_set.forcing_bound)
            or reference_set.alteration_bound < 0
            or reference_set.forcing_bound < 0
        ):
            return "offset-set bounds are invalid"
        sigma_min = float(np.linalg.svd(dynamics, compute_uv=False)[-1])
        if reference_set.alteration_bound >= sigma_min:
            return "reference set is unbounded"
        if not is_hurwitz(dynamics):
            return "offset-set dynamics are not Hurwitz"
        if not np.isfinite(reference_set.bounded_radius):
            return "reference set is empty or unbounded"
        return None

    return "unsupported or empty reference-set representation"


def _reference_dimension(reference_set: ReferenceSet) -> int:
    if isinstance(reference_set, Ellipsoid):
        return int(reference_set.center.size)
    return int(reference_set.residual_forcing.size)


def _finite_vector(value: np.ndarray, name: str) -> np.ndarray:
    vector = np.asarray(value, dtype=float)
    if vector.ndim != 1 or vector.size == 0 or not np.all(np.isfinite(vector)):
        raise RSRModelError(f"{name} must be a nonempty finite vector")
    return vector


def _validate_miscoverage(value: float) -> float:
    alpha = float(value)
    if not np.isfinite(alpha) or not 0 < alpha < 1:
        raise RSRModelError("miscoverage_level must be in (0, 1)")
    return alpha
