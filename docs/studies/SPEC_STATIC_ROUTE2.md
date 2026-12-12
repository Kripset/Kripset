# Static Route 2 and study 1 protocol (approved by owner 2026-12-11)

## Static Route 2

The state `y ∈ R^6` holds the six Open LLM Leaderboard v2 scores (IFEval, BBH,
MATH Lvl 5, GPQA, MUSR, MMLU-PRO, each on a 0 to 100 scale).

- `y0` is the base model's scores. It is the reference, the analogue of `m0`.
- `ya` is a fine-tune's scores, the altered state.
- The alteration is `δ = ya − y0`.

No dynamics are observed. This is the repo's offset-aware Route-2 set with
`A' = −I` and `D̄ = 0`:

```text
||(−I)m + ya − δ̄|| <= ε_g
```

which gives a ball.

- **Point:** `ŷ0 = ya − δ̄`, where `δ̄` is the mean alteration over the estimation
  cohort.
- **Set (Euclidean):** `S = {y : ||y − ŷ0||₂ <= ε}`. Here `ε` is the
  split-conformal upper quantile, at level `α`, of `||δ_i − δ̄||` over a
  disjoint calibration cohort.
- **Set (whitened variant, M):** the same construction in the norm
  `||Σ^{-1/2}(·)||`, where `Σ` is the estimation-cohort covariance of `δ`
  (shrunk by 0.1·I). This gives an ellipsoid.
- **Covariate-matched variant (T):** `δ̄` and `ε` are computed within the same
  fine-tune Type. Source Route 2 requires matching on factors that affect the
  alteration. It falls back to the pooled cohort if a Type has fewer than 20
  members.

**Consequence, stated up front.** The static point estimate is identical to the
"cohort mean shift" baseline. Any gain therefore has to come from the
calibrated set, covariate matching and the Definition-B verdicts, not from the
point.

## Monitoring verdicts (Definition B)

- **Validity:**
  - `Valid(r) = 1` if `r ∈ S`, otherwise 0.
  - True reference: `r = y0` of the target's own base. It should be valid at
    a rate of at least `1−α`.
  - Wrong reference: `r = y0` of a different base model of a similar size. It
    should be invalid.
- **Continuity:**
  - The capability functional is `C(y) = mean(y)` (the leaderboard average)
    and the tolerance is `τ = 1` point.
  - The gap is `G = C(ya) − C(y0)`.
  - Over the ball, the extremes are `C(ŷ0) ± ε/√6` (Euclidean) or
    `C(ŷ0) ± ε·||Σ^{1/2}1||/6` (whitened).
  - Verdicts are degraded, continuous or undecided, scored against the true
    gap.

## Comparators (all fitted on the same training groups)

1. **Adapted state:** `ŷ0 = ya`.
2. **Cohort mean shift:** point only.
3. **Ridge regression:** `ya → y0`, with a split-conformal per-target residual
   ball.
4. **k-nearest-neighbour regression (k = 10):** a conformal ball.
5. **Per-coordinate conformal box:** around the mean shift, a Bonferroni box at
   `α/6`.

## Splits and metrics

- **Splits:** 5-fold GroupKFold by base model, so a target's base family never
  appears in training. Inside the training folds, the groups are split 50/50
  into estimation and calibration. Run with `α = 0.10` over 20 random
  repetitions of the inner split.
- **Metrics:**
  - point RMSE versus the true `y0`;
  - set coverage;
  - mean set volume proxy (radius, or the equivalent radius for a box);
  - validity true-accept and wrong-reject rates;
  - continuity verdict accuracy and the undecided rate.
- **Uncertainty:** report per-fold variation. Use a paired Wilcoxon test on
  per-target errors versus the strongest comparator.
