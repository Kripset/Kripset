# RSR validation plan for autonomous software systems

This is a proposed protocol. The current Route-2 mechanism benchmark is not a
confirmatory or operational validation study.

## Target estimand and units

Primary unit: a versioned service/agent family under one predeclared workload and
environment distribution. Primary estimand: the no-change counterfactual
equilibrium state `m0` at a named evaluation time, conditional on the stated
intervention and time scale. State variables, scale matrix, equilibrium test,
and intervention semantics must be frozen before any model fit. If no defensible
equilibrium or counterfactual exists, do not apply the linear RSR model.

## Simulation factors

| Factor | Levels | What it falsifies/tests |
|---|---|---|
| Shared alteration | none to fully common across cohort | Route-2 value versus cohort baselines |
| Forcing offset `b` | zero, small, comparable to structural term, dominant | A3 and offset-aware recovery |
| Dynamics estimation error | exact, moderate, near `sigma_min(A')` | set coverage and boundedness conditions |
| Cohort shift | same distribution, workload-matched, selected/nonexchangeable | conformal transfer assumptions |
| Dynamics | linear stable, nonlinear local approximation, transient/non-equilibrium | state-space applicability |
| Intervention path | abrupt, staged low-rank, wrong growth law, multiple changes | Route-1 trajectory assumptions |
| Environment | fixed, workload mixture shift, upstream dependency shift | counterfactual definition and confounding |
| Evidence channels | independent/overlapping, exact/noisy, violated premise | Route-3 coverage ledger |

## Comparators

At minimum compare against: (1) adapted/current state; (2) healthy cohort median;
(3) cohort mean-shift; (4) matched/synthetic control; (5) version replay or a
validated digital-twin oracle where available; (6) workload-conditioned model;
and (7) true counterfactual oracle for simulation only. RSR must not be compared
only with a deliberately weak static baseline.

## Outcomes

Primary: held-out set coverage against nominal levels; relative set diameter;
fraction bounded; median per-target reference error; paired per-replicate error
ratio against the strongest comparator; and fraction of targets improved. Report
each generator and assumption regime separately. Secondary: effect of state
dimension, offset size, condition number, dynamics estimation error, calibration
sample size, cohort size, intervention drift law, and violations of exchangeability.

Follow the source protocol's rigor: report replicate-level medians, prespecify
which metrics/contrasts are confirmatory, use exact paired tests with familywise
multiplicity correction, and bootstrap per-target win share at the replicate level.
If using conformal bounds, reserve disjoint estimation/calibration/test data and
state exchangeability assumptions. Never tune the decision threshold or state
scaling on the held-out targets.

## Gates

- **A. Source fidelity:** independently check the master identity, alteration
  set, ellipsoid algebra, Route-2 error identity, and finite-sample quantile.
- **B. Mechanism:** noiseless generated systems satisfy identities and true
  references belong to the sets whenever the stipulated bounds hold.
- **C. Robustness:** quantify failure under offset, estimation error, instability,
  nonlinearity, workload shift, and cohort shift; report abstention/unbounded sets.
- **D. Baseline challenge:** RSR improves a useful outcome over the strongest
  cohort/replay comparator under prespecified conditions, not merely over K0.
- **E. Software-system replay:** test on controlled rollout/canary or de-identified
  traces with a defensible no-change counterfactual and instrumented inputs.
- **F. Publication:** source-linked equations, complete code and configs, raw
  synthetic outputs, seeds/hashes, negative results, and a source-supported
  novelty review.

No gate should be marked passed based on the current generic monitor simulator.
