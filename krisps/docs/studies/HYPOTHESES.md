# Win hypotheses, written 2026-12-11 before running studies 2 and 3

These are fixed before any study-2 or study-3 result is computed. Every
outcome, whether win, tie or loss, will be reported. The miscoverage level is
`α = 0.10` throughout.

## H1 — No false alarms when nothing changed (study 3, OSF GPT-4o series)

**Data.** 6,930 runs of one fixed GPT-4o snapshot on one task, taken every
3 hours from 2025-08-05 to 2025-10-31, 10 repeats per time point. The scoring
rule is the authors' own. The model version never changes, so every alarm is a
false alarm with respect to "the system changed".

**Krisps monitor.** This is Definition B, validity verdict.

- The declared equilibrium time scale is one day, so the state is the daily
  mean score.
- The reference is the first 14 days.
- `S_t` is the split-conformal interval for a day's mean, calibrated on the
  14 reference days.
- `Valid(r) = 0` on a day whose mean falls outside `S_t`.

**Comparators.** All are run on the same series with standard default settings,
calibrated on the same reference period:

- Shewhart 3σ chart per time point;
- CUSUM (k = 0.5σ, h = 5σ);
- Page-Hinkley;
- ADWIN;
- PELT offline change-point detection;
- **matched control:** a Shewhart chart on *daily* means with 3σ limits.

**Prediction.**

- Krisps' false-invalid rate is no more than about α over the monitoring days.
- Per-time-point detectors raise alarms, because the source paper reports
  daily and weekly periodicity.
- Krisps is expected to *tie* the matched daily Shewhart chart. If so, the
  advantage comes from declaring the equilibrium time scale, an RSR design
  principle, and not from new statistics.

## H2 — Per-capability verdicts with honest abstention (study 2, LLMDrift)

**Data.** GPT-4 0314→0613 and GPT-3.5 0301→0613, on the same items, with 8
task scores per item. The scoring functions are the authors' own.

**Krisps monitor.** This is Definition B, continuity verdict, applied per task
`k`:

- The gap is `G_k = acc_new − acc_old`, estimated on a random half A of the
  items.
- The interval is a paired bootstrap at the Bonferroni level `α/8`.
- The verdict is degraded if `sup G_k < −τ`, improved if `inf G_k > τ`,
  continuous if the interval lies inside `[−τ, τ]`, and otherwise undecided.
  The tolerance is `τ = 0.02`.

**Truth.** The point gap on the held-out half B, judged against `±τ`. The
split is repeated 200 times.

**Comparators.**

- Stream detectors (ADWIN, Page-Hinkley, CUSUM) on the per-item correctness
  stream (old items, then new items), per task. Each returns change or no
  change and has no direction-with-abstention.
- A naive point comparison on half A with no interval.

**Prediction.**

- Krisps' wrong-direction verdict rate is at most α.
- The naive comparison makes more wrong-direction calls on small tasks
  (LeetCode with 50 items, SensitiveQ with 100).
- Stream detectors flag change but cannot say which capability degraded.
- **Expected gap filled:** calibrated, per-capability, three-valued verdicts.

## Not claimed

The point accuracy of reference recovery. Study 1 showed a tie on that.
