"""Equation-driven core for the norm-bounded Reference State Recovery set.

This implements the paper's linear norm class, selected Route-1 and Route-2
specializations, and partial Route-3 evidence constraints. It does not implement
the complete route families, nonlinear models, or telemetry parameter fitting.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


class RSRModelError(ValueError):
    """Input equations do not define the requested finite reference set."""


@dataclass(frozen=True)
class Route1Reconstruction:
    """Known-basis Route-1 extrapolation diagnostics and recovered equilibrium."""

    healthy_dynamics: np.ndarray
    healthy_forcing: np.ndarray
    reference_state: np.ndarray
    design_rank: int
    design_condition_number: float
    dynamics_residual_norm: float
    forcing_residual_norm: float


def route1_extrapolate(
    dynamics_visits: np.ndarray,
    forcing_visits: np.ndarray,
    design_matrix: np.ndarray,
) -> Route1Reconstruction:
    """Extrapolate dynamics/forcing to onset under a supplied known drift basis.

    The first design column must be the intercept (normally all ones); its
    coefficient is the estimated pre-alteration `A` or `g`. This is a special
    case of Route 1 and does not infer an unknown onset time or basis.
    """
    matrices = np.asarray(dynamics_visits, dtype=float)
    forces = np.asarray(forcing_visits, dtype=float)
    design = np.asarray(design_matrix, dtype=float)
    if matrices.ndim != 3 or matrices.shape[1] != matrices.shape[2]:
        raise RSRModelError("dynamics_visits must have shape (visits, p, p)")
    count, dimension, _ = matrices.shape
    if (forces.shape != (count, dimension) or design.ndim != 2
            or design.shape[0] != count or design.shape[1] < 1):
        raise RSRModelError("visit arrays and design_matrix row counts must match")
    if not np.allclose(design[:, 0], 1.0):
        raise RSRModelError("the first design column must be the constant intercept")
    if not all(np.all(np.isfinite(value)) for value in (matrices, forces, design)):
        raise RSRModelError("visit data and design matrix must be finite")
    rank = int(np.linalg.matrix_rank(design))
    if rank < design.shape[1]:
        raise RSRModelError("drift design is rank deficient; onset intercept is not identified")
    coefficients_a, _, _, _ = np.linalg.lstsq(
        design, matrices.reshape(count, -1), rcond=None
    )
    coefficients_g, _, _, _ = np.linalg.lstsq(design, forces, rcond=None)
    healthy_a = coefficients_a[0].reshape(dimension, dimension)
    healthy_g = coefficients_g[0]
    if not is_hurwitz(healthy_a):
        raise RSRModelError("extrapolated healthy dynamics are not Hurwitz")
    reference = -np.linalg.solve(healthy_a, healthy_g)
    residual_a = matrices.reshape(count, -1) - design @ coefficients_a
    residual_g = forces - design @ coefficients_g
    return Route1Reconstruction(
        healthy_a, healthy_g, reference, rank,
        float(np.linalg.cond(design)),
        float(np.linalg.norm(residual_a)), float(np.linalg.norm(residual_g)),
    )


@dataclass(frozen=True)
class EvidenceChannel:
    """A route-3 linear evidence slab with explicit premise and miss rate."""

    name: str
    matrix: np.ndarray
    value: np.ndarray
    tolerance: float
    miss_probability: float
    premise: str

    def contains(self, candidate: np.ndarray, tolerance: float = 1e-10) -> bool:
        candidate = np.asarray(candidate, dtype=float)
        return bool(np.linalg.norm(self.matrix @ candidate - self.value)
                    <= self.tolerance + tolerance)


@dataclass(frozen=True)
class ConstrainedReferenceSet:
    """A base RSR set intersected with personal evidence channels."""

    base_set: Ellipsoid | OffsetBoundedSet
    channels: tuple[EvidenceChannel, ...]
    base_miss_probability: float = 0.0

    def __post_init__(self) -> None:
        if not 0 <= self.base_miss_probability <= 1:
            raise RSRModelError("base_miss_probability must be in [0, 1]")

    def contains(self, candidate: np.ndarray) -> bool:
        return bool(self.base_set.contains(candidate)
                    and all(channel.contains(candidate) for channel in self.channels))

    @property
    def joint_miss_probability_upper_bound(self) -> float:
        return min(1.0, self.base_miss_probability
                   + sum(channel.miss_probability for channel in self.channels))


def preserved_structure_channel(
    altered_dynamics: np.ndarray,
    altered_forcing: np.ndarray,
    preserved_left_basis: np.ndarray,
    *,
    tolerance: float,
    miss_probability: float,
    premise: str,
) -> EvidenceChannel:
    """Translate `||Lᵀ(A'm+g')|| <= tolerance` into an evidence channel."""
    matrix = np.asarray(altered_dynamics, dtype=float)
    forcing = np.asarray(altered_forcing, dtype=float)
    basis = np.asarray(preserved_left_basis, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise RSRModelError("altered_dynamics must be square")
    if forcing.shape != (matrix.shape[0],) or basis.ndim != 2 or basis.shape[0] != matrix.shape[0]:
        raise RSRModelError("preserved basis and forcing dimensions must match dynamics")
    return EvidenceChannel(
        "preserved_left_structure", basis.T @ matrix, -basis.T @ forcing,
        _validate_channel_bounds(tolerance, miss_probability), miss_probability, premise,
    )


def coordinate_evidence_channel(
    dimension: int,
    coordinate: int,
    value: float,
    *,
    tolerance: float,
    miss_probability: float,
    premise: str,
    name: str = "personal_level_record",
) -> EvidenceChannel:
    """Represent one personal level record `|m[j]-y| <= tolerance`."""
    if dimension < 1 or not 0 <= coordinate < dimension:
        raise RSRModelError("coordinate must index a positive-dimensional state")
    row = np.zeros((1, dimension), dtype=float)
    row[0, coordinate] = 1.0
    return EvidenceChannel(name, row, np.asarray([value], dtype=float),
                           _validate_channel_bounds(tolerance, miss_probability),
                           miss_probability, premise)


def _validate_channel_bounds(tolerance: float, miss_probability: float) -> float:
    tolerance, miss_probability = float(tolerance), float(miss_probability)
    if tolerance < 0 or not np.isfinite(tolerance):
        raise RSRModelError("evidence tolerance must be finite and nonnegative")
    if not 0 <= miss_probability <= 1:
        raise RSRModelError("channel miss_probability must be in [0, 1]")
    return tolerance


@dataclass(frozen=True)
class Ellipsoid:
    """Set `{m: (m-center).T shape (m-center) <= radius_squared}`."""

    center: np.ndarray
    shape: np.ndarray
    radius_squared: float
    alteration_bound: float
    smallest_singular_value: float

    @property
    def bounded(self) -> bool:
        return self.radius_squared >= 0 and np.all(np.linalg.eigvalsh(self.shape) > 0)

    def contains(self, candidate: np.ndarray, tolerance: float = 1e-10) -> bool:
        candidate = np.asarray(candidate, dtype=float)
        if candidate.shape != self.center.shape or not self.bounded:
            return False
        displacement = candidate - self.center
        value = float(displacement @ self.shape @ displacement)
        return value <= self.radius_squared + tolerance

    def project(self, point: np.ndarray, tolerance: float = 1e-10) -> np.ndarray:
        """Euclidean projection onto the closed ellipsoid by scalar bisection."""
        point = np.asarray(point, dtype=float)
        if point.shape != self.center.shape:
            raise RSRModelError("point dimension must match the ellipsoid")
        if not self.bounded:
            raise RSRModelError("cannot project onto an empty or unbounded set")
        delta = point - self.center
        if float(delta @ self.shape @ delta) <= self.radius_squared + tolerance:
            return point.copy()
        if self.radius_squared <= tolerance:
            return self.center.copy()
        eigenvalues, eigenvectors = np.linalg.eigh(self.shape)
        coordinates = eigenvectors.T @ delta

        def constraint(multiplier: float) -> float:
            projected = coordinates / (1.0 + multiplier * eigenvalues)
            return float(np.sum(eigenvalues * projected**2) - self.radius_squared)

        lower, upper = 0.0, 1.0
        while constraint(upper) > 0:
            upper *= 2.0
            if not np.isfinite(upper):
                raise RSRModelError("projection root could not be bracketed")
        for _ in range(200):
            middle = (lower + upper) / 2.0
            if constraint(middle) > 0:
                lower = middle
            else:
                upper = middle
            if upper - lower <= tolerance * max(1.0, upper):
                break
        projected = coordinates / (1.0 + upper * eigenvalues)
        return self.center + eigenvectors @ projected


@dataclass(frozen=True)
class OffsetBoundedSet:
    """Exact membership set `||A m + g|| <= rho ||m|| + epsilon_g`.

    This is the norm-class set after centering cohort estimates of both the
    dynamics alteration and forcing offset. In general it is not an ellipsoid.
    """

    dynamics: np.ndarray
    residual_forcing: np.ndarray
    alteration_bound: float
    forcing_bound: float

    @property
    def bounded_radius(self) -> float:
        sigma_min = float(np.linalg.svd(self.dynamics, compute_uv=False)[-1])
        gap = sigma_min - self.alteration_bound
        if gap <= 0:
            return float("inf")
        return float((np.linalg.norm(self.residual_forcing) + self.forcing_bound) / gap)

    @property
    def bounded(self) -> bool:
        return bool(np.isfinite(self.bounded_radius))

    def contains(self, candidate: np.ndarray, tolerance: float = 1e-10) -> bool:
        candidate = np.asarray(candidate, dtype=float)
        if candidate.shape != self.residual_forcing.shape:
            return False
        residual = self.dynamics @ candidate + self.residual_forcing
        return bool(np.linalg.norm(residual) <= self.alteration_bound
                    * np.linalg.norm(candidate) + self.forcing_bound + tolerance)


def norm_bounded_reference_set(
    altered_dynamics: np.ndarray,
    altered_forcing: np.ndarray,
    alteration_bound: float,
) -> Ellipsoid:
    """Return the exact ellipsoid for `||A' m + g'|| <= rho ||m||`.

    A finite ellipsoid is returned only if `rho < sigma_min(A')`. The bound
    represents `b=0` (or a known offset already removed from the residual).
    Unknown forcing offsets require the paper's separate offset-aware set and
    are intentionally not approximated here.
    """
    matrix = np.asarray(altered_dynamics, dtype=float)
    forcing = np.asarray(altered_forcing, dtype=float)
    rho = float(alteration_bound)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise RSRModelError("altered_dynamics must be a square matrix")
    if forcing.shape != (matrix.shape[0],):
        raise RSRModelError("altered_forcing must be a vector matching the matrix")
    if not np.all(np.isfinite(matrix)) or not np.all(np.isfinite(forcing)):
        raise RSRModelError("matrix and forcing must be finite")
    if not np.isfinite(rho) or rho < 0:
        raise RSRModelError("alteration_bound must be finite and nonnegative")
    if not is_hurwitz(matrix):
        raise RSRModelError("altered_dynamics must be Hurwitz for the equilibrium model")

    smallest = float(np.linalg.svd(matrix, compute_uv=False)[-1])
    if rho >= smallest:
        raise RSRModelError(
            "rho must be below sigma_min(A') for the norm-class set to be guaranteed bounded"
        )
    shape = matrix.T @ matrix - rho**2 * np.eye(matrix.shape[0])
    linear = matrix.T @ forcing
    try:
        center = -np.linalg.solve(shape, linear)
    except np.linalg.LinAlgError as exc:
        raise RSRModelError("ellipsoid shape matrix is singular") from exc
    radius_squared = float(center @ shape @ center - forcing @ forcing)
    if radius_squared < -1e-10:
        raise RSRModelError("observations and alteration bound imply an empty reference set")
    if np.linalg.norm(center) <= 1e-12 and radius_squared <= 1e-10:
        raise RSRModelError("the only feasible point is zero, excluded from the RSR reference set")
    return Ellipsoid(center, shape, max(0.0, radius_squared), rho, smallest)


def is_hurwitz(matrix: np.ndarray) -> bool:
    """Whether every eigenvalue has strictly negative real part."""
    matrix = np.asarray(matrix, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise RSRModelError("matrix must be square")
    return bool(np.max(np.linalg.eigvals(matrix).real) < 0.0)


def route2_centered_estimate(
    altered_dynamics: np.ndarray,
    altered_forcing: np.ndarray,
    cohort_mean_alteration: np.ndarray,
) -> np.ndarray:
    """Route-2 alteration-centred point `-(A' - mean(Delta_i))^{-1} g'`."""
    matrix = np.asarray(altered_dynamics, dtype=float)
    forcing = np.asarray(altered_forcing, dtype=float)
    mean_change = np.asarray(cohort_mean_alteration, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise RSRModelError("altered_dynamics must be square")
    if mean_change.shape != matrix.shape or forcing.shape != (matrix.shape[0],):
        raise RSRModelError("cohort alteration/forcing dimensions do not match dynamics")
    if not is_hurwitz(matrix - mean_change):
        raise RSRModelError("cohort-centred dynamics must be Hurwitz")
    try:
        return -np.linalg.solve(matrix - mean_change, forcing)
    except np.linalg.LinAlgError as exc:
        raise RSRModelError("cohort-centred dynamics are singular") from exc


def route2_centered_set(
    altered_dynamics: np.ndarray,
    altered_forcing: np.ndarray,
    cohort_mean_alteration: np.ndarray,
    alteration_spread_bound: float,
) -> Ellipsoid:
    """Set-valued Route-2 estimate using a calibrated bound on `||Delta-Dbar||`."""
    matrix = np.asarray(altered_dynamics, dtype=float)
    mean_change = np.asarray(cohort_mean_alteration, dtype=float)
    if matrix.shape != mean_change.shape:
        raise RSRModelError("cohort alteration dimensions do not match dynamics")
    return norm_bounded_reference_set(
        matrix - mean_change, altered_forcing, alteration_spread_bound
    )


def route2_offset_aware_estimate(
    altered_dynamics: np.ndarray,
    altered_forcing: np.ndarray,
    cohort_mean_alteration: np.ndarray,
    cohort_mean_forcing_offset: np.ndarray,
) -> np.ndarray:
    """Route-2 point estimate centered on cohort means of `Delta` and `b`."""
    matrix = np.asarray(altered_dynamics, dtype=float) - np.asarray(
        cohort_mean_alteration, dtype=float
    )
    forcing = np.asarray(altered_forcing, dtype=float) - np.asarray(
        cohort_mean_forcing_offset, dtype=float
    )
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise RSRModelError("centered dynamics must be square")
    if forcing.shape != (matrix.shape[0],):
        raise RSRModelError("centered forcing dimensions do not match dynamics")
    if not is_hurwitz(matrix):
        raise RSRModelError("offset-aware centered dynamics must be Hurwitz")
    try:
        return -np.linalg.solve(matrix, forcing)
    except np.linalg.LinAlgError as exc:
        raise RSRModelError("offset-aware centered dynamics are singular") from exc


def route2_offset_aware_set(
    altered_dynamics: np.ndarray,
    altered_forcing: np.ndarray,
    cohort_mean_alteration: np.ndarray,
    cohort_mean_forcing_offset: np.ndarray,
    alteration_spread_bound: float,
    forcing_spread_bound: float,
) -> OffsetBoundedSet:
    """Route-2 set with calibrated bounds for both dynamics and forcing spread."""
    dynamics = np.asarray(altered_dynamics, dtype=float) - np.asarray(
        cohort_mean_alteration, dtype=float
    )
    forcing = np.asarray(altered_forcing, dtype=float) - np.asarray(
        cohort_mean_forcing_offset, dtype=float
    )
    rho, epsilon_g = float(alteration_spread_bound), float(forcing_spread_bound)
    if dynamics.ndim != 2 or dynamics.shape[0] != dynamics.shape[1]:
        raise RSRModelError("centered dynamics must be square")
    if forcing.shape != (dynamics.shape[0],):
        raise RSRModelError("centered forcing dimensions do not match dynamics")
    if not np.all(np.isfinite(dynamics)) or not np.all(np.isfinite(forcing)):
        raise RSRModelError("centered dynamics and forcing must be finite")
    if not is_hurwitz(dynamics):
        raise RSRModelError("offset-aware centered dynamics must be Hurwitz")
    if rho < 0 or epsilon_g < 0 or not np.isfinite(rho + epsilon_g):
        raise RSRModelError("calibrated spread bounds must be finite and nonnegative")
    return OffsetBoundedSet(dynamics, forcing, rho, epsilon_g)


def finite_sample_upper_quantile(values: np.ndarray, miscoverage: float) -> float:
    """Split-conformal upper order statistic for a nonconformity score."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1 or not len(values) or not np.all(np.isfinite(values)):
        raise RSRModelError("calibration scores must be a nonempty finite vector")
    if not 0 < miscoverage < 1:
        raise RSRModelError("miscoverage must be in (0, 1)")
    rank = int(np.ceil((len(values) + 1) * (1.0 - miscoverage)))
    if rank > len(values):
        return float("inf")
    return float(np.partition(values, rank - 1)[rank - 1])


def alteration_scores(alterations: np.ndarray, center: np.ndarray | None = None) -> np.ndarray:
    """Spectral norms of cohort alterations, optionally centered at a cohort mean."""
    values = np.asarray(alterations, dtype=float)
    if values.ndim != 3 or values.shape[1] != values.shape[2] or not len(values):
        raise RSRModelError("alterations must have shape (n, p, p)")
    if not np.all(np.isfinite(values)):
        raise RSRModelError("alterations must be finite")
    reference = np.mean(values, axis=0) if center is None else np.asarray(center, dtype=float)
    if reference.shape != values.shape[1:]:
        raise RSRModelError("center dimension must match alteration matrices")
    return np.asarray([np.linalg.norm(item - reference, ord=2) for item in values])
