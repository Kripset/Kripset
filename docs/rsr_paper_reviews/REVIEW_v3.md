# Referee report on RSR v3 (acute routes and the dual-marker design)

Independent review, 5 December 2026. I did not build this work. I changed no file outside this folder; the frozen hashes still verify (`01_freeze_seeds.out`).

Every number below was printed by one of my scripts in this folder or is copied from the author's files, which I name. My scripts use seeds 990000 and above, outside every range the author used.

| Script | What it checks | Output |
|---|---|---|
| `01_freeze_seeds.py` | hashes, seeds, file times | `01_freeze_seeds.out` |
| `02_maths.py`, `02b_nullspace.py` | R1-D algebra from the ODE, exact null spaces, my own Cramér–Rao code | `02_maths.out`, `02b_nullspace.out` |
| `03_code_checks.py` | units, integrator against the analytic solution, noise-free fits | `03_code_checks.out` |
| `04_reproduce_hybrid.py` | bit-for-bit reproduction of S0 replicates 0 to 2, signed errors, hybrid variance | `04_reproduce_hybrid.out` |
| `05_reanalyse.py` | primary table recomputed, Holm, robustness | `05_reanalyse.out` |
| `06_sensitivity.py`, `06b_calib016.py` | Route 2 and Route 3 under other assumptions; population spread | `06_sensitivity.out`, `06b_calib016.out` |
| `07_misc.py` | schedule-F claim, secondary numbers, Pottel arithmetic | `07_misc.out` |

---

## 1. Freeze integrity: passes

- All seven hashes in FREEZE_v3.txt match the files.
- File times are consistent with freezing before the run. PREREG_v3.md was last written at 11:03:20 and the freeze stamp is 11:03:27Z. S0 finished at 11:08:44, which is 317 s after the freeze, matching the 317 s in run_v3.log.
- Every output file holds exactly the seeds that run_v3.py implies: 730000 + 1000·index + replicate, so 730000 to 738005 (58 seeds).
- The smoke seeds 739001 to 739004 would need a tenth scenario (index 9). There are nine (indices 0 to 8), so there is no collision. The pipeline smoke run used base 900000 (seeds 900000, 901000, 907000), also with no collision. The bootstrap seed 739999 is not a benchmark seed.
- In the notebook, no cell before the freeze calls `one_rep` or `run_v3` with the default base. The only pre-freeze call sets RSR_V3_SEED_BASE=900000 and prints only a NaN check.

**Caveat.** I can only see what the notebook and log recorded. The predictions were also informed by the earlier exploratory acute review (seeds 720xxx), which had already shown that kinetic recovery fails and that a prior helps. That is legitimate, but it means the predictions were not made blind.

## 2. Maths: correct, with one omission in REPORT.md

- **ODE.** Solving dC/dt = (G − K1·C)/V from scratch with sympy, starting from the steady state G/K0, gives r = (1 − 1/ρ)e^{−kτ} and C0 = a/ρ exactly.
- **Determinant.** It equals the stated (k_c − k_y)(ρ − 1)e^{−(k_c+k_y)τ}/ρ³.
- **Closed form.** Over 1000 random parameter sets it round-trips with a maximum relative error of 6.7e−13.
- **Unknown non-renal clearance N.** I worked from the primitive physiology, with unknowns ρ, τ, GFR1, N, V_c, V_y and observables r_c, r_y, k_c, k_y, and computed exact null spaces.
  - With N = 0, ρ is identified. The only null direction is a scale on GFR1, V_c and V_y.
  - With N unknown, ρ is not identified: there are two null directions, both with a ρ component.
  - With V_c/V_y known and the secretion fraction known, ρ is identified again: the null direction has a ρ component of 1.8e−40.
  - With V_c/V_y known but the secretion fraction unknown, ρ is not identified.

  THEOREMS.md states this correctly, saying both quantities must be known. **REPORT.md says identification "returns only if the ratio of the two distribution volumes is supplied". That drops the secretion-fraction condition and should be corrected.**
- **Cramér–Rao.** My code uses analytic derivatives in natural parameters; the author's used finite differences in log parameters. I reproduced all 27 cells of schedules F, A and C. The largest relative difference was 3.4e−8 (F), 1.1e−5 (A) and 1.6e−6 (C). Schedule F has the lowest bound in all 9 cells. Across every schedule and cell, exactly one bound is below 0.1475: F with f = 0.1 and τ = 4 h (0.127).

## 3. Code correctness: no errors that change a conclusion; several design points matter

- **Units are correct.** mg/min divided by mL/min gives mg/mL, and ×100 gives mg/dL; my recomputation differs by 0.0. ML_MIN_TO_L_H = 0.06 is right.
- **Integrator.** With no event, the values stay exactly at the steady state, so steady state before onset holds. The exponential update is exact. There are two small timing offsets:
  - v3lib.py line 52 uses `t > 0`, so the first step still uses GFR0 and onset actually happens at t = 0.05 h.
  - Line 61 records each draw at the nearest grid point.

  Against the continuous-time solution, the maximum error is 0.52% for creatinine and 1.05% for cystatin C. Allowing for both offsets, the maximum error is 9e−14. The only visible effect: "onset exact" is really 0.05 h early. That explains the noise-free single-fit error (median 0.0044, maximum 0.014). It is negligible for conclusions, but the word "exact" should be qualified or the line fixed in the next version.
- **dual_fit.** The parametrisation is right: a_c/ρ = C_c0 holds symbolically. On the frozen code, noise-free fits on schedule F with mixed f recovered C0 with a median error of 2.4e−14 (maximum 5.5e−9, 60 people). The fitted τ was 0.05 h short, which is the integrator offset. The author's noise-free check (notebook cell 199) was run on a pre-recalibration version of v3lib, but it still holds on the frozen file.
- **single_fit_known_onset** is correct apart from the offset above.
- **Route 2.** I found no leakage of test truth: the cohort, the reference group and the test people are independent draws. But two design facts matter (see section 5):
  - run_v3.py line 188 simulates the cohort under the same breaker as the test people.
  - The cohort's f and τ distributions are identical to the test distribution.
- **Route 3** (run_v3.py lines 196 to 199 and 212):
  - **The estimator is the raw old value. No law is applied.** So "old record plus laws" is not what C4 tests. C4 tests "one old value".
  - The two drift terms nearly cancel, because GFR was higher and generation was higher earlier. The signed log error has mean 0.008 and SD 0.065.
- **Undeclared detail.** v3lib.py line 20 floors GFR0 at 45 mL/min, which PREREG section 3 does not mention. It is minor.
- **B1 side effect.** Under B1, baseline cystatin C is 0.81 times P["Cy0"], so B1 also lowers healthy cystatin C. This is minor because cystatin C is not the target.
- **Why HYB_DUAL+Kreg lost.** In S0 replicates 0 to 2, which I reproduced bit-for-bit:
  - The Jacobian SD is badly miscalibrated. 20.5% of people have |z| > 2 (nominal 4.6%). The median |z| is 0.34.
  - The 16.5% of people whose reported SD is below Kreg's carry most of the damage. Their median |log error| is 0.318, against Kreg's 0.105 in the same people, and 62% of them have |z| > 2. The fit is confident exactly when it is wrong.
  - R1_DUAL is also biased upward: median signed log error +0.21, +0.15 and +0.10 for f = 0.5, 0.33 and 0.1. That is because it places onset too late (median τ̂ − τ of −3.8, −2.2 and −0.9 h).
  - Inflating the DUAL variance 64-fold only brings the hybrid to Kreg's level (0.1034 against 0.1043). This is exploratory, not pre-registered.
  - HYB_OLD+DUAL (0.050) is worse than the old value alone (0.045).
- **K1 and Kreg fairness.** Kreg's residual log-SD is 0.1474. A flexible population predictor that uses the simulator's own functional forms reaches 0.1450. So Kreg is close to the best population reference this simulator allows, not a weak one. Because the simulator gives weight a direct √W effect on generation, and Kreg includes log W, Kreg is probably stronger here than a real covariate model would be. That makes Kreg a conservative comparator. I did not check the variance explained (62%) against real data.

## 4. Results: confirmed

I recomputed the primary table from out/*.json, and every field matches results_v3.json. An independent Holm implementation agrees.

| Claim | Method | Kreg | Ratio | Holm p | Share closer [95% CI] | Holds |
|---|---|---|---|---|---|---|
| C1 | 0.690 | 0.101 | 6.68 | 1.00 | 13% [12, 14] | No |
| C2 | 0.101 | 0.101 | 1.01 | 1.00 | 48% [44, 52] | No |
| C3 | 0.090 | 0.101 | 0.89 | 0.0049 | 57% [56, 59] | Yes |
| C4 | 0.045 | 0.101 | 0.43 | 0.0049 | 73% [72, 74] | Yes |
| C5 | 0.116 | 0.101 | 1.14 | 1.00 | 47% [46, 49] | No |

Notes on the analysis:
- **Wilcoxon on 10 replicate medians.** The smallest p it can give is 0.00098. C3 and C4 both reach it, so all 10 replicates favour the method. These p-values measure Monte Carlo stability across seeds of one simulator. They are not evidence about patients, and should be described that way.
- **Bootstrap pooling.** Pooling people across replicates is harmless here. A cluster bootstrap over replicates gives C3 [55.6, 58.7]% and C4 [71.8, 74.2]%.
- **Error metric.** The win condition in THEOREMS is stated in squared log error, while the test uses median relative error. The conclusions do not change: mean relative error ratios are 0.885 (C3) and 0.441 (C4), and in the reproduced replicates the RMS log error is 0.134 (R2), 0.066 (R3) and 0.150 (Kreg).
- **C3 varies by replicate.** Per-replicate ratios run from 0.80 to 0.96, and up to 1.037 in S2.
- **C2's subgroup cannot be found in practice.** It is defined by the true onset, which no clinician knows.
- **Two predictions failed, and REPORT.md does not say so.**
  - PREREG said C2 would most likely hold for f = 0.1. Descriptively it did not: ratio 1.08, share 52% [45, 59].
  - PREREG said B1 and B2 would be the most damaging breakers. R1_DUAL's median error was 0.762 under B1 and 0.657 under B2, against 0.690 in S0. B3 (0.346) and B4 (0.414) "improved" it, because they shrink the rise at admission. The breakers say little about R1_DUAL, which already fails without them.

## 5. Circularity and realism

**(a) Route 3.** The win comes from assumptions: an unbiased old value with within-person CV 4.4% plus assay noise, and a drift SD of 1 mL/min per year. I degraded one term at a time; the ratio is the median error against Kreg, in 20 replicates with my seeds.

| Old-value assumption | Ratio to Kreg |
|---|---|
| Baseline (frozen assumptions) | 0.437 |
| Within-person CV 0.07 | 0.593 |
| Drift SD 3 mL/min per year | 0.71 |
| Era or assay offset, SD 0.05 | 0.563 |
| 20% of old values drawn during an illness | 0.53 |
| All four together | 1.029 |

My degraded values are my own choices, not sourced. The fair summary: the win survives any one of these degradations but not all of them together. The breakers B1 to B5 cannot affect Route 3, because the old value is generated independently of the event. So "held under every breaker" (REPORT.md) is true but carries no information.

**(b) Route 2.** The 11% gain depends on the cohort matching the test case mix.

| Cohort or test change | Ratio to Kreg |
|---|---|
| Baseline in my seeds | 0.918 |
| Cohort has only milder falls (f 0.5 or 0.33) | 0.988 |
| Cohort onsets up to 72 h | 0.941 |
| Cohort aged 50 to 80 | 0.966 |
| Test patients have cystatin C generation +30%, cohort does not | 0.963 |
| Test patients have creatinine generation −30%, cohort does not | 1.118, so Route 2 loses |

- In B1 to B5 the cohort is built under the same breaker (run_v3.py line 188). "Held under all breakers" is therefore true by construction.
- Without admission cystatin C, which is rarely measured, the S0 ratio is 0.949 and the share closer is 55%. Per-replicate ratios reach 1.034.
- Cohort size barely matters: 300 people gave 0.900.

**(c) Calibration.** From the Pottel intervals quoted in rsr_acute/REVIEW.md, I get log-SDs of 0.156 (men) and 0.169 (women). The simulator gives 0.176 and 0.181, with the women's median at 0.658 against 0.70. The comment at v3lib.py line 23 and THEOREMS.md ("calibrated to Pottel 2008") overstate the match.

I re-tuned the simulator to within-sex log-SDs of 0.159 and 0.165. Kreg's median error then fell to 0.084, the Route 2 ratio became 0.92 and the Route 3 ratio 0.494. With 0.153 and 0.160, the ratios were 0.932 and 0.524. So the wider spread inflates both margins a little but does not create them.

**Direction of the bias.** The simulator has no pre-existing CKD, and every test person was healthy before the event. In real AKI patients, Kreg (trained on healthy people) would be biased, while an old value or an AKI cohort would capture CKD. That would favour Routes 2 and 3 more, not less. This is my opinion; I did not test it.

## 6. The proposed sentence, part by part

1. **"Routes 2 and 3 beat the population reference in the acute case."** Supported in simulation only.
   - Add: in a simulated step fall in kidney function, against a covariate regression (Kreg), with median error 0.090 for Route 2 and 0.045 for Route 3 against 0.101.
   - Route 2's margin is small and needs a cohort matched in case mix, plus admission cystatin C.
   - Route 3 here is one old value with no law, under optimistic within-person and drift assumptions.
2. **"Route 1 (Claim A) does not."** Supported. C1: 0.690 against 0.101. C2 is a tie. Even with onset known exactly, creatinine alone fails overall (0.346, 25% closer than Kreg).
3. **"A new second-marker measurement identifies onset in theory."** The algebra is correct, under five conditions. Unknown non-renal clearance breaks it unless both the volume ratio and the secretion fraction are known.
   - Drop "new" unless a literature check supports it. I did not check novelty.
4. **"Carries too little information in practice because the fast marker's memory decays within hours."** Partly supported; change it.
   - "In practice" should be "in this simulation".
   - "Within hours" holds for moderate falls but not severe ones. Typical post-onset half-lives of cystatin C are 3.6 h (f = 0.5), 5.5 h (f = 0.33) and 18 h (f = 0.1).
   - The fast marker is not the only limit. With onset known exactly, the bound still exceeds Kreg's 0.147 for every f once τ ≥ 12 h (0.377, 0.303 and 0.252). Creatinine's own transient also forgets C0.
   - The estimator is biased on top of this.

   A defensible wording: "identifies onset in theory, but in simulation carries too little information except with a severe fall seen within about 4 h, because both markers' transients have largely decayed by the time most patients present."

**Also soften in REPORT.md:**
- "One result accounts for every outcome so far". A matched cohort does not carry the person's pre-event state through a memory; it carries a population conditional mean.
- "Creatinine forgets in about a day, cystatin C in hours".
- The secretion-fraction omission noted in section 2.
