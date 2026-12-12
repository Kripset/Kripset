# RSR novelty statement

> **Status: PROVISIONAL. Not approved.** This draft proposes the research
> contributions and the definition that bridges the estimator to the monitoring
> layer. Nothing in §4 may be implemented until the project owner approves it
> and records the approval in `RESEARCH_DECISIONS.md`. Novelty claims are
> hypotheses until a systematic literature review is done (§6).

## 1. Framing decision

Decision taken by the project owner on 2026-12-11: **both framings, linked.**

- **Layer 1, the estimator.** Reference State Recovery (RSR) produces a
  calibrated, set-valued estimate `S_t` of a system's unobserved no-change
  reference state `m0`, the equilibrium it would occupy if a named intervention
  had not happened. This layer comes from the source paper (see
  `docs/RSR_SOURCE_AUDIT.md`).
- **Layer 2, the monitoring layer.** Reference validity, controlled reference
  evolution and capability continuity are decisions made *from* `S_t` about an
  operational reference that a monitor actually uses. This layer is new to this
  project.

The bridge (§4) is the rule that every Layer-2 verdict must be a function of
`S_t`, its calibration level and declared inputs only. No Layer-2 quantity may
invent its own estimate of the counterfactual.

## 2. The problem in one paragraph

Monitors compare current behaviour against a reference, such as a baseline,
an SLO or a capability benchmark. When a system changes, two things can go
wrong. The reference can stay fixed while the right comparison point has
legitimately moved (a false alarm). Or the reference can be re-fitted to the
new behaviour, which silently normalises a degradation (a missed alarm).
Adaptive baselines, SPC, change-point and drift detectors all detect *that*
something changed. None of them decide whether the reference itself is still
the correct counterfactual, or show calibrated evidence for that decision.

## 3. The three candidate contributions

Notation (from the source): pre-change dynamics `dm/dt = A m + g`, with
`m0 = -A⁻¹g`. Post-change `A' = A + Δ`, `g' = g + b`, `ma = -A'⁻¹g'`. RSR
returns `S_t` with nominal miscoverage `α`, so `P(m0 ∈ S_t) ≥ 1-α` under the
stated route premises.

**C1. Reference validity.** A declared operational reference `r_t` is
*valid at level α* if it is compatible with the calibrated counterfactual set,
`r_t ∈ S_t`. It is *invalid* if `r_t ∉ S_t`, and *not decidable* if `S_t` is
unbounded, empty or the route's premises fail. The novelty is a three-valued,
calibrated verdict about the reference, not about the observed state.

**C2. Controlled reference evolution.** A proposed update `r_t → r_{t+1}` is
*admissible* only if `r_{t+1} ∈ S_{t+1}`. The change must also be explained by
declared, bounded forcing or workload change (`b` in a pre-registered class),
not by structural change `Δ` beyond its calibrated bound. The novelty is an
update rule that by construction cannot absorb an out-of-bound structural
change into the reference, which is the property the plan calls "resistance to
degradation normalisation".

**C3. Capability continuity.** For a declared capability functional `C(m)`
(see the open question on the weighting of `C` in §7), the capability gap is
`G = C(ma) - C(m0)`. Because `m0` is only known up to `S_t`, RSR yields a
calibrated interval
`G ∈ [C(ma) - sup_{m∈S_t} C(m),  C(ma) - inf_{m∈S_t} C(m)]`.
Continuity holds at tolerance `τ` if the whole interval lies above `-τ`.
Degradation is *certified* if it lies below `-τ`. Otherwise the verdict is
*undetermined*, which is an honest abstention rather than a guess.

## 4. Proposed bridging definition (for approval)

> **Definition B (RSR-grounded monitoring verdict).** Fix a route `R`, its
> premises `P_R`, a miscoverage level `α` and a declared capability
> functional `C`. At time `t` let `S_t = RSR_R(data_t; α)`. Then:
>
> 1. `Valid(r_t) = 1` if `r_t ∈ S_t`, `0` if `r_t ∉ S_t`, and `⊥` if `S_t`
>    is unbounded or empty or `P_R` is rejected.
> 2. `Admissible(r_t → r_{t+1}) = Valid(r_{t+1}) = 1` **and** the implied
>    alteration lies within the calibrated `Δ` bound.
> 3. `Continuity_τ(t) = 1` if `inf G > -τ`, `0` if `sup G < -τ`, and `⊥`
>    otherwise, with `G` from C3.
>
> All three inherit `S_t`'s miscoverage: each `0`/`1` verdict is wrong with
> probability at most `α` when `P_R` holds. When several verdicts are reported
> jointly, a union bound adds their miscoverage levels.

**Worked case, for checking (derived here, not in the source).** For the
zero-offset ellipsoid `S = {m : (m-c)ᵀH(m-c) ≤ R²}` and a linear
`C(m) = wᵀm`, the extremes are closed form:
`sup / inf C = wᵀc ± R·√(wᵀH⁻¹w)`. So C3 is exactly computable for the
ellipsoid already in `rsr.py`. For the offset-aware set only bounds are
available today, so C3 would be conservative there.

**What Definition B deliberately does not do.** It does not define "anomaly".
It does not use thresholds on raw metrics, and it does not re-fit the
reference from post-change data. Those are the comparator methods in plan
step 7.

## 5. Equation provenance: approved source versus this repo's extensions

"Source" means the equation is in the RSR paper or protocol as summarised in
`docs/RSR_SOURCE_AUDIT.md` and `../Reference-State-Recovery/`. The paper and
protocol files themselves are **not in this repo** and should be committed or
cited exactly so that this table can be checked. None of these equations is
yet recorded as approved in `RESEARCH_DECISIONS.md`. I suggest approving the
source rows first.

| Equation / rule | Where it lives | Provenance | Proposed status |
|---|---|---|---|
| Equilibria `m0 = -A⁻¹g`, `ma = -A'⁻¹g'` | audit §1, `rsr.py` | Source | Approve |
| Master identity `A'm0 + g' = Δm0 + b` | audit §1 | Source | Approve |
| Norm-class set `‖A'm+g'‖ ≤ ρ‖m‖` and boundedness for `ρ < σ_min(A')` | audit §1, `norm_bounded_reference_set` | Source | Approve |
| Ellipsoid form `H, c, R²` | formalization §2 | Source set, algebra checked in review | Approve |
| Route-2 alteration-centred estimate and conformal set | formalization §3 | Source (paper §6) | Approve |
| Route-2 point-error identity `m0 - m̂ = A⁻¹(Δ - D̄)m̂` | formalization §3 | Derived here; algebra checked | Approve as derived lemma |
| Route-2 residual-centred estimator with shrinkage | not implemented | Source | Gap: not in this repo |
| Offset-aware set `‖(A'-D̄)m + (g'-b̄)‖ ≤ ε_D‖m‖ + ε_g`, α/2 split, outer radius | formalization §3, `route2_offset_aware_set` | **Repo extension.** The source centres forcing on the cohort, but this joint set and its bound are derived here | Needs explicit approval |
| Split-conformal upper order statistic | `finite_sample_upper_quantile` | Standard conformal method, used as the source's "conformal bounds" | Approve with exchangeability premise |
| Route-1 known-basis extrapolation | `route1_extrapolate` | Source special case | Approve |
| Route-3 slab channels and summed miss probability | `EvidenceChannel` | Source (route-3 README) | Approve |
| Ellipsoid projection (KKT, bisection) | `Ellipsoid.project` | Standard numerics, not RSR theory | Approve as tooling |
| Benchmark generator constants (1.6 diagonal, 0.08 noise, −0.4 / −0.05 stability cutoffs, `N(0.8, 0.2)` forcing) | `rsr_benchmark.py` | **Undocumented repo choices** | Must be documented before results are cited |
| Monitoring-simulator coefficients | `system.py`, `docs/MODEL.md` | **Invented**; labelled as not RSR | Comparator use only |
| Definition B, C1 to C3, and the linear-`C` extremes | this file | **New, proposed here** | Pending owner approval |

## 6. Prior work this must be distinguished from (first pass only)

The source audit (§8) already shows that counterfactual microservice diagnosis
(Sage), trace-driven counterfactual simulation (CausalSim), longitudinal agent
aging (AgingBench) and digital-twin counterfactual validation are established.
On top of those, Layer 2 must be positioned against:

- adaptive and workload-conditioned baselines;
- SPC (Shewhart, CUSUM, EWMA);
- change-point detection;
- concept-drift detection (for example DDM, ADWIN);
- conformal anomaly detection and conformal prediction under distribution shift.

The candidate distinction is a **calibrated, three-valued verdict on the
reference itself**, derived from a counterfactual set, with abstention. A
systematic search must confirm that no existing method already does this
before the claim is made.

## 7. Falsifiers and open questions

- **C1 fails** if, on known-truth simulations where `P_R` holds, validity
  verdicts are wrong more often than `α`. It is also unhelpful if `⊥` dominates
  in realistic regimes.
- **C2 fails** if an admissible update sequence can drift the reference
  arbitrarily far from `m0` through steps that are each within bounds (accumulated
  drift). This needs either a proof or a per-window budget before C2 is claimed.
- **C3 fails** if the interval is almost always undetermined, or if a
  simple replay or cohort comparator gives tighter, correctly covered intervals.
- **Open question on `C`:** who declares `C` and its weights? A composite of
  latency, quality and cost can hide trade-offs (audit §5). The proposal is to
  pre-register `C` per study and report each component separately.
- **Open question on the time index:** RSR assumes a settled equilibrium. The
  monitoring layer needs a rule for when `ma` has settled enough to evaluate.
