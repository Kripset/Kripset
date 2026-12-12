# Krisps — Reference State Recovery Research Lab

Krisps is a statistical test for one question: after a model update, did a specific capability get worse, better, or stay the same?

Benchmark scores are noisy. A raw before-and-after comparison cries wolf. On the GPT-4 and GPT-3.5 March-to-June 2023 changes, a simple comparison gave the wrong verdict 12.9% of the time. Krisps was wrong 0.4%. Drift detectors caught only about 40% of real changes and couldn't say which capability moved.

Krisps estimates a **reference state**, a set-valued range for where each capability should sit, rather than a single number. It compares new results to that range and returns one of four verdicts: **worse**, **better**, **no change**, or **undecidable**. It abstains when the evidence is too thin (it decided 58% of cases on that dataset). The per-capability error limit is a guarantee set in advance, not a tuned threshold.

This is an experimental platform for developing and validating **Reference State Recovery (RSR)**, a set-valued framework for estimating an unobserved counterfactual equilibrium under structural change. The original paper is clinical and simulation-focused; this project studies whether its mathematics can transfer to autonomous software systems. The transfer is an open hypothesis, not a result.

## Source audit first

Start with [the source audit](docs/RSR_SOURCE_AUDIT.md). It explains the RSR equations, Routes 1-3, the preregistered protocol's negative primary comparisons, and the conditions a cloud or agent application would need to satisfy. Do not interpret the former workload-conditioned anomaly simulator as RSR.

The original project contains Route-1 and Route-3 demonstrations and a Lean formal core in [Reference-State-Recovery](https://github.com/medtechNelson/reference-state-recovery). This lab is the separate transfer and benchmark workstream, not a replacement.

## Equation-driven implementation

`src/krisps/rsr.py` implements:

- The exact ellipsoid for the zero/known-forcing-offset norm-bounded class
- Route-2 centered estimates and ellipsoids
- A bounded-forcing-offset membership set with a conservative outer-radius bound
- Finite-sample calibration quantiles, membership checks, and projection onto a bounded ellipsoid
- Known-basis Route-1 extrapolation and partial Route-3 preserved-structure/level evidence channels

It does **not** yet estimate dynamics from telemetry, infer onset or drift bases, solve full constrained sets, or calibrate real-system evidence.

### Running the benchmark

```bash
python -m pip install -e '.[dev]'
krisps-rsr-route2-benchmark --config configs/rsr_route2.yaml --output results/route2
```

The benchmark varies shared alteration and forcing-offset size, comparing zero-offset and offset-aware Route-2 with adapted state and cohort level comparators. It writes raw target-level data, replicate summaries, aggregate descriptive summaries, and a manifest. These are mechanism checks only; no confirmatory tests or cloud/agent validation are claimed.

The included [small pilot report](results/route2_pilot/REPORT.md) records an 18-replicate descriptive run. It demonstrates the offset failure mechanism but is far below the evidence needed for a claim.

## Repository map

```
src/krisps/rsr.py                     Equation-driven RSR core, partial R1/R2/R3
src/krisps/rsr_benchmark.py           Synthetic Route-2 benchmark
src/krisps/monitoring.py              Provisional RSR-grounded monitoring layer
src/krisps/verdict.py                 Three-way verdicts + NEW multiplicity (CTS, FVR, ceiling)
experiments/new_maths/                Pre-registered NEW-maths studies (simulation, LLMDrift)
experiments/real_data/                Real-data study scripts and outputs, with the state of each
src/krisps/{system,workload,...}.py    Earlier generic monitoring sandbox (not RSR)
docs/RSR_SOURCE_AUDIT.md              Source equations and transfer analysis
docs/CANDIDATE_FORMALIZATION.md       Implemented subset and cloud hypotheses
docs/RSR_GROUNDED_MONITORING.md       Provisional Layer-2 decisions and limits
docs/EXPERIMENT_PLAN.md               Validation protocol and completion gates
docs/RESEARCH_MANUSCRIPT.md           Working manuscript and tiny pilot result
docs/DELIVERABLE_GAP_REGISTER.md      Five outputs and remaining gates
docs/NEW_MATHS.md                     NEW results on the verdict layer, with proofs
docs/studies/                         Pre-registrations and results for the real-data studies
```

## Limits and research integrity

- The current set implementations assume linear stable equilibria. The zero-offset special case is incomplete when `b != 0`; the offset-aware extension requires a cohort-calibrated forcing-spread bound.
- There is no evidence yet that cloud or AI-agent systems have a suitable equilibrium state, identifiable local dynamics, bounded alterations, or exchangeable cohorts.
- Synthetic outputs are not production evidence. A trace replay or controlled rollout with an identifiable no-change counterfactual is a later requirement.
- The generic monitoring scaffold remains only for exploratory comparators and should not be cited as the RSR algorithm.
