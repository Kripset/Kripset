# Study 7 pre-registration: how to split an evaluation budget between old and new versions (RSR Prop. 8(b))

**Written:** 2026-12-12, before running.

## Theory

**Prop. 8(b).** Detection power is capped by the precision of the baseline.

For an unpaired design with `n_o` old-version items and `n_n` new-version
items:
- the gap's variance is `v_o/n_o + v_n/n_n`;
- at a fixed total `N`, it is minimised by the Neyman split
  `n_o/n_n = sqrt(v_o/v_n)`.

**Common practice** spends most of the budget re-running the new version.
Here that is represented by a 25% old : 75% new split, and by a 10% old
"stale baseline" split.

## Design

- **Data:** LLMDrift, 8 tasks × 2 version changes, the same units as
  study 2.
- **Repetitions:** 200 random half-splits.
  - One half supplies the items for the verdict.
  - The other half gives the truth label (degraded, improved or
    continuous at τ = 0.02).
- **Budget:** for each unit, a total of `N = min(200, half size)` items.
  - Old and new use **disjoint** item draws (unpaired).
  - Split rules: old share ∈ {0.10, 0.25, 0.50, Neyman}.
  - The Neyman share is `sqrt(v_o)/(sqrt(v_o) + sqrt(v_n))`, using the
    verdict half's item variances.
- **Verdict:** the direct test with unpaired σ, at family-wise α = 0.10
  (α/8 per unit).

## Predictions

- **P7.1.** Neyman decides at least as many units as the 25:75 split, and
  strictly more than the 10:90 split.
  - Test: paired comparison over reps × units, one-sided sign test,
    p < 0.05.
- **P7.2.** All split rules keep the wrong-verdict rate within the
  per-unit limit α/8. The 95% Wilson upper bound is used.
- **Reported:** the decided share and error for each split rule.
