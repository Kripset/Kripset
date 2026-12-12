# Referee report on RSR v5 (prostate cancer and diabetes worked examples)

I did not build this work. I changed no existing file. My scripts and outputs are in this folder: 01_checks.py/.out (hashes, seed grid, maths, reproduction of the primary table), 02_replay.py/.out (replay of the exploratory run), 03_sens.py with 03_sens_PR.out, 03_sens_DM.out, 03_sens_BPH.out and the matching .json files (sensitivities). New simulations use seeds 996000 to 996909; the bootstrap generator is 996999. Every number below was printed by my scripts or is in the author's files.

## 1. Freeze integrity: passes

- All eight SHA-256 hashes in FREEZE_v5.txt match the current files, including ../rsr_v3/analyse_v3.py (01_checks.out).
- The seeds stored in out/*.json are exactly the declared grid 750000 + 1000·index + rep (750000 to 758009). None collide with the v3 (730000 range), v4 (740000 range) or analysis seeds (739999, 749999, 799999).
- The seed shift worked. The exploration was run from notebook cell 234 of /home/assistant/results/notebook.ipynb with N = 150, NREF = 600, replicate 0, and `numpy.random.default_rng` patched to add 9,000,000. run_v5.py calls `np.random.default_rng(seed)` once per replicate and draws everything from that generator; the pool workers draw nothing. I replayed that call: with the shift, DM_steroid, DM_t2d and DM_steroid_cv1 reproduce explore_v5.json exactly; without the shift they do not (02_replay.out). The exploration range 9,750,000 to 9,758,009 cannot collide with anything.
- File times are consistent with the declared order: run_v5.py (15:04) predates explore_v5.json (15:05), which predates the freeze (15:06:20) and the first output (15:09).
- As in v4, the stored "seed" field is the nominal, unshifted value. That is a label, not a breach.

## 2. Maths

**Prostate Jacobian.** I confirm the claims as stated. At B0 = 1, C = 1.5, doubling 4 years, b = 0.017, seven annual values, on the log scale with log parameters, the Jacobian has rank 4 and condition number 4444; with k = b = 0.1 the singular values are 7.06, 1.03, 0, 0, so rank 2. The condition number depends on the parametrisation (4469 on the raw scale, 3291 with b = 0), so it is a loose summary.

The more useful number is the Cramér-Rao bound. At PSA CV 0.08 the asymptotic SD of log B0 is 42.0 at doubling 4 years, 2.05 at 1.5 years and 1126 at 10 years. In plain terms, seven annual PSA values carry essentially no information about B0 at a typical tumour. Theorem A's local identification is true but empty at realistic noise. Route 1's estimates are set by the bounds and starting values, not by the data. I would report this bound instead of, or beside, the condition number.

**HbA1c pre-onset share.** The share (1 − T/L)² is 1.0, 0.58, 0.274, 0 and 0 at T = 0, 30, 60, 126 and 200 days (L = 126). In the type 2 scenario onset is at least 1095 days before diagnosis and L is clipped at 200 days, so the share is exactly zero for every simulated person. With the true onset, the estimator's B column is identically zero and x0 is not identified at all; with the assumed 30-day onset the estimator is misspecified and returns roughly the recent glucose level.

**Is F5 a test?** No. F5 cannot hold by construction: the HbA1c pool contains no pre-onset glucose for anyone, so no HbA1c-based estimator can beat Kreg except through priors. F5 is a code consistency check that the simulator and estimator agree with the theorem. It is not evidence that the theorem predicts real failures. It should be labelled as a sanity check and removed from the confirmatory family (keeping it there only adds a p = 1 to the Holm family, which is harmless but misleading in a list of "predictions confirmed").

## 3. Code

1. **v5lib.py line 59, HbA1c calibration (material).** H = g·x·L/2 with no intercept gives a slope of 1.040 %HbA1c per mmol/L and 5.51% at 5.3 mmol/L. The ADAG relation (HbA1c = (eAG mg/dL + 46.7)/28.7) has slope 0.627 and intercept 1.627, giving 4.95% at 5.3 and 6.96% at 8.5 mmol/L, where the model gives 8.84%. The model therefore inflates the HbA1c response to glucose by about 1.66-fold relative to the noise. When I add an ADAG-like intercept and slope (H → 1.627 + 0.603·H, everything else unchanged), Route 1 in the steroid scenario falls to a tie with Kreg: 0.067 against 0.068, 48.5% closer [47.0, 50.1], p 0.35, failure rate 6.8% (03_sens_DM.out, D3). F4 does not survive a standard calibration.
2. **run_v5.py lines 91 to 94 and 113, steroid sensor start (material).** The glucose sensor trace starts at the steroid start (day −1), and at that instant the path equals x0. A single sensor reading at steroid start estimates x0 with median error 0.020, 80.7% closer than Kreg, against 0.044 for Route 1 (03_sens_DM.out, D0, CGM_AT_ONSET). If the sensor is on before glucose rises, the target is observed directly and the HbA1c increment method is not needed. Either start the trace after the rise, or report this direct reading as a competitor.
3. **Assay CV.** The 0.5% CV is a within-run figure (Jaisson 2018). The HbA1c draws are on different days, so between-run imprecision is the relevant quantity, and it is normally larger than within-run. The author's own 1% breaker already shows Route 1 losing (0.082 against 0.068). I did not look up a between-run figure.
4. **run_v5.py lines 37 to 39, the BPH breaker does not do what PREREG says.** With b at its mean, log B = bt + 0.01t² makes benign PSA 1.294 times higher at t = −6 than now; the growth rate is −0.103 per year at t = −6 and the minimum is at t = −0.85. That is a falling-then-flat benign gland, not accelerating growth, and it makes Route 1 look better (0.542 against 0.600 in the author's run). I ran a convex rising version (log B = bt + 0.005(t² + 12t), benign 0.754 of B0 at t = −6) on the same seeds: Route 1 0.575 against 0.518 under the author's breaker, both far worse than Kreg 0.304 (03_sens_BPH.out, 4 replicates). F1 is unaffected. Also, line 43 computes the old PSA without the BPH term, so Route 3 is spared the breaker.
5. **v5lib.py line 47, Route 1 bounds.** The lower bound on k is 0.069 per year, exactly ln 2/10, the simulator's slowest tumour. The upper bound 0.7 exceeds the fastest simulated rate (0.46). b is bounded to [−0.03, 0.08] around a simulated N(0.017, 0.015). These bounds carry population knowledge and favour Route 1. Given the Cramér-Rao bound above, they are what produces the estimate. Because Route 1 still loses, F1's failure is conservative. In the slow-tumour breaker the bound excludes the true k for doubling times above 10 years, so that breaker mixes slowness with misspecification.
6. **run_v5.py lines 46 to 48 and 99 to 101, Route 2 trains on the target (material for the interpretation of F2).** The prostate cohort regression is fitted with the true benign PSA of men with cancer as the label. That quantity is the counterfactual the paper is trying to recover; no real cohort records it. Training and test cohorts also come from the same simulator. F2 is therefore an oracle result: it shows what a perfectly labelled, perfectly matched cohort could do, not that Route 2 is available for prostate cancer. The diabetes cohort label (pre-onset glucose) is obtainable in principle from long cohorts, but the same-distribution caveat applies.
7. **Route 3 inputs.** Prostate (line 55) projects the old PSA with the simulator's own mean drift, 0.017; error comes from person drift (SD 0.015 over 10 to 15 years), noise and tumour contamination. Diabetes (lines 95 to 97) draws the old value from the path with 6% within-person noise and nothing else. Against Kreg's population spread of 0.10, Route 3's win in the steroid scenario is set by the ratio of two assumed numbers.
8. **Comparators.** Kreg for prostate is the correctly specified model (log B0 = log volume + log density), so it is a fair, strong comparator; its error is set entirely by the assumed density spread 0.45. Diabetes Kreg includes sex, which has no simulated effect; harmless.
9. **Fallback.** Failures are replaced by the value at diagnosis, which is far worse than any route, so the fallback penalises Route 1 (2.8% in DM_steroid, 13.7% in DM_t2d). This is conservative. Rates are reported.
10. **Statistics.** The bootstrap intervals for the share resample people pooled across replicates and ignore clustering by replicate, as v4's review noted. They are too narrow.
11. Minor: run_v5.py line 41 (`Yold = Yn  # placeholder`) is dead code. The type 2 back-fill (line 113, flat from −30 days to 0, x0 before) is a misspecified prior, but no specification can rescue F5.

## 4. Results

I reproduced the primary table exactly from out/*.json with the author's bootstrap seed: F1 0.600 vs 0.290; F2 0.177 vs 0.290, p_holm 0.0059; F3 0.260 vs 0.290, p_holm 0.0195, 52.6% [51.1, 54.2]; F4 0.047 vs 0.068, p_holm 0.0059, 59.1% [57.5, 60.6]; F5 0.534 vs 0.066; F6 0.062 vs 0.066, p_holm 0.0557, 50.2% [48.7, 51.8].

**F3 is fragile.** Route 3 beat Kreg in 9 of 10 frozen replicates, but:

| Prostate variant (10 replicates, seeds 9961xx) | Kreg | Route 3 | Share closer [95% CI] | Replicates won |
|---|---|---|---|---|
| Baseline, new seeds | 0.283 | 0.266 | 51.1% [49.6, 52.7] | 8/10 |
| Benign PSA density spread 0.30 | 0.196 | 0.263 | 41.1% [39.6, 42.6] | 0/10 |
| Person drift SD 0.025 | 0.299 | 0.325 | 46.0% [44.5, 47.5] | 1/10 |

On fresh seeds with the frozen parameters, F3's share interval includes 50%, so it would fail the pre-registered "holds" rule. A narrower density spread or more variable drift reverses it. Route 2 (oracle) won in every variant (0.177, 0.152, 0.174).

**Diabetes sensitivities** (10 replicates each):

| Variant | Kreg | Route 1 | Route 1 share [CI] | Route 2 | Route 3 | Sensor at steroid start |
|---|---|---|---|---|---|---|
| Steroid baseline, new seeds | 0.068 | 0.044 | 59.0% [57.5, 60.5] | 0.051 | 0.041 | 0.020 |
| Steroid, glucose spread 0.07 | 0.048 | 0.045 | 50.9% [49.3, 52.4] | 0.040 | 0.040 | 0.021 |
| Steroid, rise 1.3-fold | 0.068 | 0.042 (fail 10.2%) | 61.5% [60.0, 63.0] | 0.052 | 0.041 | 0.021 |
| Steroid, ADAG calibration | 0.068 | 0.067 (fail 6.8%) | 48.5% [47.0, 50.1] | 0.053 | 0.040 | 0.021 |
| Type 2, glucose spread 0.07 | 0.048 | 0.534 | 0.5% | 0.042 | 0.060, 41.5% [39.9, 42.9] | n/a |

F4 replicates on fresh seeds and survives a smaller steroid rise (with a tripled failure rate), but becomes a tie with a narrower population spread and with a standard HbA1c calibration. Even where F4 holds, Route 1 is beaten by Route 3 and Route 2 in the steroid scenario and by a single sensor reading. F6 turns from a near tie into a clear loss when the population spread is 0.07.

## 5. The summary sentence

"Across three disease classes (acute kidney injury, diabetes, prostate cancer) the routes win where Theorems M*/A predict and fail where they predict: Route 3 wins when the record predates onset, Route 2 wins with a matched cohort, Route 1 wins only with a long memory relative to time since onset and a precise assay (HbA1c in steroid-induced hyperglycaemia, carbamylated haemoglobin in AKI) and fails for long-standing type 2 diabetes and for prostate cancer."

Supported:
- Route 1 fails for prostate cancer. This is robust (F1 0.600 vs 0.290; fails under both BPH shapes; the Cramér-Rao SD of log B0 is 42). But it is a conditioning result, not something Theorem A predicts; Theorem A predicts identification.
- Route 1 fails for long-standing type 2 diabetes. True, but by construction (zero pre-onset share for every person). Present it as a consistency check.

Soften:
- "Route 1 wins ... HbA1c in steroid-induced hyperglycaemia": it beats Kreg under the frozen assumptions (0.047 vs 0.068), but not under an ADAG-like calibration or a 0.07 population spread, it never beats Routes 2 or 3 in that scenario, and a sensor reading at steroid start does better. Say "can beat a population reference in simulation, under a proportional HbA1c calibration and within-run assay precision".
- "carbamylated haemoglobin in AKI": v4's D1 holds only at 0.5% CV, and THEOREMS_v5.md itself says current carbamylated haemoglobin assays do not meet 0.5%. Say "would win if a 0.5% assay existed". The AKI result also comes from a different simulator and round.
- "Route 3 wins when the record predates onset": true in the steroid scenario, where it follows from the assumed 6% within-person CV against a 10% population spread. In prostate cancer the simulated record never predates the tumour term, and the win is fragile (51.1% [49.6, 52.7] on new seeds; reversed at density spread 0.30). For type 2 diabetes it fails (F6). Say "Route 3 beats the population reference when the record predates onset and within-person variation is smaller than between-person variation; for prostate cancer it is a tie".
- "Route 2 wins with a matched cohort": for prostate cancer the cohort is labelled with the unobservable counterfactual and drawn from the same simulator. Say "with a cohort labelled with the target and drawn from the same population; no such cohort exists for benign PSA in men with cancer".

Drop:
- "Across three disease classes ... win where the theorems predict and fail where they predict" as a claim of confirmed prediction. Two of the six primary outcomes (F5, and F1's direction) were fixed by construction or by prior conditioning analysis, the predictions were not blind (PREREG says so), F3 does not replicate on fresh seeds, and F4 depends on the calibration. The AKI arm is from earlier rounds with different simulators and is not part of this pre-registered family.

## Items worth recording

- The exploration for v5 lives in notebook cell 234 of /home/assistant/results/notebook.ipynb (N 150, NREF 600, replicate 0, seed shift +9,000,000).
- Reviewer seeds used: 996000 to 996909 and 996999.
