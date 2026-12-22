# Study 6 results: projection "never worse" wrapper (pre-registered in PREREG_STUDY6.md)

- **Data:** Open LLM Leaderboard, 550 pairs.
- **Units:** 11,000 test units in total (20 repeats × 550).

| Estimator | Projection active | Violations on covered units (P6.1) | RMSE before → after | One-sided Wilcoxon p (P6.2) | Largest increase when uncovered |
|---|---|---|---|---|---|
| Ridge | 4.3% | **0** | 25.48 → 25.36 | 8e-39 | 9.9 (always within the theoretical bound) |
| kNN | 6.9% | **0** | 25.43 → 25.09 | 6e-76 | 10.4 (always within the theoretical bound) |

**Outcome.**
- **P6.1 confirmed:** zero violations, as the theorem requires.
- **P6.2 confirmed:** projection reduced the squared error, with a very
  significant test result. The effect is **small**: a 0.5% to 1.3% drop in
  RMSE, because the Krisps ball is wide and the projection is rarely active.
- **Coverage:** 88.5%, against the nominal 90%.

**What this gives Krisps.** Krisps can sit on top of any forecaster: a
scaling-law prediction, a leaderboard regression, or a vendor claim.

- When the Krisps set covers the truth (at least 1 − α of the time), the
  projected forecast is never worse.
- When it does not, the extra error is bounded by how far the truth lies
  outside the set.
- The gain grows as the set narrows, for example with the paired errors of
  upgrade 1 or with preserved structure.

This is a complement-not-rival story that is good for adoption, though the
gain measured here is modest.
