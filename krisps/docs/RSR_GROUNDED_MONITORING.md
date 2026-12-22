# RSR-grounded monitoring prototype

**Status: provisional research prototype; novelty and operational validity are
not established.** The feature implements the owner-authorized proposal recorded
as D8 in [RESEARCH_DECISIONS.md](../RESEARCH_DECISIONS.md). It does not convert
the source paper's set-coverage statement into a general guarantee about
monitoring-verdict error rates.

The implementation is in [`krisps.monitoring`](../src/krisps/monitoring.py).
It accepts only the finite-set forms currently supported by the RSR core:
`Ellipsoid` and `OffsetBoundedSet`. Route premise checks, alpha allocation,
capability weights, movement scales, and the target operating population remain
study inputs; this module does not estimate them from telemetry.

## C1 — Reference-set compatibility

`assess_reference_validity(r, S, alpha)` returns:

- `VALID` when `r` belongs to `S`;
- `INVALID` when `r` is outside `S`;
- `UNDECIDABLE` when the route premises are rejected or the set is empty,
  unbounded, malformed, or unsupported.

Here “valid” means *compatible with this RSR set*, not that the reference is
known to be the true counterfactual. The returned `nominal_miscoverage` is
metadata about the underlying set. In general, `P(m0 in S) >= 1-alpha` does not
by itself imply that classifying an arbitrary declared `r` by membership has
error probability at most `alpha`. The code therefore makes no such claim.

## C2 — Controlled reference evolution

`ReferenceEvolutionLedger.start(...)` requires an initially set-compatible
reference. Each `propose(...)` accepts an update only when:

1. the next-window route premises hold;
2. the proposed reference belongs to the next RSR set, whose membership rule
   already includes its declared dynamics/forcing alteration bounds;
3. the standardized path length remains within a predeclared lifetime movement
   budget; and
4. the sum of the alpha levels charged to evaluated sets remains within a
   predeclared lifetime miscoverage budget.

An invalid candidate is rejected; a failed premise, unsupported set, or
exhausted alpha budget produces `UNDETERMINED`. A rejected bounded-set membership
check consumes its alpha allocation; a premise failure or unavailable set does
not. The cumulative movement metric is
`sum_t ||(r[t+1]-r[t]) / movement_scales||_2`, with positive, predeclared scales.
The lifetime cap blocks an unbounded chain of individually small updates under
that declared metric. It is a project-level safeguard, not an RSR theorem, and
may be too restrictive for a real service. This prototype does not provide
causal attribution or infer that an accepted movement was caused by workload
rather than structural change.

Summing per-window alpha values is only a union-bound calculation for events
that each have the stated marginal error bounds; independence is not required.
The RSR set's alpha
is not automatically such a bound for arbitrary reference-membership verdicts.
`union_bound_miscoverage(...)` performs the arithmetic only; callers must
establish each event's probability premise separately.

## C3 — Linear capability continuity

For a predeclared functional `C(m)=w^T m` and supplied current-state estimate
`ma`, the module bounds `G=C(ma)-C(m0)` as

```text
[C(ma) - sup_{m in S} C(m), C(ma) - inf_{m in S} C(m)].
```

For an ellipsoid with center `c`, shape `H`, and squared radius `R²`, the exact
reference-functional extremes are
`w^T c ± sqrt(R² * w^T H⁻¹ w)`. For an offset-bounded set, the prototype uses a
conservative outer ball. With centered dynamics `M`, residual forcing `q`,
`sigma = sigma_min(M)`, alteration bound `rho < sigma`, center `c=-M⁻¹q`, and
forcing bound `epsilon_g`, every feasible point satisfies

```text
||m-c|| <= (rho * ||c|| + epsilon_g) / (sigma-rho).
```

The linear capability range follows by multiplying this radius by `||w||_2`.
The verdict is `CONTINUITY` when the entire gap interval is strictly above
`-tau`, `DEGRADATION_CERTIFIED` when it is strictly below `-tau`, and
`UNDETERMINED` otherwise. Empty/unbounded sets or rejected premises abstain.
Uncertainty in `ma`, `w`, the threshold, and the route calibration is not
propagated here; `ma`, `w`, and `tau` must be specified before evaluating the
result. Report component-wise capabilities rather than hiding trade-offs in an
unreviewed composite score.

## Evidence boundary

The unit tests establish implementation behavior on constructed examples, not
statistical coverage, causal attribution, real-system transfer, or novelty.
Required next evidence includes independent source-equation review, route-level
coverage simulations, tests of the lifetime guard under misspecified movement
scales, and a systematic comparison with adaptive references, SPC,
change-point/concept-drift methods, and conformal methods. Until then, describe
this as a candidate RSR-grounded monitoring mechanism, not a demonstrated new
monitoring category.
