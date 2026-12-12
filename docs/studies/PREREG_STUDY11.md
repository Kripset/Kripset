# Study 11 pre-registration: verdicts and estimates when the old version is hidden

**Written:** 2026-12-12, before the code was written or any estimate below computed.

**Already seen on this data (disclosed):** Study 1 (six averages, no anchors) and the
Study 8 change spectra. No estimator that uses anchors has been run.

**Weak claims addressed:** W4 (never tested on a reference Krisps cannot see) and
W5 (point estimates do not beat simple baselines).

## Setting
The new version's full profile is known. The old version is gone, but two of its
published scores survive ("anchors"): IFEval and MMLU-Pro. Everything else about it is
hidden and must be recovered from a cohort of other models with both versions known.

## New maths (NEW, built on RSR Route 2 and Route 3)
- `y` = new profile, `m` = old profile, `δ = y − m`. `P` = anchors, `H` = hidden.
- **N7, anchored recovery.** `m̂_H = y_H − δ̄_H − B(δ_P − δ̄_P)`, with
  `B = Σ_HP (Σ_PP + λI)⁻¹` from the cohort's changes.
  λ = 0.1 × mean diagonal of Σ_PP (the 0.1 shrinkage of SPEC_STATIC_ROUTE2).
  `B = 0` gives back RSR static Route 2.
  With the true moments and λ = 0 this is the best linear predictor, so its mean squared
  error is below Route 2's by `Σ_HP Σ_PP⁻¹ Σ_PH`, which is never negative (standard result).
- **N8, hidden-reference verdict.** For K capabilities let `R = max_k |m_k − m̂_k| / s_k`.
  `q` is the split-conformal `1 − α` quantile of R over calibration families, one
  random pair per family. `J_k = m̂_k ± q s_k`. Give a verdict only if it is the same for
  every value in `J_k`.
  *Guarantee:* if families are exchangeable, P(any wrong verdict) ≤ α.
  *Proof:* if every `m_k ∈ J_k`, each verdict is right at the true `m_k`. That event has
  probability at least 1 − α by split conformal. ∎
  *Limit:* this probability averages over model families. It is not a promise for each
  fixed family, unlike the two-version test.
- "Capability" here is the score on the fixed benchmark items, so it is known exactly
  once measured.

## Data
Open LLM Leaderboard per-model result files, as Study 8. Duplicate (fine-tune, base) rows
dropped; pairs with a missing score or a limited run dropped. All splits are by base model.
- **Point accuracy:** 35 hidden subtasks (the 37 of Study 8 minus the anchors).
- **Verdicts:** K = 4 hidden capabilities: BBH, MATH-hard, MUSR (item-weighted means of
  their subtasks) and GPQA-extended. τ = 0.02, α = 0.10. Sensitivity: τ = 0.05.

## Procedure
20 repetitions of 5-fold splitting by base. Point estimates are fitted on all training
families. For verdicts, training families are halved into estimation and calibration.
`s_k` is the SD of estimation-half residuals.

**Estimators:** population average of old scores; new score unchanged; Route 2 mean
shift; **N7 anchored**; generic ridge and 10-nearest-neighbour regression on the same inputs
(new profile + anchors).
Ridge picks its penalty from {0.1, 1, 10, 100, 1000} by grouped CV in training.

**Every family has equal weight.** Errors are averaged within a base first.

## Pass rules
- **P1–P4:** N7 has lower squared error than (P1) population average, (P2) unchanged score,
  (P3) Route 2 mean shift, (P4) generic ridge. One-sided Wilcoxon across bases, p < 0.0125 each.
  P1 is the weak claim as written. P4 is the hard test.
  KNN is reported only.
- **V1:** wrong-verdict rate (any of 4 capabilities) ≤ 10%, with the 95% one-sided upper
  bound from a bootstrap over bases also ≤ 10%.
- **V2:** N8 with anchors decides more than N8 around the Route 2 mean shift
  (Wilcoxon across bases, p < 0.05).
- **Reported:** the same verdicts around ridge; a naive call from the point estimate alone; coverage.

All outcomes are reported. Nothing is re-tuned.
