# What the RSR paper added to Krisps: studies 4 to 7 (all pre-registered, real data)

| Study | RSR source | Result | What it adds to Krisps |
|---|---|---|---|
| 4: preserved capability structure | §4, Prop. 5, HC1, PR1 | **Strict form failed.** The graded form is strong but exploratory: 1.1% of change energy lies in 2 directions (GPQA–MUSR). The noise confound is not resolved. | A candidate "structural novelty" detector, which needs confirmation. It is also the first real-data test of HC1. |
| 5: harness offset | Offset b, Prop. 1(b) | **Confirmed.** The offset is significant in 4 of 8 units and flips 2 of 8 verdicts. GPT-4's HotpotQA "improvement" is entirely a format effect. | A "pipeline-sensitive" integrity flag. No current drift tool does this. |
| 6: projection wrapper | Prop. 6(g) | **Confirmed.** 0 violations, and a small RMSE gain (0.5% to 1.3%). | A "never worse" guarantee when sitting on top of any forecaster. |
| 7: budget split | Prop. 8(b) | **Confirmed.** Neyman decides 40.0% against 33.4% for 25:75 and 29.2% for 10:90, at the same error. | A rule for refreshing the baseline, and a warning about stale baselines. |

## Done since

- **Study 8** (subtask resolution): graded structure, but the control for insensitive subtasks failed.
  The GPQA–MUSR pattern above does not hold for strong base models.
- **Study 9** (re-baselining, Prop. 7): passed on paper, no practical gain. No claim.
- **Study 10** (benchmark order, Prop. 6(d)): passed against random and popular orders, level with
  "smallest error bar first".
- **Study 11** (hidden old version): low error, but only 1.2% of checks decided.

## Corrections the manuscript needs

1. The study 2 example "HotpotQA 0.012→0.378" must be flagged as
   pipeline-sensitive.
2. Krisps' claims should rest on verdicts, the integrity flag and the budget
   rule, not on the accuracy of the point estimate. The paper's own
   benchmark found population averages better. Our study 1 tied with ridge and
   nearest neighbours; study 11 beat the population average but lost to ridge.
