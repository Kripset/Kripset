# RSR v6 fix: pre-registration (freeze 2)

I wrote this before running any benchmark seed under freeze 2. Code hashes are in FREEZE_v6_fix.txt.

## Deviation from freeze 1, declared now

**What happened.**
- Freeze 1 (2026-12-05T15:53:59Z) used a primary steroid path in which insulin removed a share m ~ U(0.3, 0.7) of a proportional excess.
- The benchmark run under freeze 1 was started and then stopped when the coordinator reported a further leak. No scenario had finished: out/ was empty and the log was empty, so I saw no benchmark output.
- The freeze-1 files are kept in aborted_freeze1/.

**The leak.** The post-onset glucose paths were tied to x0:
- the v5 steroid path returns to exactly x0;
- the v5 type 2 path decays to 1.15·x0;
- the freeze-1 path settled at x0(1 + (1 − m)(R − 1));
- every rise was proportional to x0.

So a late sensor average, plain or calibrated, carries x0. The coordinator's exploratory check found a plain day 12 to 14 average with ratio 0.273 and 84.9% closer than Kreg.

**Freeze 2 changes.**
- **Steroid (primary).** The excess is additive and independent of x0: E ~ LN(log 2.65, 0.3) mmol/L, rising with time constant 0.5 days. Insulin from day 2 to 4 (time constant 3 days) drives glucose toward x_tr = 6.5·exp(N(0, 0.12)) mmol/L, drawn independently of x0 (assumption).
- **Type 2.** Additive excess E_d ~ LN(log 3.2, 0.3) reached over 3 to 8 years. After diagnosis, treatment drives glucose toward x_tr = 7.5·exp(N(0, 0.12)), independent of x0.
- **Boundary sweep.** The primary sweep (DM_T, indices 5 to 16) uses the same additive and independent design. The return-to-x0 sweep is kept as DM_TX (indices 17 to 28), explicitly labelled leaky, as the only design in which Route 1 can win at small T with CV ≥ 0.2%.
- **Leak detectors in every diabetes scenario:**
  - SENSOR_LATE_AVG: the plain sensor average over days 12 to 14.
  - SENSOR_LATE_CAL: log x0 regressed on log late average in the same training cohort as Route 2. This catches multiplicative ties.
  - Both replace freeze 1's SENSOR_END.
- **Maths, theorem note and predictions** were recomputed for the new paths. The exploration was rerun on shifted seeds (explore/, explore_run_freeze2.log, results_v6_fix_explore.json).
- **Unchanged:** prostate code, seeds, the win rule, the statistics and the primary claims.

**Seeds.**
- Benchmark: 760000 + 1000·(scenario index) + replicate. The index is the order of SCEN in run_v6_fix.py: 0 PR_main, 1 PR_bph, 2 DM_steroid, 3 DM_steroid_v5path, 4 DM_t2d, 5 to 16 DM_T{0.5, 7, 14, 30, 45, 60, 80, 100, 126, 160, 200, 252}, 17 to 28 DM_TX{same grid}.
- Bootstrap: 769999.
- Exploration: the same code with seeds +9,000,000, N 150, NREF 600 and at most 2 replicates. Labelled exploration, not evidence.
- Maths: seeds 9,769,001 to 9,769,008. These overlap DM_T30's exploration seeds; both are non-benchmark.

**Sizes.**
- 400 people per replicate.
- Reference and training cohorts of 2000.
- 20 replicates for PR_main and DM_steroid; 10 for all other scenarios.

## What I fixed (REVIEW_v5.md items 1 to 8, plus the coordinator's leak)

1. **Steroid sensor leak.**
   - Route 1's sensor starts at admission, day 0, which is 24 hours after the steroid start, when about 86% of the rise has happened. Justification: a sensor is fitted once hyperglycaemia is recognised.
   - The estimator back-fills a flat path to the known steroid start.
   - A 6-hour variant (sensor from onset + 0.25 days) is secondary.
   - Pre-rise readings are competitors, not part of Route 1:
     - SENSOR_PRE_RISE: one reading at steroid start, 3%, as in v5.
     - SENSOR_PRE_RISE_24H: 24 h mean, optimistic because the model has no diurnal variation.
     - SINGLE_GLUCOSE_PRE: one glucose with CV 15% (assumption).
   - Post-onset paths are no longer tied to x0 (see the deviation above). The v5 path is kept as DM_steroid_v5path, with bridge arms and leak detectors.
2. **HbA1c calibration.**
   - Affine: HbA1c = α + β·W, with α = 1.627 + N(0, 0.25) and β = 0.627·exp(N(0, 0.06)). The variation is an assumption.
   - Theorem M* is re-derived in THEOREMS_v6_fix.md: the intercept cancels in increments; a drifting intercept does not; a sensor bias passes through in full.
3. **Assay precision.**
   - Primary between-run (intermediate precision) CV 1.1%: Jaisson 2018, Cobas c513, CLSI EP05-A3 over 21 days, read in full. Between-day components were 0.6 to 0.8%.
   - Supporting figures: Urrechaga 2017, 0.93% (abstract only, not read in full); Weykamp 2011, 0.7% (abstract only, not read in full).
   - Scan: 0.2, 0.5, 0.8, 1.1, 1.5 and 2.0%; 0.05% in the fair sweep only.
4. **Clustered statistics.**
   - The win rule uses the replicate-clustered bootstrap lower bound (4000 resamples of whole replicates).
   - Also reported: the v3 pooled bootstrap, and the one-way random-effects (mixed) model interval, which equals the t interval on replicate shares for equal cluster sizes.
5. **BPH breaker.**
   - Benign growth rate b + 0.01·(t − ts)₊ in half of men, with ts ~ U(−10, −4): convex, rising, accelerating.
   - The same law generates the old screening PSA.
   - Applied to all prostate cohorts in PR_bph.
6. **Prostate Route 2 with observable labels.**
   - R2_OBS_OLD: label = the screening PSA from 10 to 15 years earlier, projected at 1.7% per year, in 2000 men with cancer.
   - R2_OBS_FREE: label = a repeat PSA in 2000 men later found free of cancer.
   - R2_ORACLE (v5's label, the true benign PSA) is descriptive only.
7. **F5 replaced by the boundary sweeps.**
   - T from 0.5 to 252 days, with onset known.
   - DM_T (fair): Route 1 at CV 0.05, 0.2 and 1.1%, plus L known at 0.05%.
   - DM_TX (leaky): Route 1 at CV 0.2, 0.5 and 1.1%, plus L known at 0.2%.
   - Empirical T* is the T where the share closer than Kreg falls below 0.5 (linear interpolation). It is compared with the bound and with (1 − T/L)².
8. **F3 re-tested** on fresh seeds with the clustered rule.

Unchanged from v5:
- Route 1 prostate bounds, which favour Route 1.
- Route 3 inputs.
- Kreg definitions.
- The fallback of failed fits to the value at diagnosis, with failure rates reported.
- Descriptively, I also report Route 1 with failures replaced by Kreg.

## Primary claims (Holm over six; comparator Kreg)

| Claim | Scenario | Route | Prediction |
|---|---|---|---|
| H1 | PR_main | R1_DECOMP | Fails (ratio above 2) |
| H2 | PR_main | R2_OBS_OLD | Fails the rule: near tie |
| H3 | PR_main | R3_OLD (F3 re-test) | Fails the rule: tie |
| H4 | DM_steroid | R1_HBA1C (affine, CV 1.1%, sensor from admission) | Fails clearly (ratio above 2, share below 25%; the bound gives 13.7%) |
| H5 | DM_steroid | R2_COH | Holds |
| H6 | DM_steroid | R3_OLD | Holds |

## Secondary predictions (descriptive)

**DM_steroid**
- Route 1 with six draws does not beat Kreg at any CV from 0.2% to 2.0% (bound CV* 0.17%, L known). At 0.2% it is near a tie.
- R1_S15B_CV0.2 beats Kreg on median error.
- The 6-hour sensor start changes Route 1 by less than 10% relative.
- A sensor bias of 5% worsens Route 1 at 0.2%.
- SENSOR_PRE_RISE beats Route 1.
- SENSOR_LATE_CAL ties Kreg (no remaining leak), and SENSOR_LATE_AVG loses badly.

**DM_steroid_v5path**
- The late sensor arms beat Kreg and Route 1 by a wide margin (the leak).
- R1_V5COND reproduces v5's F4 (about 0.047).
- Affine at 0.5% is near a tie, and at 1.1% Route 1 loses.

**DM_t2d**
- Route 1 fails.
- R2_COH ties Kreg (the additive excess removes most of the information in the admission values).
- R3_OLD ties or wins narrowly.
- SENSOR_LATE_CAL ties Kreg.

**PR_bph**
- Route 1 fails.
- R3_OLD does not lose to Kreg.
- R2_OBS_OLD has a median below Kreg's.

**PR_main**
- R2_OBS_FREE fails badly (ratio above 3).
- R2_ORACLE has a median below Kreg's.

**DM_T (fair sweep)**
- At CV 0.05%, the share is above 0.5 at small T.
- With L fixed at 126, T* falls between 10 and 60 days.
- With L known, T* falls between 45 and 100 days (bound: 88.8).
- At 0.2% and 1.1%, the share is below 0.5 at every T.
- Route 1 with L fixed at 126 fails for everyone at T ≥ 126.

**DM_TX (leaky sweep)**
- At 0.2%, T* is between 30 and 60 days (bound: 56.7).
- At 0.5%, T* is at most 36 days.
- At 1.1%, the share is below 0.5 at every T.
- The late sensor arms are above 90% at every T.

These predictions are informed by the maths and by the shifted-seed exploration. They are not blind.

## Limits declared now

- No real data. physionet.org and wwwn.cdc.gov are refused by the proxy, and I did not try any other route.
- Assumptions:
  - the intercept SD and gain variation;
  - the excess and treated-level distributions;
  - the 5% sensor bias;
  - the 15% single-glucose CV;
  - the BPH acceleration;
  - every v5 assumption that is kept.
- The sensor noise is independent at 3% with no diurnal or correlated error.
- The Cramér-Rao bound treats the post-onset path as known. It is optimistic.
