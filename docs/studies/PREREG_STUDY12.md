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
