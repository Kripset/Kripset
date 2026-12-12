# Study 4 results: preserved capability structure (pre-registered in PREREG_STUDY4.md)

- **Data:** Open LLM Leaderboard v2, 550 base→fine-tune pairs across 80
  base models, with six benchmarks each.
- **Whitening:** each capability change is divided by its estimated
  evaluation noise.

## Confirmatory results, as registered

| Prediction | Result | Detail |
|---|---|---|
| PR1 (low rank at noise level) | **FAILED** | Eigenvalues: 1.28, 1.83, 9.9, 16.8, 97, 147. The pure-noise edge is 1.22, so `k̂ = 0`. Bootstrap stability: 22%. |
| PR2, PR3, novelty detector | not run | Each one requires `k̂ ≥ 1`, which the registered rule did not give. |
| Sensitivity, noise ×0.5 | `k̂ = 0` | |
| Sensitivity, noise ×2 | `k̂ = 2`, stable | |
| Epoch secondary | **skipped** | Only 18 pairs share the same 4 benchmarks. The rule needed at least 30. |

**Verdict.** The strong, exact form of the paper's constitutional
hypothesis (HC1 with t = 0) is **not supported** for fine-tunes at this
resolution. None of the six whitened directions is unchanged within
evaluation noise.

## Exploratory results (post hoc, not pre-registered; for the next pre-registration only)

**The spectrum is far from flat.**
- The two smallest directions carry 1.1% of the change energy. A random
  2-dimensional subspace would carry 33%.
- On held-out base models (100 splits), the share is 1.3% (90th
  percentile: 1.7%).
- The subspace learned on Qwen bases and the one learned on all other bases
  are 13° apart. Random 2-dimensional subspaces of ℝ⁶ are typically about
  60° to 80° apart.

This is the paper's **graded** form (level 1, `‖LᵀΔ‖ ≤ tρ` with small t):
**rival R2, "graded preservation"**, rather than R0, "no structure".

**What the two near-preserved directions are.**
- Direction 1 is about −0.76·GPQA + 0.65·MUSR.
- Direction 2 is about −0.60·GPQA − 0.74·MUSR.
- Together they span almost exactly the **GPQA–MUSR plane**. Fine-tunes
  barely move these two benchmarks beyond noise.

**Important caveat.** GPQA and MUSR are the noisiest of the six and sit
near chance for most models. "Preserved" here may mean "too insensitive to
register fine-tuning" rather than "a capability that fine-tuning leaves
intact". The two readings cannot be separated with this data. That needs
benchmarks with more items, or per-item data.

## Implications for Krisps

1. The exact-preservation detector, as specified, is not supported on this
   data.
2. A graded version is promising.
   - **What it would be:** a "novelty" score measured relative to the 4
     dimensions that fine-tunes actually move.
   - **How to confirm it:** on new data, with the subspace dimension and
     tolerance fixed in advance from this study (k = 2, with t measured
     here).
   - **Confirmation data needed:** another before/after source with the
     same six benchmarks. Candidates are newer leaderboard submissions
     after the snapshot date, or a disjoint set of pairs.
3. For the RSR paper: this is the first real-data test of HC1.
   - The exact form failed.
   - The graded form is suggested but not yet confirmed.
   - Either way, it is a reportable stage-E3 result.
