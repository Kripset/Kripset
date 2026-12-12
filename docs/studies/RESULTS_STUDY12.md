# Study 12 results: the posterior recovery estimator beats tuned ridge

299 fresh pairs, 175 old models, 121 linked groups, found from Hugging Face lineage and leaderboard
labels only after the estimators were frozen (290 finetunes, 6 adapters, 2 quantisations; 298 from the
Hub, 1 from a leaderboard label). Same task as Study 11 — the new version's 37 scores are known, only
two old scores survive (IFEval, MMLU-Pro) — and no pair overlaps the 502 development pairs. All six
frozen-file hashes matched at run time, and re-running the two frozen scripts reproduced the committed
output files byte-for-byte.

## Estimate accuracy (W1–W3): the candidate wins every pre-registered comparison
| Estimator | Typical error (RMSE, points) | Candidate wins (of 175) | p (candidate better) | Rule |
|---|---|---|---|---|
| Population average | 15.4 | 170 | <1e-4 | **W2 pass** |
| Mean shift (Route 2) | 7.5 | 78 | 4e-4 | reported |
| Unchanged score | 7.4 | 77 | 0.001 | reported |
| Ridge (Study 11) | 7.0 | 166 | <1e-4 | reported |
| Kernel ridge | 6.8 | 159 | <1e-4 | **W3 pass** |
| Tuned ridge | 6.7 | 158 | <1e-4 | **W1 pass** |
| Anchored (Study 11) | 6.1 | 72 | 0.23 | reported |
| **N9c posterior recovery (new)** | **6.0** | | | |

- W1: the change in mean squared error is −21.3% [−24.3, −18.4]. Resampling whole linked groups
  instead of old models gives [−24.2, −17.9], so the gain is not carried by one lineage.
- W3 passes, so the gain is not just the kernel: it belongs to the RSR decomposition, which shrinks
  towards the typical change where ridge shrinks towards the population average.
- The gain over the Study 11 anchored method is not significant (−4.4% [−14.4, +7.4]). Anchoring
  stays competitive; the pre-registered claim was against ridge, and that is the claim met.
- On mean absolute error the ordering changes: unchanged 4.09 and anchored 3.86 beat the candidate's
  4.22. The candidate removes large errors more than typical ones.

## Narrower regions (secondary, Holm over 3): all three pass
| Region | Candidate | Tuned ridge | Change in MSE (95%) | Wins | Holm p | Rule |
|---|---|---|---|---|---|---|
| R1 small changes | 5.32 | 6.24 | −27.2% [−30.6, −23.8] | 118/127 | 3e-4 | **pass** |
| R1 large changes (contrast) | 7.29 | 7.83 | −13.5% [−17.6, −9.5] | 55/64 | – | reported |
| R2 15 training families | 8.02 | 8.38 | −8.4% [−11.5, −5.3] | 119/175 | 3e-4 | **pass** |
| R3 2+ descendants per old model | 5.87 | 6.69 | −22.9% [−27.4, −19.2] | 42/42 | 3e-4 | **pass** |

- The gain survives with only 15 training families but shrinks from 21% to 8%: most of the advantage
  needs the full cohort.
- R3 averages each method over 2+ fresh descendants of one old model — Route 1's idea of several
  altered states of one reference. The full gain survives, winning all 42 groups.

## Verdicts (N10): speaks 6–35× more at the promised error, but no better than ridge
| Rule | Any wrong (95% upper), τ = 0.02 | Decided, τ = 0.02 | Any wrong (95% upper), τ = 0.05 | Decided, τ = 0.05 |
|---|---|---|---|---|
| Study 11 interval rule | 0.0% | 1.7% | 0.0% | 1.3% |
| Blind (assumes the average change) | 0.0% | 0.0% | 4.8% (7.4%) | 17.8% |
| Tuned ridge | 11.3% (15.7%) | 10.6% | 7.6% (11.3%) | 46.4% |
| **Krisps (N10, new)** | **8.8% (12.8%)** | **10.2%** | **6.4% (10.0%)** | **46.7%** |

- V1 **pass**: any-wrong is 8.8% at τ = 0.02, inside the promised 10% — but the 95% interval
  [5.2, 12.8] includes 10, so with 121 calibration families this is not conclusive.
- V2 **pass**: decided share is +8.5 points over the old interval rule [6.3, 10.7] at τ = 0.02 and
  +45.4 [42.5, 48.2] at τ = 0.05, with any-wrong at or under 10% at both thresholds.
- V3 **mixed**: no gain over ridge (−0.4 [−2.0, +1.3] at τ = 0.02), exactly as the development check
  predicted; the gain over blind is +10.2 [7.4, 13.2] at τ = 0.02 and +28.9 [26.2, 31.7] at τ = 0.05.
- Of the verdicts issued at τ = 0.02, 23.3% are wrong on a single benchmark. The promise is family-wise
  (any wrong across the 4 benchmarks), and it holds at 8.8%.
- MATH stays almost silent even at τ = 0.05 (4.6% decided) against BBH 62.0, MUSR 40.6, GPQA 79.5:
  the margin calibration cannot speak where per-benchmark errors are not well separated.

## What this means
The RSR shape of the estimator — shrinking towards the typical change instead of the population
average — is what beats ridge on data it never saw, in every pre-registered comparison and in all
three declared regions. The N10 verdict calibration fixes Study 11's silence: at the same promised
family error it decides 10.2% instead of 1.7% at τ = 0.02 and 46.7% instead of 1.3% at τ = 0.05.
What it does not do is out-decide ridge (V3): the extra speech comes from the calibrated margin, not
from the estimator. Accuracy is the Krisps gain; the verdict rate is shared with tuned ridge.
