# CAFT-2 API (Experimental)

The Cohort-Anchored Flip Test (CAFT-2) is an artefact guard that flags upgrades where the pattern of item flips looks like a scoring-pipeline break or leakage rather than a genuine capability change.

It takes only paired item-level right/wrong answers (`yA`, `yB`) and cohort item difficulties (`b`), so it works for closed API models (GPT, Gemini, Assistant) and open-weight models (DeepSeek, Qwen, Llama, Mistral) alike — weights are never required. It was validated on HELM MMLU pairs spanning both (see `docs/RESULTS_DETECTOR.md`); it has not yet been tested on 2026 flagship models. When a harness/scorer change is unknown, the guard is the protection: the flip pattern itself raises the alarm and the capability verdict should be withheld as pipeline-suspect.

## Usage

```python
import numpy as np
from krisps.caft2 import CAFT2Guard, extract_features

# 1. Extract features for a model upgrade pair
# yA, yB: 0/1 item responses; b: item difficulties from a cohort
features = extract_features(yA, yB, b)

# 2. Setup guard and calibrate on known-good units
guard = CAFT2Guard(alpha=0.05)
guard.fit(calibration_units)  # list of dicts with an "s" key holding features

# 3. Guard a new test upgrade
decision = guard.decide(features)
if decision["CAFT2"]:
    print(f"Flagged as artefact: {decision['attr']} (p_break={decision['p_break']:.4f}, p_leak={decision['p_leak']:.4f})")
```

## Features

CAFT-2 extracts 14+ features including:
- `C1_tbreak_cond`: Conditional flip score for breaks.
- `C2_tleak_cond`: Conditional flip score for leakage.
- `C7_neg_lossslope`: Slope of item-loss probability vs difficulty.
- `C12_swap_kappa`: Logistic-regression flip coefficient.

## References
- `docs/NEW_DETECTOR.md`: Theory and mathematics.
- `docs/RESULTS_DETECTOR.md`: Benchmarking results on HELM MMLU.
