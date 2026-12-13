# Krisps

Krisps is a statistical test for one question: after a model update, did a specific capability get worse, better, or stay the same? Can the error rate be guaranteed and fixed before the run, not a tuned threshold.

Benchmark scores are noisy. A raw before-and-after comparison can make a stable model look broken. In the LLMDrift study of the GPT-4 and GPT-3.5 March-to-June 2023 changes, a simple comparison gave the wrong verdict 12.9% of the time; Krisps gave the wrong verdict 0.4%. Drift detectors caught only about 40% of real changes and could not say which capability moved.

Krisps estimates a **reference state**, a set-valued range for where each capability should sit, rather than a single number. It compares new results to that range and returns one of four verdicts: **worse**, **better**, **no change**, or **undecidable**. It abstains when the evidence is too thin: it decided 58% of cases on that dataset. The per-capability error limit is declared in advance, not tuned after seeing the data.

To guard against scoring-pipeline artefacts (such as answer-parsing breaks hidden inside model updates), Krisps pairs with **CAFT-2**, a cohort-anchored test. On fresh HELM MMLU data, CAFT-2 caught 27% of hidden 5% scoring breaks and 91% of 10% breaks with 0 of 48 false alarms, where standard change tests caught none. This does not change Krisps' primary per-capability verdicts; it acts as an orthogonal pipeline guard.

**Krisps works on both closed and open-weight models.** The core verdicts and the CAFT-2 guard need only paired item-level right/wrong answers on the same questions before and after an update; they never need model weights, so they apply unchanged to API-only models such as GPT, Gemini, and Assistant and to open-weight models such as DeepSeek, Qwen, Llama, and Mistral. The two regimes differ only in ground truth. For closed models, a retired or rerouted snapshot cannot be re-run, so Krisps verdicts compare the new model against the archived item record captured before the change. For open-weight models, the old weights can be downloaded and re-run at any time (for example on Ollama or vLLM) as a true, re-runnable reference — which is how the archived-record method was validated, and which can also test harness, template, and quantisation variants locally at zero API cost. Tested closed-model evidence includes the LLMDrift GPT-4/GPT-3.5 pairs below and the Research, Google, and OpenAI pairs in the HELM CAFT-2 study; tested open-weight evidence includes the 299-model Hugging Face lineage study and the Meta, Mistral, Qwen, AI21, and DeepSeek pairs in the same study. The 2026 flagships named as targets in [docs/WHY_KRISPS.md](docs/WHY_KRISPS.md) have not yet been run.

RSR started in clinical simulations. Krisps asks whether the same mathematics can describe model updates and other autonomous-system changes. That transfer is still a hypothesis, not a result.

## What models were tested

This repository reports real-data studies on closed API models and open-weight models (**independent** families and sources):

### 1. LLMDrift (OpenAI GPT series)
- **Models:** GPT-4 (0314 → 0613), GPT-3.5 Turbo (0301 → 0613)
- **Source:** [Chen, Zaharia & Zou 2023](https://github.com/lchen001/LLMDrift) — Apache-2.0
- **Studies:** 2 (verdicts), 3 (GPT-4o false alarms), 5 (harness offset), 7 (budget split), 9 (GPT-4o re-baseline), levels (1%/5%/10% error calibration)
- **Benchmarks:** 8 task-level scorers on paired item data (PRIME, COUNTAHAPPYNUMBER, HOTPOTQA, USMLE, ARC, OPINIONQA, LEETCODE_EASY, SENSITIVEQ)
- **Scope:** Two version pairs per family, 200 half-split replications, 2000 bootstrap replicates per task.

### 2. Open LLM Leaderboard / Hugging Face lineage (Study 12 + Studies 1, 4, 6, 8, 11)
- **Fresh models tested:** **299** new Hugging Face models
- **Prior/base models:** **175** old models identified from Hub lineage tags and leaderboard labels
- **Linked groups:** **121** calibration families
- **Relation types:** 290 fine-tunes, 6 adapters, 2 quantizations, 1 leaderboard label
- **Source:** Open LLM Leaderboard v2 (no licence stated) + Hugging Face Hub lineage — not redistributed; fetch scripts provided

**Tested model families (Study 12 fresh pairs):**

| Base family | Fresh pairs | Fresh models | Notes |
|---|---|---|---|
| **Llama** (meta-llama) | 119 | 119 | Llama-3.1-8B/70B, Llama-3.3-70B, Llama-3-Base, Llama-3.2, Tulu-3, etc. |
| **Qwen** (Qwen) | 25 | 25 | Qwen2.5-Coder 7B/14B/32B, Qwen/Qwen2.5-*, etc. |
| **Mistral / Nemo** (mistralai, nbeerbower) | 23 | 23 | Mistral-7B, Mistral-Nemo 12B, variants |
| **Granite** (ibm-granite) | 11 | 11 | Granite-3.0/3.1 1B/2B/3B/8B base & instruct |
| **Gemma** (google) | 7 | 7 | Gemma-1.1-2B, Gemma-2-9B variants |
| **SmolLM** (HuggingFaceTB) | 6 | 6 | SmolLM2 360M/1.7B/360M-Instruct |
| **Yi** (01-ai) | 5 | 5 | Yi-6B, Yi-1.5-34B, Yi-9B |
| **Phi** (microsoft) | 2 | 2 | Phi-2, Phi-3-small |
| **Falcon** (tiiuae) | 1 | 1 | Falcon3-Mamba-7B |
| **Salamandra** (BSC-LT) | 1 | 1 | salamandra-7b |
| **Hymba** (nvidia) | 1 | 1 | Hymba-1.5B-Base |
| **GPT-Neo** (EleutherAI) | 1 | 1 | Kimargin/GPT-NEO-1.3B-wiki → EleutherAI/gpt-neo-1.3B (not OpenAI) |
| **INTELLECT** (PrimeIntellect) | 1 | 1 | INTELLECT-1 |
| **Other / unmatched** | 96 | 96 | 80+ additional fine-tune authors (prithivMLmods, nbeerbower, Sakalti, EpistemeAI, ValiantLabs, allenai, etc.) |

**Key distinction:** Study 12 tested **no OpenAI GPT-4 or GPT-3.5 models**. The only “GPT” entry is a fine-tune of **EleutherAI/gpt-neo-1.3B** (an open-source GPT-Neo model), not an OpenAI model.

### 3. CAFT detector (HELM MMLU)
- **Calibration:** 15 training-lab pairs × 4 subject blocks = 60 units (OpenAI, Meta, Mistral, Writer, 01-ai, Microsoft)
- **Test:** 12 held-out pairs × 4 blocks = 48 units (Research, Google, Qwen, Cohere, AI21, DeepSeek)
- **Source:** HELM MMLU (crfm-helm-public/mmlu) — regenerable, not committed
- **Models include:** GPT-4 family (0613, 1106-preview, turbo-2024-04-09, 4o-2024-05-13, 4o-2024-08-06, 4o-mini), GPT-3.5-turbo-0613, Llama-2/3/3.1 families, Mistral/Mixtral, Gemma, Command, Qwen, Yi, Phi-2, Jamba, DeepSeek, Assistant, Gemini

### 4. Epoch Benchmarking Hub
- **Pairs:** 131 consecutive releases from 13 organisations
- **Source:** Epoch Benchmarking Hub — CC BY 4.0 (decided share only, no held-out truth)
- **Studies:** Levels (decided share at 1%/5%/10%), Study 10 (benchmark ordering)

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

### Use the CAFT-2 reusable API

`krisps.CAFT2Guard` is the public artefact guard. It takes paired item-level right/wrong answers (`yA`, `yB`) and cohort item difficulties (`b`), so it works on closed API models and open-weight models alike — weights are never required. Full reference: [`docs/CAFT2_API.md`](docs/CAFT2_API.md).

```python
import numpy as np
from krisps import CAFT2Guard, extract_features

# yA, yB: 0/1 item responses for the old and new model on the same items
# b: item difficulties fitted on an independent cohort (see rasch_jml)
features = extract_features(yA, yB, b)

# Calibrate on known-good upgrade pairs (list of {"s": feature_dict})
guard = CAFT2Guard(alpha=0.05)
guard.fit(calibration_units)

# Guard a new upgrade before issuing a capability verdict
decision = guard.decide(features)
if decision["CAFT2"]:
    print(f"Pipeline-suspect ({decision['attr']}): "
          f"p_break={decision['p_break']:.4f}, p_leak={decision['p_leak']:.4f}")
else:
    print("No artefact signal — safe to issue the capability verdict")
```

For cohort difficulties from a models × items response matrix, use `krisps.caft2.rasch_jml(Y)` (NaN = missing). The guard is experimental and has not been tested on 2026 flagship models.

## Repository map

```text
src/krisps/                           Library code: RSR, monitoring, and verdicts
experiments/                          Study scripts, configs, and small result files
docs/INDEX.md                         Map of the theory, studies, and internal notes
docs/studies/                         Pre-registrations and results for real-data studies
docs/studies/EVIDENCE_MAP.md          Model families, sources, code, results, and output gaps
docs/NEW_MATHS.md                     Verdict-layer maths and proofs
docs/NEW_DETECTOR.md                  CAFT detector maths and limits
results/                              The committed Route-2 pilot
```

The document index separates current work from review notes and superseded material.

## Limits and research integrity

- **Closed vs open weights.** Krisps needs paired item-level right/wrong answers, not weights, so it works on closed API models and open-weight models alike. The limit is ground truth, not access to weights: once a closed snapshot is retired or rerouted it cannot be re-run, so verdicts must rely on item records archived before the change; if nothing was archived, the old model is lost. For open-weight models the old weights can be re-run locally at any time, but the verdict then depends on the local serving stack (backend, chat template, quantisation), so a stack change can mimic a model change — that pipeline sensitivity is itself flagged by Study 5 and the CAFT-2 guard. The 2026 flagship models listed as targets have not been tested yet.
- The current set implementations assume linear stable equilibria. The zero-offset special case is incomplete when `b != 0`; the offset-aware extension requires a cohort-calibrated forcing-spread bound.
- There is no evidence yet that cloud or AI-agent systems have a suitable equilibrium state, identifiable local dynamics, bounded alterations, or exchangeable cohorts.
- Synthetic outputs are not production evidence. A trace replay or controlled rollout with an identifiable no-change counterfactual is a later requirement.
- The generic monitoring scaffold remains only for exploratory comparators and should not be cited as the RSR algorithm.
