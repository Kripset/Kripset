# Candidate formalization: reference integrity under evolution

**Status: research proposal, not the audited RSR model.** This document turns the
research question into a testable mathematical object without claiming that the
notation below reproduces the original RSR equations. The source protocol and
native-equation document must be mapped symbol-by-symbol before this proposal is
called RSR or used to implement RSR-specific rules.

## 1. Problem and estimand

At decision time `t`, a system receives task context `X_t` (workload and environment),
has latent structural state `Z_t` (model, tools, configuration, memory and runtime),
and produces outcome vector `Y_t`. A historical reference is useful only for the
contexts and structural regime to which it applies. The objective is not simply to
flag `Y_t != Y_reference`; it is to decide whether the reference supports a
meaningful comparison, and, if so, whether validated capability has changed.

Let `Q(Y)` be a predeclared task-level utility (higher is better), and let
`q_z(x) = E[Q(Y_t) | X_t=x, Z_t=z]`. A capability estimand over a target context
distribution `P*` is

```text
C(z; P*) = E_{X~P*}[ q_z(X) ].
```

For a reference regime `r` and current regime `t`, the estimand is
`Delta_C = C(t; P*) - C(r; P*)`. Fixing `P*` is essential: otherwise a workload
mix shift changes the estimand itself. The target distribution must be declared
(e.g., the pre-change mix, a fixed benchmark suite, or an explicitly weighted
operational mix); it cannot be selected after looking at outcomes.

## 2. Observable and latent variables

| Symbol | Meaning | Status |
|---|---|---|
| `X_t` | Task/workload/environment covariates | Observed, potentially incomplete |
| `Y_t` | Outcomes: success, quality, latency, cost, safety constraints | Observed with noise |
| `Z_t` | Structural regime / system version | Partly observed via change records |
| `R_t` | Reference model and its calibration data | Maintained state |
| `V_t` | Reference-validity state | Inferred, not ground truth |
| `C_t` | Latent capability under a fixed task distribution | Estimand, not directly observed |
| `U_t` | Uncertainty / evidence sufficiency | Inferred from data and assumptions |

Any empirical claim is conditional on outcome measurement validity, adequate
covariate logging, and a declared target population. Hidden workload dimensions,
selection into observed tasks, or changing outcome rubrics can make capability
unidentifiable from telemetry alone.

## 3. Reference and comparability conditions

A reference model `m_r(x)` estimates `E[Y|X=x,Z=r]`; `s_r(x)` estimates its
predictive scale. Define a support score `S_r(x)` (for example, a calibrated
distance or density score against reference covariates) and a residual
`e_t = Y_t - m_r(X_t)`. For outcomes with different units, standardize using
predeclared scales and orient metrics so positive means better.

The reference is *eligible for comparison* only when all declared conditions hold:

1. **Support:** the evaluated contexts have sufficient overlap with the reference
   (or a separately validated transport model exists).
2. **Measurement:** outcome definitions and collection mechanisms are comparable.
3. **Structural scope:** the reference's intended system regime and any allowed
   changes are explicit; version change alone neither proves nor disproves validity.
4. **Precision:** effective sample size and uncertainty meet a predeclared minimum.
5. **Calibration:** predictive error is acceptable on held-out reference-period data.

Let `I_t` be the indicator that all conditions pass at time `t`. `I_t=0` means
**not comparable / insufficient evidence**, not degraded. Thresholds are design
choices to be calibrated and stress-tested, not universal constants.

## 4. Candidate decision rule

For an evaluation window `W_t`, estimate standardized capability change on the
fixed target distribution `P*`:

```text
Delta_hat_t = average over x in P* of [ q_hat_t(x) - q_hat_r(x) ]
CI_t        = uncertainty interval for Delta_hat_t
```

The initial tri-state rule is deliberately conservative:

```text
if reference eligibility I_t = 0:     NOT_COMPARABLE
else if CI_t is wholly below -delta:  DEGRADATION_EVIDENCE
else if CI_t is wholly above +delta:  IMPROVEMENT_EVIDENCE
else if CI_t lies within [-delta,+delta]: NO_MATERIAL_CHANGE_EVIDENCE
else:                                  INCONCLUSIVE
```

`delta >= 0` is a predeclared practically meaningful effect size. This rule does
not infer cause. A separate attribution layer may report associations with
workload, structure, or environment changes, but causal attribution requires
identification assumptions or randomized/replay interventions. The system must
not silently relabel `NOT_COMPARABLE` or `INCONCLUSIVE` as healthy.

## 5. Candidate reference lifecycle

References are immutable, versioned objects containing: training window, target
population, outcome definitions, model/version metadata, calibration diagnostics,
support limits, uncertainty method, and approval provenance. Candidate references
are evaluated in shadow mode against a locked benchmark and a holdout period.
Promotion requires passing predeclared calibration, robustness, and non-inferiority
criteria; rollback preserves the prior reference. Online adaptation must not absorb
unreviewed degradation into the reference. This lifecycle is a proposed governance
mechanism, not a theorem.

## 6. Testable claims and non-claims

**Hypothesis H1:** under covariate/workload shift with unchanged conditional outcome
function, a method that conditions on `X` and abstains outside validated support
has a lower false-degradation rate than a static unconditional reference, at a
matched degradation-detection rate on supported contexts.

**Hypothesis H2:** under genuine conditional capability loss with adequate support,
the candidate rule detects a predeclared minimum effect within a target delay while
maintaining calibrated uncertainty.

Neither hypothesis follows from the equations. They require paired seeded
experiments, threshold calibration separated from evaluation, confidence intervals
across independent runs, sensitivity analysis, and eventually trace replay or
prospective operational data. A support detector can itself fail under high
dimension; a model can extrapolate confidently; and unmeasured confounding can
make causes observationally indistinguishable.

## 7. Required audit before calling this RSR

For each original equation and rule, record: exact symbol, units/domain, time index,
observable/latent status, assumptions, boundary cases, parameter provenance,
uncertainty treatment, and a corresponding unit/property test. Resolve conflicting
definitions before implementation. Then determine whether the candidate estimand
and decision rule above are already implied, are compatible extensions, or are
unrelated. Until that mapping is complete, product names, papers and experiment
outputs must call this a *candidate reference-integrity framework*, not validated
RSR.
