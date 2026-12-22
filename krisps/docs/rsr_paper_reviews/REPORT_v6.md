# RSR v6: the fixed re-test and the search for a hidden link

Two independent agents worked on this round. Neither had built the earlier work.

1. **Fix and re-test** (fix/): repaired every flaw the v5 review found, re-derived the maths and reran the claims under a new freeze. The freeze is dated 2026-12-05T16:03:52Z, the seeds are 760000+, and there are 20 replicates of 400 people. I checked that the freeze hashes match the code and that the primary numbers match results_v6_fix.json.
2. **Hidden link** (ideas/): looked at the per-person data and tested old and new mathematics against it. Every run there is exploratory (seeds 9,770,000+), and nothing in that folder is confirmed.

Everything is simulation. physionet.org and wwwn.cdc.gov are still refused by the proxy.

## What was fixed

- **Two leaks closed.**
  - In v5 the glucose sensor started before the rise. It now starts at admission, and a reading before the rise is scored as a separate competitor.
  - In v5 the treated glucose also fell back to exactly the target (x0, or 1.15·x0 in type 2), so a late sensor average read the answer. Post-onset excess is now additive and independent of x0. A late-sensor average is scored as a competitor in every diabetes scenario, and in the fair scenarios it ties Kreg (steroid 0.070 vs 0.066).
- **HbA1c calibration** is now affine (ADAG-like), with person-level intercept and gain.
- **HbA1c precision** is the between-run CV of 1.1% from Jaisson 2018 ([doi](https://doi.org/10.11613/BM.2018.030708)), scanned from 0.05% to 2%.
- **Statistics.** Bootstrap intervals are now clustered by replicate. They barely differed from the pooled ones.
- **Prostate.** The benign-growth breaker is now genuinely convex and also applies to the old PSA. Route 2 uses a label that can actually be observed.
- **Type 2 diabetes.** The tautological F5 is replaced by a sweep over time since onset.

## Pre-registered results (Holm over six, clustered rule)

| Claim | Route vs Kreg | Ratio | Share closer [clustered 95%] | Verdict |
|---|---|---|---|---|
| H1 prostate, Route 1 two-source PSA fit | 0.635 vs 0.296 | 2.22 | 28.5% [27.7, 29.3] | Fails |
| H2 prostate, Route 2 with an observable label | 0.251 vs 0.296 | 0.83 | 52.9% [51.9, 53.9] | Holds, narrowly |
| H3 prostate, Route 3 one old PSA | 0.260 vs 0.296 | 0.88 | 51.0% [50.0, 52.1] | Fails (lower bound at 50%) |
| H4 steroid hyperglycaemia, Route 1 HbA1c at 1.1% CV | 0.272 vs 0.066 | 4.07 | 13.7% [13.0, 14.4] | Fails |
| H5 steroid hyperglycaemia, Route 2 cohort | 0.043 vs 0.066 | 0.64 | 66.5% [65.4, 67.7] | Holds |
| H6 steroid hyperglycaemia, Route 3 old glucose | 0.042 vs 0.066 | 0.62 | 64.7% [63.7, 65.8] | Holds |

24 of the 26 pre-registered predictions held. The Cramér-Rao bound predicted H4's share closer exactly (13.7%).

What became of the v5 claims:
- F1 survives (Route 1 fails for prostate).
- F2 survives only in the weaker observable-label form. A label taken from cancer-free men fails badly (ratio 4.10).
- F3 falls.
- F4 falls. v5's win reappears only on the leaky path, where a plain late-sensor average gets 0.009.
- F5 is replaced by the sweep below.
- F6 is a tie again (50.1% [48.5, 51.8]).

## The maths, re-derived

- **The calibration intercept cancels exactly** in the increment identity (sympy residual 0). Intercept drift and sensor bias do not cancel.
- **Route 1 is limited by assay precision, not by the size of the rise.** On the fair path, HbA1c between-run CV must be about 0.17% with six draws, or about 0.46% with draws every two days to day 28. Today's figure is 1.1%. The rise size barely changes this.
- **The time-since-onset boundary.** Even at a near-perfect 0.05% CV, Route 1 stops winning at about 34 days (L fixed at 126) to 63 days (L known). At 0.2% and 1.1% it loses at every time since onset. From 100 days on, every Route 1 variant loses. The pre-onset share (1 − T/L)² sets the hard limit, but the real crossover comes well before it.
- **Prostate.** The Cramér-Rao SD of log benign PSA is 2.05, 42.0 and 1126 at doubling times of 1.5, 4 and 10 years (confirmed independently by both agents).

## The hidden-link search (exploratory)

**1. Strict Claim A is ruled out on information grounds with today's markers.** The per-person Fisher information, with nuisance parameters profiled out, bounds any estimator that uses only post-onset data:

| Disease and markers | Best possible SD of the log target | Kreg's spread |
|---|---|---|
| Steroid hyperglycaemia, HbA1c alone | 0.50 | about 0.10 |
| Steroid hyperglycaemia, glycated albumin alone | 0.27 | about 0.10 |
| Steroid hyperglycaemia, both together | 0.24 | about 0.10 |
| AKI, creatinine + cystatin C | 2.89 (median) | 0.15 |
| Type 2 diabetes after years | Zero information | |

- In AKI the bound beats Kreg for only 5.4% of people.
- For type 2 diabetes after years, no deconvolution can help: Volterra, Abel, Tikhonov, Kalman and Prony's 1795 method all fail outside the kernel's support.
- 1,5-anhydroglucitol carries provably zero information about normal glucose.

**2. The bottleneck is person-specific calibration, not missing memory.** If a person's own HbA1c intercept and gain were known, one HbA1c value would pin the log target to an SD of 0.017. That is a concrete measurement problem: per-person calibration of the glycation assay.

**3. An optimal memory length exists.** For time since onset T and sampling window Δ, the best decay rate of a glycation marker is λ* = ln(1 + Δ/T)/Δ. At T = 1 day and Δ = 14 days, that is a half-life of about 3.6 days. A glycated protein with a 2-day half-life would reach a bound of 0.062, under Kreg's 0.10. I know of no clinical assay for one.

**4. Combine likelihoods, not point estimates.** Route errors are nearly uncorrelated with Kreg's (|r| < 0.07). A Bayesian posterior, with Kreg as the prior and the person's data as the likelihood, beats Kreg:

| Method | Steroid hyperglycaemia | Prostate | AKI |
|---|---|---|---|
| Kreg prior + own-data likelihood | 0.539 (73.3% closer [70.6, 75.8]) | 0.735 | 0.955 |
| Kelley/James-Stein shrinkage of the old PSA toward Kreg | | 0.667 (63.2% [60.2, 66.3]), against 0.814 for the old PSA alone | |
| Fused model, serial PSA + old PSA | | 0.694 (no target prior, no oracle); 0.553 with Kreg | |

The AKI posterior (0.955) sits at the van Trees ceiling. That ceiling explains why the v3 hybrid could not win: the person's own data barely update the population reference there. The v3 hybrid's variances were also overconfident (18.3% of people with |z| > 2).

**5. Two traps.**
- Any law for the disease effect relative to the target is a hidden population prior. The prostate two-source fit "won" only through the simulator's prior on the tumour-to-benign ratio, and without it the fit ties (0.950).
- For independent normal errors, share closer = (2/π)·arctan(σ_K/σ_R). I checked this by simulation (0.443 against 0.442). So the share rule adds little beyond the ratio rule.

**6. Claim A\* is fragile.** Claim A\* is own data plus priors on the nuisance gains only. In the steroid scenario it reaches 0.692, but it ties at a 5% sensor bias and when albumin turnover rises 10%. Glucocorticoids raise albumin breakdown, so that breaker is the expected biology.

## Where this leaves the central claim

- **Strict Claim A** (own post-onset data alone beat the population) is not achievable with any marker and assay in use today, in any of the three diseases. This is now an information-theoretic statement, not just a failed simulation. It becomes achievable only with per-person calibration of the memory marker, or with a short-memory glycated protein that has no clinical assay.
- **Routes 2 and 3 do beat the population reference** when their conditions hold:
  - steroid hyperglycaemia: Route 2 0.64, Route 3 0.62;
  - AKI: Route 3 0.43;
  - prostate: an observable-label cohort (0.83, narrow).
- **The reframing I would put in the paper is "Claim B".** The person's own data update the population reference, and the van Trees bound states in advance how much they can help. It holds in the exploratory runs. It is honest about the population's role and predicts its own ceiling.

## Next steps

1. Freeze and test Claim B and the shrinkage of old records (specifications P1 to P5 in ideas/IDEAS_v6.md) on new seeds.
2. Allow physionet.org and wwwn.cdc.gov (assistant.ai Settings, Capabilities) to test Route 3 and Claim B on real repeat creatinine and NHANES data.
3. Look into published work on per-person HbA1c glycation gaps ("haemoglobin glycation index"). That literature is the closest real handle on the calibration bottleneck. I have not searched it yet.

## Files

- **fix/**
  - PREREG_v6_fix.md and FREEZE_v6_fix.txt
  - THEOREMS_v6_fix.md
  - maths_v6.py and maths_v6.json
  - v6lib.py, run_v6_fix.py and analyse_v6_fix.py
  - out/
  - results_v6_fix.json
  - aborted_freeze1/ (first freeze, stopped before any scenario finished)
- **ideas/**
  - IDEAS_v6.md
  - maths_checks_v6.json
  - results_ideas_v6.json
  - scripts t01 to t12 and their outputs
