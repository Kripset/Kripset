# Study 11 results: the old version is hidden

502 real pairs, 76 base models. Only two old scores survive (IFEval, MMLU-Pro).

## Estimate accuracy (weak claim 5): one part fixed, one part not
| Estimator | Typical error (RMSE, points) | Anchored has lower error on | p (anchored better) | Rule |
|---|---|---|---|---|
| Population average | 14.5 | 73 of 76 bases | 2e-13 | **P1 pass** |
| New score unchanged | 10.0 | 52 | 4e-5 | **P2 pass** |
| RSR Route 2 mean shift | 10.0 | 58 | 8e-7 | **P3 pass** |
| **N7 anchored recovery (new)** | **8.2** | | | |
| 10-nearest neighbours | 9.2 | | | reported only |
| **Generic ridge regression** | **7.6** | 29 | 0.98 | **P4 fail** |

- The population average is easy to beat here, since even "no change" beats it.
- Ridge had the same inputs and was more accurate. The reverse comparison has p = 0.017, which would
  miss the 0.0125 bar. Accuracy must not be claimed as a Krisps strength.

## Verdicts (weak claim 4): safe but almost silent
| Around | Any wrong verdict (95% upper) | Decided, τ = 0.02 | All 4 old scores inside the set |
|---|---|---|---|
| Mean shift | 0% | 0% | 88.8% |
| **Anchored (new)** | 0.06% (0.17%) | **1.2%** | 89.2% |
| Ridge | 0.5% (1.0%) | 3.9% | 89.7% |
| Anchored point estimate, no set | 44% of calls wrong | 100% | n/a |

- V1 passes, but trivially: a method that rarely speaks is rarely wrong.
- V2 passes (p = 0.001), but 1.2% is not useful.
- The set is ±8 to ±21 points wide, against a 2-point tolerance.
- Coverage is slightly under the 90% target, within what this many families can show.
- The guarantee averages over model families. It is not a promise for each family.

## What this means
Krisps cannot usefully judge a change when the old version was never recorded. A recorded score is
what makes it work: the new-maths thread decided 36.8% from one old record, against 68.8% with both
versions measured (different data and tasks, so compare loosely). The advice for users is to save
per-item results before a model is retired.
