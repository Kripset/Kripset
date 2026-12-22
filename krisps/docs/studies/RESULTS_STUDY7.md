# Study 7 results: splitting an evaluation budget (pre-registered in PREREG_STUDY7.md)

- **Data:** LLMDrift, 8 tasks × 2 version changes, 200 splits.
- **Budget:** at most 200 items per unit, unpaired.
- **Verdict:** direct test at family-wise α = 0.10.

| Split rule (old share) | Decided | Wrong verdicts | 95% upper bound | Within α/8 = 1.25%? |
|---|---|---|---|---|
| 10% old (stale baseline) | 29.2% | 0.28% | 0.53% | yes |
| 25% old (common practice) | 33.4% | 0.44% | 0.73% | yes |
| 50% old | 36.3% | 0.12% | 0.32% | yes |
| **Neyman** (`sqrt(v_o) : sqrt(v_n)`) | **40.0%** | 0.34% | 0.61% | yes |

## Pre-registered outcomes

- **P7.1 confirmed.**
  - Neyman versus 25:75: Neyman decided 367 units where 25:75 did not, and
    the reverse happened in 156 (p = 6e-21).
  - Neyman versus 10:90: 458 against 112 (p = 7e-51).
- **P7.2 confirmed.** Every rule stayed within its error limit.
- **Descriptive (not registered):** Neyman also beat an even 50:50 split,
  40.0% against 36.3%.

## Inference for Krisps

This is the paper's Prop. 8(b) in practice: **the baseline is the
bottleneck**.

- Spending the budget mainly on the new version decides 7 to 11 points
  fewer capabilities, at the same error.
- Krisps can prescribe the split before the evaluation runs.
- Krisps can also warn when a "known" old score is really an unrefreshed
  estimate.
- A paired design (the same items for both versions, as in upgrade 1)
  remains better than any unpaired split whenever it is possible.
