# Study 10 pre-registration: which benchmark to run first

**Written:** 2026-12-12, before any ordering or gap below was computed.
**Seen already (disclosed):** the levels study's overall decided shares on Epoch pairs
within a model group (24–38%), and the first rows of each score file.

**Idea (RSR Prop. 6(d)):** a channel is worth the width it removes. For Krisps, the useful
version is: run first the benchmark most likely to turn "can't tell" into a verdict.

## Data
Epoch Benchmarking Hub, 2026-12-12 download, the eight Epoch-run files with a standard error:
gpqa_diamond, frontiermath, math_level_5, otis_mock_aime_2024_2025, simpleqa_verified,
swe_bench_verified, chess_puzzles, mystery_game_puzzles. Rows need a score, SE > 0, date and organisation.
- One configuration per model group: the one scored on most of the eight files (ties: first
  alphabetically). Groups come from `model_metadata.csv`; unlisted versions are their own group.
- A pair is two consecutive releases from one organisation (by earliest date; tied dates
  alphabetically) sharing at least 3 benchmarks.

## Rules compared (learned only from other organisations)
1. **Krisps value:** highest average predicted chance of a verdict, i.e. the closed-form
   P(decided | gap, SE) averaged over training pairs' observed gaps and SEs. NEW rule.
2. **Width only:** smallest median SE, the literal reading of Prop. 6(d).
3. **Popularity:** most models scored.
4. **Random:** exact average over all orders.

Verdict: the direct three-way test, τ = 0.02, unpaired SE, per-benchmark level 0.10/m with m the
number shared. The verdict per benchmark does not depend on order; only how early it arrives does.

## Outcome and pass rule
Main outcome: share of pairs with a verdict from the **first** benchmark run.
Also reported: average decided share over all stopping points (k = 1…m).
**Pass** if the Krisps rule beats random AND popularity on the main outcome: one-sided
sign-flip test on organisation means, p < 0.025 each. Needs at least 8 organisations, else "inconclusive".
Versus "width only" is reported. There is no held-out truth, so no error rate is claimed.
