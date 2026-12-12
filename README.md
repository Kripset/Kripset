# Krisps — Reference State Recovery Research Lab

Krisps is a statistical test for one question: after a model update, did a specific capability get worse, better, or stay the same?

Benchmark scores are noisy. A raw before-and-after comparison cries wolf. On the GPT-4 and GPT-3.5 March-to-June 2023 changes, a simple comparison gave the wrong verdict 12.9% of the time. Krisps was wrong 0.4%. Drift detectors caught only about 40% of real changes and couldn't say which capability moved.

Krisps estimates a **reference state**, a set-valued range for where each capability should sit, rather than a single number. It compares new results to that range and returns one of four verdicts: **worse**, **better**, **no change**, or **undecidable**. It abstains when the evidence is too thin (it decided 58% of cases on that dataset). The per-capability error limit is a guarantee set in advance, not a tuned threshold.

This is an experimental platform for developing and validating **Reference State Recovery (RSR)**, a set-valued framework for estimating an unobserved counterfactual equilibrium under structural change. The original paper is clinical and simulation-focused; this project studies whether its mathematics can transfer to autonomous software systems. The transfer is an open hypothesis, not a result.

## Source audit first

Start with [the source audit](docs/RSR_SOURCE_AUDIT.md). It explains the RSR equations, Routes 1-3, the preregistered protocol's negative primary comparisons, and the conditions a cloud or agent application would need to satisfy. Do not interpret the former workload-conditioned anomaly simulator as RSR.

The original local project contains Route-1 and Route-3 demonstrations and a Lean formal core in [Reference-State-Recovery](../Reference-State-Recovery/). This lab is the separate transfer and benchmark workstream, not a replacement.

## Equation-driven implementation

`src/krisps/rsr.py` implements:

- The exact ellipsoid for the zero/known-forcing-offset norm-bounded class
- Route-2 centered estimates and ellipsoids
- A bounded-forcing-offset membership set with a conservative outer-radius bound
- Finite-sample calibration quantiles, membership checks, and projection onto a bounded ellipsoid
- Known-basis Route-1 extrapolation and partial Route-3 preserved-structure/level evidence channels

It does **not** yet estimate dynamics from telemetry, infer onset or drift bases, solve full constrained sets, or calibrate real-system evidence.

The provisional **RSR-grounded monitoring layer** (`src/krisps/monitoring.py`) adds reference-set compatibility, a lifetime-budgeted update ledger, and linear capability-gap intervals. It is not an anomaly detector and does not claim that nominal RSR set coverage alone calibrates arbitrary reference-verdict error. See the [monitoring specification](docs/RSR_GROUNDED_MONITORING.md) and its explicit assumptions and evidence boundary.

### Running the benchmark

```bash
python -m pip install -e '.[dev]'
krisps-rsr-route2-benchmark --config configs/rsr_route2.yaml --output results/route2
```

The benchmark varies shared alteration and forcing-offset size, comparing zero-offset and offset-aware Route-2 with adapted state and cohort level comparators. It writes raw target-level data, replicate summaries, aggregate descriptive summaries, and a manifest. These are mechanism checks only; no confirmatory tests or cloud/agent validation are claimed.

The included [small pilot report](results/route2_pilot/REPORT.md) records an 18-replicate descriptive run. It demonstrates the offset failure mechanism but is far below the evidence needed for a claim.

## New results built on RSR (tagged NEW)

These extend the RSR verdict layer (Definition B, Props. 6(b), 8(b), 8(c)); they are not RSR results. Maths in [docs/NEW_MATHS.md](docs/NEW_MATHS.md), pre-registration in [docs/PREREG_NEWMATHS.md](docs/PREREG_NEWMATHS.md), results in [docs/RESULTS_NEWMATHS.md](docs/RESULTS_NEWMATHS.md), code in `src/krisps/verdict.py`.

- **Clear-then-share (default).** A step-down procedure that keeps the strict family-wise promise and decided 3.9 points more LLMDrift checks than Bonferroni. Its guarantee is proven under the stated assumptions; the proof is self-reviewed, not externally reviewed.
- **Why observed error sits far below the limit.** The worst-case family error is reached only when every true gap sits on ±τ; the observed error is predicted from the gaps (0.54% predicted, 0.43% observed).
- **A ceiling on "can't tell".** No valid method decides more than about 86% of the LLMDrift checks; most remaining undecided cases need more items, not better statistics.
- **Unseen reference.** Verdicts against an old score that is never re-run keep the error guarantee, but decide about half as often.
- Plain Holm is *not* valid for three-way verdicts.
- **CAFT-2 artefact guard (NEW).** Tests whether an upgrade's item flips look like a capability change, using item difficulty measured on other labs' models. On fresh HELM MMLU data it caught 27% and 91% of injected scoring breaks that hit 5% and 10% of items, with 0 of 48 false alarms on real upgrades. Accuracy-change and change-point tests caught 0%. Maths in [docs/NEW_DETECTOR.md](docs/NEW_DETECTOR.md), pre-registration in [docs/PREREG_DETECTOR_v2.md](docs/PREREG_DETECTOR_v2.md), results in [docs/RESULTS_DETECTOR.md](docs/RESULTS_DETECTOR.md), code in `experiments/new_detector/`.

### Capabilities tested on real data

Each one was pre-registered before it was run. "Package" means it is in `src/krisps/`; "study script" means it is in [experiments/real_data/](experiments/real_data/) and not yet in the package.

| Capability | What it does | Evidence | Where |
|---|---|---|---|
| **Pipeline-sensitive flag** | Tells a real capability change from a change in how answers are scored | Scoring effects were significant in 4 of 8 checks and changed 2 of 8 verdicts. GPT-4's HotpotQA jump from 0.012 to 0.378 was a format effect ([study 5](docs/studies/RESULTS_STUDY5.md)) | Study script |
| **Test-budget rule** | Says how to split test items between the old and new version before the evaluation runs | Decided 40.0% of checks, against 33.4% for a 25:75 split and 36.3% for an even split, all within the error limit ([study 7](docs/studies/RESULTS_STUDY7.md)) | Study script |
| **Never-worse wrapper** | Corrects any outside forecast with the Krisps set. When the set covers the truth, the corrected forecast is never worse | 0 violations in 11,000 test units per forecaster; typical error fell 0.5% to 1.3% ([study 6](docs/studies/RESULTS_STUDY6.md)) | Package (`Ellipsoid.project`) and study script |
| **Benchmark-order rule** | Picks which benchmark to run first | The first benchmark gave a verdict for 67.9% of 131 release pairs, against 41.6% for random order, 29.0% for most popular first and 67.2% for smallest error bar first ([study 10](docs/studies/RESULTS_STUDY10.md)) | Study script |
| **Anchored recovery** | Estimates a retired version's missing scores from the few that survive | Typical error 8.2 points, against 14.5 for the population average and 7.6 for ridge regression. Verdicts stayed within the error limit and decided 1.2% of checks ([study 11](docs/studies/RESULTS_STUDY11.md)) | Study script |
| **Preserved-structure map** | Finds the capability directions that fine-tuning barely moves, the basis for a future novelty detector | 23 of 37 directions were strongly but not exactly preserved, and the pattern carried over between model families ([study 8](docs/studies/RESULTS_STUDY8.md)) | Study script |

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
