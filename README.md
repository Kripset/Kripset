# Krisps — Reference State Recovery Research Lab

An experimental platform for developing and validating **Reference State
Recovery (RSR)**, a set-valued framework for estimating an unobserved
counterfactual equilibrium under structural change. The original paper is
clinical/simulation-focused; this project studies whether its mathematics can
transfer to autonomous software systems. The transfer is an open hypothesis, not
a result.

## Source audit first

Start with [the source audit](docs/RSR_SOURCE_AUDIT.md). It explains the actual
RSR equations, Routes 1–3, the preregistered protocol's negative primary
comparisons, and the conditions a cloud/agent application would need to satisfy.
Do not interpret the former workload-conditioned anomaly simulator as RSR.
The original local project already contains Route-1/Route-3 demonstrations and
a Lean formal core in [Reference-State-Recovery](../Reference-State-Recovery/);
this lab is the separate transfer/benchmark workstream, not a replacement.

## Equation-driven implementation

`src/krisps/rsr.py` implements the exact ellipsoid for the
zero/known-forcing-offset norm-bounded class; Route-2 centered estimates and
ellipsoids; and a bounded-forcing-offset membership set with a conservative
outer-radius bound. It includes finite-sample calibration quantiles, membership
checks, and projection onto a bounded ellipsoid. It also has known-basis Route-1
extrapolation and partial Route-3 preserved-structure/level evidence channels.
It does **not** yet estimate dynamics from telemetry, infer onset/drift bases,
solve full constrained sets, or calibrate real-system evidence.

The provisional **RSR-grounded monitoring layer** adds reference-set
compatibility, a lifetime-budgeted update ledger, and linear capability-gap
intervals. It is not an anomaly detector and does not claim that nominal RSR set
coverage alone calibrates arbitrary reference-verdict error. See the
[monitoring specification](docs/RSR_GROUNDED_MONITORING.md) and its explicit
assumptions and evidence boundary.

Run the isolated synthetic Route-2 study:

```bash
python -m pip install -e '.[dev]'
krisps-rsr-route2-benchmark --config configs/rsr_route2.yaml --output results/route2
```

The benchmark varies shared alteration and forcing-offset size, comparing
zero-offset and offset-aware Route-2 with adapted state and cohort level
comparators. It writes raw target-level data, replicate summaries, aggregate
descriptive summaries, and a manifest. These are mechanism checks only; no
confirmatory tests or cloud/agent validation are claimed yet.

The included [small pilot report](results/route2_pilot/REPORT.md) records an
18-replicate descriptive run. It demonstrates the offset failure mechanism but
is far below the evidence needed for a claim.

## Repository map

```text
src/krisps/rsr.py                           equation-driven RSR core, partial R1/R2/R3
src/krisps/rsr_benchmark.py                 synthetic Route-2 benchmark
src/krisps/{system,workload,...}.py
                                            earlier generic monitoring sandbox;
                                            not an RSR implementation
docs/RSR_SOURCE_AUDIT.md                    source equations and transfer analysis
docs/CANDIDATE_FORMALIZATION.md             implemented subset and cloud hypotheses
docs/RSR_GROUNDED_MONITORING.md             provisional Layer-2 decisions and limits
docs/EXPERIMENT_PLAN.md                     validation protocol and completion gates
docs/RESEARCH_MANUSCRIPT.md                 working manuscript and tiny pilot result
docs/DELIVERABLE_GAP_REGISTER.md            five outputs and remaining gates
```

## Limits and research integrity

- The original source benchmark found that RSR dynamics routes did not beat a
  healthy-population average in its tested nonlinear glucose-insulin settings.
  The new work must preserve this negative evidence and test stronger comparators.
- The current set implementations assume linear stable equilibria. The
  zero-offset special case is incomplete when `b != 0`; the offset-aware
  extension requires a cohort-calibrated forcing-spread bound.
- There is no evidence yet that cloud or AI-agent systems have a suitable
  equilibrium state, identifiable local dynamics, bounded alterations, or
  exchangeable cohorts.
- Synthetic outputs are not production evidence. A trace replay or controlled
  rollout with an identifiable no-change counterfactual is a later requirement.
- The generic monitoring scaffold remains only for exploratory comparators and
  should not be cited as the RSR algorithm.
