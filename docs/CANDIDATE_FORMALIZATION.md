# Implemented RSR core and cloud-transfer hypothesis

This specification follows the original RSR equations. It implements the
**linear norm-bounded set** for zero/known forcing offset, the Route-2
cohort-centred ellipsoid and bounded-forcing set, a known-basis Route-1
extrapolation, and a partial Route-3 evidence-channel intersection. Nonlinear
dynamics, unknown onset/basis estimation, full evidence-channel calibration, and
all Cloud/agent validity claims are not implemented here. See [the source
audit](RSR_SOURCE_AUDIT.md).

## 1. State-space model

For a state vector `m` near a stable equilibrium, the pre-intervention model is

```text
dm/dt = A m + g,              m0 = -A^{-1} g.
```

After an intervention,

```text
dm/dt = A' m + g',            ma = -A'^{-1} g'
A' = A + Delta,               g' = g + b.
```

`m0` is the counterfactual equilibrium under the unaltered system; `ma` is the
adapted equilibrium. The forcing offset `b` is allowed by the general identity
and must not be silently set to zero. `norm_bounded_reference_set` supports only
`b=0` or an externally known offset removed from `g'`. The offset-aware Route-2
set supports a calibrated bound on residual forcing after cohort-centering.

## 2. Exact identity and set rule

Let `r(m)=A'm+g'` (after any known offset correction). Since `A'=A+Delta` and
`Am0+g=0`, the true reference satisfies

```text
r(m0) = Delta m0.
```

If `||Delta||₂ <= rho`, then `||A'm0+g'||₂ <= rho ||m0||₂`. Every candidate
compatible with the unstructured alteration class lies in

```text
S(rho) = {m != 0 : ||A'm + g'||₂ <= rho ||m||₂}.
```

Set `H = A'ᵀA' - rho² I`. If `rho < sigma_min(A')`, then `H` is positive
definite and the set has ellipsoid form

```text
c = -H^{-1} A'ᵀ g'
R² = cᵀ H c - g'ᵀ g'
S(rho) = {m : (m-c)ᵀ H (m-c) <= R²}.
```

If `R² < 0`, the assumed alteration bound is inconsistent with the observed
system. If `rho >= sigma_min(A')`, boundedness is not guaranteed. Hurwitz
stability of the observed and reconstructed dynamics is an additional physical
premise, not implied merely by invertibility.

## 3. Route-2 centered estimator and set

For a qualifying cohort observed on both sides, let `Dbar` estimate its typical
alteration and let `epsilon` be a held-out upper quantile of
`||Delta_i-Dbar||₂`. Define

```text
A_center = A' - Dbar
m_hat_R2 = -A_center^{-1} g'
S_R2 = {m : ||A_center m + g'||₂ <= epsilon ||m||₂}.
```

The same ellipsoid construction applies with `(A_center, epsilon)`. The spread
bound needs calibration and cohort-to-target exchangeability. The exact point
error identity for the zero-offset case is

```text
m0 - m_hat_R2 = A^{-1}(Delta - Dbar) m_hat_R2.
```

It exposes why cohort-centering helps only when the cohort's typical alteration
is informative and its residual spread is sufficiently small. It is not a
universal guarantee that Route 2 beats a population mean or adapted state.

When the forcing also varies, estimate its cohort mean `bbar` and calibrate a
held-out bound `epsilon_g` on `||b_i-bbar||`. To guarantee joint miscoverage at
most `alpha` by a union bound, calibrate each of the two bounds at `alpha/2`.
Then the compatible set is

```text
S = {m : ||(A' - Dbar)m + (g' - bbar)|| <= epsilon_D ||m|| + epsilon_g}.
```

This is generally not an ellipsoid. If `epsilon_D < sigma_min(A'-Dbar)`, it has
the conservative outer-radius bound
`||m|| <= (||g'-bbar|| + epsilon_g)/(sigma_min(A'-Dbar)-epsilon_D)`. The code
reports membership and this outer bound; it does not compute the exact diameter
or project onto the offset-aware set.

## 4. Executable algorithm currently in `rsr.py`

1. Validate square dimensions, finite inputs and nonnegative bound.
2. Check `rho < sigma_min(A')` before claiming a finite ellipsoid.
3. Construct `H`, `c`, and `R²`; reject an empty or inconsistent set.
4. Query candidate membership and project a point estimate onto the ellipsoid
   using a scalar KKT root solved by bisection.
5. **Route 1 special case:** fit visitwise `A'(s)` and `g'(s)` against a supplied
   known drift-basis design with an onset intercept, check design rank/condition,
   and recover `m0=-A0^{-1}g0`. Unknown onset and basis discovery are not included.
6. **Route 3 special case:** represent a preserved-left-subspace condition or a
   coordinate-level record as an evidence slab, then intersect it by membership
   filtering with an RSR set. A union bound reports summed declared channel
   miss probabilities. The code does not solve the full constrained set or
   calibrate a channel's premise/tolerance.
7. For Route 2, estimate `Dbar` and `bbar` from an estimation cohort, calibrate
   `epsilon_D` and `epsilon_g` on disjoint calibration alterations/offsets using
   finite-sample upper order statistics (split alpha across channels for joint
   coverage), and form centered point/sets.

The calibration quantile is finite-sample valid only under exchangeability and
prespecified split/calibration rules. The software does not currently estimate
`A'`, `g'`, or the cohort alterations from raw telemetry.

## 5. Cloud/agent translation to test

**Proposed target (not yet validated):** a fixed, versioned service/agent under a
fixed task and environment distribution, represented by a stable local dynamical
state `m` (candidate dimensions might include quality, latency, cost, queue depth,
or tool success). `m0` would denote the equilibrium under a specified no-change
counterfactual, and `ma` the equilibrium after a defined deployment or policy
intervention.

Before transfer, a real domain model must explain (a) what the state variables
mean and their scales, (b) what time derivative/transition the matrix `A` governs,
(c) how controlled probes identify `A'` and `g'`, (d) how workload/environment is
held fixed or represented in the state, (e) how both structural change `Delta`
and forcing offset `b` are bounded, and (f) why a stable equilibrium is relevant
to the decision. Raw service-level time series and task-level model scores do
not automatically satisfy these requirements.

Candidate evidence sources map to the original routes as follows:

| Route | Cloud/agent experiment analogue | Key falsifier |
|---|---|---|
| R1 | staged rollout or model/tool versions, with controlled probes at each stage | fitted dynamics do not follow the stated low-rank drift/onset law |
| R2 | services/agents observed before and after a common change, plus held-out cohort | coverage/calibration fails across workload or service-family shifts |
| R3 | rollback artifact, canary replay, immutable trace, validated invariant, or known unchanged component | evidence constraint misses held-out no-change reference too often |

The primary scientific question is not “does RSR detect degradation?” It is:
**under what identifiable intervention/cohort conditions does the set contain the
counterfactual and narrow it usefully, compared with adapted state, version replay,
matched/cohort controls, and workload-conditioned alternatives?** The RSR source
benchmark's negative comparisons make this an empirical question.
