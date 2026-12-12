# Krisps

Krisps is a statistical test for one question: after a model update, did a specific capability get worse, better, or stay the same?

Benchmark scores are noisy. A raw before-and-after comparison can make a stable model look broken. In the LLMDrift study of the GPT-4 and GPT-3.5 March-to-June 2023 changes, a simple comparison gave the wrong verdict 12.9% of the time; Krisps gave the wrong verdict 0.4%. Drift detectors caught only about 40% of real changes and could not say which capability moved.

Krisps estimates a **reference state**, a set-valued range for where each capability should sit, rather than a single number. It compares new results to that range and returns one of four verdicts: **worse**, **better**, **no change**, or **undecidable**. It abstains when the evidence is too thin: it decided 58% of cases on that dataset. The per-capability error limit is declared in advance, not tuned after seeing the data.

To guard against scoring-pipeline artefacts (such as answer-parsing breaks hidden inside model updates), Krisps pairs with **CAFT-2**, a cohort-anchored test. On fresh HELM MMLU data, CAFT-2 caught 27% of hidden 5% scoring breaks and 91% of 10% breaks with 0 of 48 false alarms, where standard change tests caught none. This does not change Krisps' primary per-capability verdicts; it acts as an orthogonal pipeline guard.

RSR started in clinical simulations. Krisps asks whether the same mathematics can describe model updates and other autonomous-system changes. That transfer is still a hypothesis, not a result.

## Read this first

Start with [the source audit](docs/RSR_SOURCE_AUDIT.md). It explains the RSR equations, Routes 1–3, the preregistered protocol's negative primary comparisons, and the conditions a cloud or agent application would need to satisfy. Do not interpret the earlier workload-conditioned simulator as RSR.

The original project contains Route-1 and Route-3 demonstrations and a Lean formal core in [Reference-State-Recovery](https://github.com/medtechNelson/reference-state-recovery). Krisps is a separate transfer and benchmark workstream, not a replacement.

## Implementation

`src/krisps/rsr.py` implements:

- The exact ellipsoid for the zero/known-forcing-offset norm-bounded class
- Route-2 centred estimates and ellipsoids
- A bounded-forcing-offset membership set with a conservative outer-radius bound
- Finite-sample calibration quantiles, membership checks, and projection onto a bounded ellipsoid
- Known-basis Route-1 extrapolation and partial Route-3 preserved-structure/level evidence channels

It does **not** yet estimate dynamics from telemetry, infer onset or drift bases, solve full constrained sets, or calibrate real-system evidence.

### Run the benchmark

```bash
python -m pip install -e '.[dev]'
krisps-rsr-route2-benchmark --config configs/rsr_route2.yaml --output results/route2
```

The benchmark varies shared alteration and forcing-offset size, comparing zero-offset and offset-aware Route 2 with adapted-state and cohort-level comparators. It writes raw target-level data, replicate summaries, aggregate summaries, and a manifest. These are mechanism checks only; no confirmatory tests or cloud/agent validation are claimed.

The included [small pilot report](results/route2_pilot/REPORT.md) records an 18-replicate descriptive run. It demonstrates the offset failure mechanism but is far short of the evidence needed for a claim.

## Repository map

```text
src/krisps/                           Library code: RSR, monitoring, and verdicts
experiments/                          Study scripts, configs, and small result files
docs/INDEX.md                         Map of the theory, studies, and internal notes
docs/studies/                         Pre-registrations and results for real-data studies
docs/NEW_MATHS.md                     Verdict-layer maths and proofs
docs/NEW_DETECTOR.md                  CAFT detector maths and limits
results/                              The committed Route-2 pilot
```

The document index separates current work from review notes and superseded material.

## Limits and research integrity

- The current set implementations assume linear stable equilibria. The zero-offset special case is incomplete when `b != 0`; the offset-aware extension requires a cohort-calibrated forcing-spread bound.
- There is no evidence yet that cloud or AI-agent systems have a suitable equilibrium state, identifiable local dynamics, bounded alterations, or exchangeable cohorts.
- Synthetic outputs are not production evidence. A trace replay or controlled rollout with an identifiable no-change counterfactual is a later requirement.
- The generic monitoring scaffold remains only for exploratory comparators and should not be cited as the RSR algorithm.
