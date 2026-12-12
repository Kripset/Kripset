# Study 12 pre-registration: can a Krisps estimator beat ridge regression?

**Written:** 2026-12-12, before any candidate below was run and before any fresh-pair score was opened.
**Task:** as Study 11. The new version's 37 scores are known. Only two old scores survive (IFEval,
MMLU-Pro). Recover the 35 hidden old subtask scores.
**Start point (already known):** ridge 7.6 points, anchored recovery 8.2, population average 14.5.

## Two separate data sets
- **Development:** the 502 Study 11 pairs (76 old models). All tuning and all choices happen here.
- **Final test:** fresh pairs, found from model lineage on the Hugging Face Hub and from leaderboard
  labels that Study 11 could not match. Neither the old nor the new model may appear anywhere in the
  development pairs. Scores come from the same leaderboard files.
  Merges of several models count only if every listed parent resolves to one parent. Limited runs and missing scores are dropped.
  The test is opened **once**, after the chosen estimator is frozen in a file with its hash.

## Candidates (NEW, built on RSR)
All use RSR's decomposition old = new − change, so they shrink towards Route 2 ("typical change")
where ridge shrinks towards the population average.
- **N9a residual ridge:** ridge on the change, from (new profile, surviving old scores).
- **N9b:** N9a with a separate penalty for each hidden score.
- **N9c posterior recovery:** Gaussian prior on old profiles and on changes, both learned from the
  cohort; the estimate is the posterior mean given the new profile and the surviving scores.
- **N9d kernel residual:** N9a with a smooth (RBF) kernel instead of a straight line.
- **N9e:** equal-weight average of the best two of the above.
Each may use raw or logit scores and an optional separate treatment of the surviving-score changes.

## Baselines, given the same tuning effort
Population average, unchanged score, Route 2 mean shift, Study 11 anchored, Study 11 ridge, and
**tuned ridge** (raw or logit, shared or per-score penalty, same penalty grid), and **kernel ridge**
on the old score directly (same kernel grid as N9d).

## Selection
Grouped cross-validation by old model on the development pairs, equal weight per old model, lowest
mean squared error on raw scores. One Krisps candidate and one setting per baseline go forward.

## Final test and pass rules
Models are fitted on all development pairs. Error is averaged within each fresh old model, then across them.
- **W1 (the claim):** chosen candidate beats tuned ridge. Pass if the 95% bootstrap interval (over old
  models, 10,000 draws) for the change in mean squared error is entirely below 0.
- **W2:** same against population average.
- **W3:** same against kernel ridge. If W1 passes and W3 fails, the gain belongs to the kernel and not
  to RSR, and must be described that way.
- The size of the gain and its interval are reported whatever happens. Fewer than 20 fresh old models = "inconclusive"
  for a fail.

## Narrower regions, declared now so they cannot be picked afterwards (secondary, Holm over 3)
1. **Small changes:** fresh pairs whose surviving scores moved less than the development median.
2. **Few training families:** fitted on 15 random development families (50 draws).
3. **Several surviving descendants:** old models with 2+ new versions, averaging each method's estimates
   over them (RSR Route 1's idea of several altered states of one reference). Ridge is averaged too.

A loss is reported as a loss.

## Frozen choices (written 2026-12-12 after development tuning, before any fresh score was downloaded)
- **Krisps candidate:** N9c posterior recovery, raw scores, 2% shrink towards the diagonal (development error 6.92 points).
  The first grid stopped at its edge, so it was extended downwards; 2% stayed best. The N9e averages were worse (6.98, 7.04).
- **Tuned ridge:** strengthened after the first round so the comparison is fair. It also gets the surviving-score
  changes, a wider penalty grid and a separate penalty per score (development error 7.30, from 7.59 in Study 11).
- **Kernel ridge:** development error 7.48.
- **Fresh set from names and lineage only:** 299 candidate pairs, 175 old models. Final counts depend on missing scores.
- Extra sensitivity check: resampling whole groups of linked fresh models, since some old models are themselves
  descendants of another fresh old model.
- SHA-256 frozen.json: 7d7bfe8c7c418ceef8cb99d11784417635fec52b92ea98e33553d41991121d3d
- SHA-256 common.py: aaf4d0ba3c4af8d21c5d40f49aa17dd6b7b872ddced41e1d08f08729f76c7664
- SHA-256 final.py: 73f7f46b76b484454af62d1a1af95d99dbd92c376850849978cf5c238a3eee3e
- SHA-256 fresh_pairs.csv: 009757ceb23b1975e4b259eb1a2c04aaf131577e09ba7f289fb926a35f1571ab

## Verdict part, added before any fresh score was looked at (only file and pair counts had been printed)
**NEW idea (N10, verdict calibration).** Study 11 calibrated the width of a set that must contain all four old
scores, so it was almost never wrong and almost never spoke. N10 calibrates the event we promise about: "at least
one wrong verdict for this model". Each rule (drop, gain, no change) only gets stricter as one margin grows, so every
calibration family has a smallest safe margin, and the conformal quantile of those margins is used.
- Promise: for a new model family exchangeable with the calibration families, P(any wrong verdict across the
  4 benchmarks) <= 10%. It averages over families, never over benchmarks. With out-of-fold calibration errors, as here, it is approximate.
- Development check (nested): decided 15.9% against 3.8% for the old rule at tau = 0.02, and 44.2% against 3.2% at 0.05,
  with any-wrong rates 9.7% and 10.4%. Ridge decided 15.7% and 45.4%, so no gain over ridge is expected here.
- **V1:** any-wrong rate on fresh pairs at most 10% at tau = 0.02 (the 95% interval is reported; tau = 0.05 is secondary).
- **V2:** decided share higher than the old rule, 95% interval above 0.
- **V3:** decided share higher than ridge and than a blind rule that assumes the average change. Reported either way.
- SHA-256 verdicts.py: 346b5216432768d7830b9d5c9a74506ae1938588da6f3906e807db1d1142232f
- SHA-256 final_verdicts.py: 0f506b890c9145d82b83685fe91273de1d6ff8a8a01eaea1af8ea67276fc9486
