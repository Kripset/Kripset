# Referee review of RSR v4 (Theorem M*, CarbHb Route 1)

Reviewer scripts and outputs are in this folder: 01_hashes_now.txt, 02_seeds.py/.out, 03_maths.py/.out, 03b_maths_fix.py/.out, 04_code.py/.out/.json, 05_sens.py/.out/.json, 06_kregu.py/.out. I changed no existing file. New simulations use seeds 995000 and up. Every number below was printed by my scripts or is in the author's files.

## 1. Freeze integrity

- All nine sha256 hashes in FREEZE_v4.txt match the files as they are now (01_hashes_now.txt).
- File times are in the right order. Every frozen file was last written before FREEZE_v4.txt (12:00:18). Every benchmark output in out/ was written after it (12:02 to 12:12). REPORT_v4.md (12:13) is not frozen, which is fine for a report.
- The smoke test's seed shift worked. one_rep calls `np.random.default_rng(seed)` once, and every later draw (V.people, urea_paths, noisy, the L and onset draws) uses that one generator. Patching `numpy.random.default_rng` therefore shifts all of them. I reproduced the patch: the call with 740000 produced a generator identical to default_rng(9740000) (02_seeds.out). The smoke test printed the nominal seed ("seed(before shift) 740000"), which looks alarming but is only a label.
- Seed collision, confirmed. Exploratory seeds 749001, 749002 and 749003 (cohort() in the notebook cells that wrote explore_cv_scan.json and explore_level.json) are exactly the seeds of B5_transfusion replicates 1, 2 and 3. Seeds 749100, 749200 and 749999 do not collide.
- Does it matter? Only a little. The same seed opens the same stream, but the two codes consume it differently. The exploration drew 150 patients first. The benchmark draws a 2000-person reference cohort first, then 400 patients. In my check the first 150 sex flags of the exploratory cohort equal the first 150 sex flags of the benchmark's reference cohort, but no exploratory patient is a benchmark patient. The exploration had no transfusion step, so no B5 result was seen before the freeze. B5 is secondary and descriptive. Verdict: a bookkeeping breach of the declared seed grid, correctly disclosed in REPORT_v4.md line 66, with no effect on D1 to D4 (seeds 740000 to 743009).

## 2. Mathematics

- (M*1) I derived it by averaging the per-cell integral over a uniform age and exchanging the order of integration. A symbolic check on a piecewise polynomial exposure agrees with the kernel form to machine precision.
- (M*2) Differentiating and integrating by parts gives dH/dt = g[x(t) - E x(t - A)]. Numerically dH/dt is the same to 1e-7 for c0 = 0, 2 and 50, so c0 cancels exactly.
- The increment formula is correct. Splitting the pool average at onset gives (1/L)∫₀^L x = (1/L)∫₀^T x + x0(1 - T/L), which I confirmed to 1e-11. Integrating over each interval gives ΔH_i = g(A_i - x0 B_i), as stated. With exact L the two-increment solution returns 5.0000.
- (1 - T/L)² is correct: ∫_T^L(1 - s/L)ds = (L - T)²/(2L), and dividing by L/2 gives the share. Its meaning should be stated precisely. It is the share of the steady-state x0 contribution that survives, which is also the error amplification for a level-based estimate when g, L and c0 are known. It is not the share of the realised H when urea is raised after onset. v4lib.py lines 58 and 59 (pre term and c0*L/2) match the integrals, given steady x0 and c0 for at least L before onset.
- "L and onset enter only through 1/L terms." Structurally this is true. In size it is not small for L. In the exact two-increment case the elasticity of x0 to the assumed L is -0.642: L = 126 against a true 115 gives 4.7147, and L = 85 gives 6.0512. Calling that "weak" is not fair. In the six-draw least-squares design it costs much less. In my run (05_sens.out), measuring L with a CV of 20% instead of 10% moved the median error from 0.093 to 0.107. The author's fixed-L variant gave 0.103 against 0.096. For onset the claim is fair, but it is one-sided. Assuming onset 1 to 2 days too early changes nothing. Assuming it 1 day late gives 0.0055 relative error, and 2 days late gives 0.0181.

## 3. Code

- Units are consistent. A urea clearance of 60 L/day with x0 = 5 implies generation of 300 mmol/day, which is plausible. Steady state at G0/K0 = x0 holds exactly.
- **v4lib.py line 37: the overflow is harmless.** np.where evaluates both branches. The unused one is -inf, and the selected value is 0.0.
- make_path's anchor at half the admission value hardly matters. Anchors of 0.25× and 0.75× gave 0.098 and 0.093 against 0.093 at baseline. This supports the author's statement.
- est_increment uses ordinary least squares on the increments and ignores the fact that adjacent increments share a draw. That is inefficient but not wrong, and it would make the 0.5% bar slightly too strict, not too lenient. The estimator is exactly invariant to a common scale on all six H values (difference 4e-15). A shared run bias therefore cancels, and only the per-sample within-run CV matters. This supports the "one assay run" design.
- Signal size: the median level is 507. The interval increments are 3.6%, 5.0%, 5.75%, 1.44% and 0.10% of the level. At 0.5% CV the last interval (10 to 14 days) has a signal-to-noise ratio of 0.21, so almost all the information comes from days 0 to 10.
- **run_v4.py line 135: the transfusion breaker understates the damage.** The donor fraction is given the host's own increment, H(t) - H(0). As a result increments 2 to 5 come back exactly unchanged (0.00%), and only the first increment moves (-25.28%). Real donor cells form a closed cohort with their own gain and background. They gain at g_D(x + c_D) and have no dying-cell offset. When I built that two-population pool properly, the median error was 0.280 with 33% of people closer than Kregu, where the author's B5 gave 0.121 and 58%. The verdict flips. No red-cell production or bleeding scenario exists in run_v4.py at all.
- **run_v4.py line 144: failures fall back to the admission urea.** That is harmless at CV 0.5% (0.1% of people) but large elsewhere: 2.8% at 1%, 25.6% at 3%, 42.0% at 11%, 38.5% for three draws and 15.9% for no recovery. So D3, D4 and the S3 and B4 medians mix the estimator with admission urea, and they are not estimator errors. The section 6 table of THEOREMS_v4.md drops failures instead (nanmedian), so its 0.82 at 11% and the benchmark's 0.987 are different quantities.
- The bootstrap in analyse_v3.claim pools 4000 people and ignores replicate clustering, so [64, 67] is too narrow. A share of 65% is far enough from 50% that D1 still stands. The p_holm of 0.0039 is the floor: 4 × 1/1024, with 10 replicates.
- The CO-breath CV of 10% is an assumption. A breath test done after the event measures the current lifespan, which in acute illness may differ from the lifespan that shaped the pool.

## 4. Fairness and realism

- Kregu is a fair comparator *within the simulator*. It is essentially the oracle: 0.1685 against 0.1676 for the exact conditional median. Weight is in the regression but has no effect on x0 (v4lib.py line 15). The whole margin therefore rests on the assumed residual log-SD of 0.25. The best possible population reference reaches the D1 error (about 0.096) at a residual log-SD of about 0.142. If other covariates, or a prior urea in the record, explained that much, the win would vanish. A previous healthy urea measurement, often available in practice, is the natural real-world comparator and was not considered.
- My sensitivity runs (n = 250 × 3 replicates, CV 0.5% unless stated). Base: 0.093 against Kregu 0.155, 64% closer, which reproduces P05.

| Change | Route 1 | Kregu | Share closer |
|---|---|---|---|
| Slower recovery (starts day 7, tau 8) | 0.235 | 0.157 | 39% |
| Within-run CV 0.7% | 0.137 | 0.173 | 57% |
| Within-run CV 1.5% | 0.291 | 0.164 | 34% |
| Urea assay CV 5% | 0.098 | 0.170 | 65% |
| g drifts 10% over 14 days | 0.555 | 0.165 | 18% |
| 15% new cells at day 1 (bleeding or erythropoiesis) | 0.619 | 0.160 | 21% |
| Transfusion 15%, modelled properly | 0.280 | 0.162 | 33% |
| Pre-onset urea drifts (log amplitude 0.10) | 0.100 | 0.172 | 67% |
| L measured with CV 20% | 0.107 | 0.156 | 62% |

- Robust to: the urea assay, the anchor, the onset, L error and slow pre-event drift.
- Fragile to: the precision (0.7% is already marginal), the recovery timing, constant g and an undisturbed red-cell pool. The last two are not among the pre-registered breakers. Bleeding, haemolysis, transfusion and changes in red-cell turnover are common in acute kidney injury.

## 5. Literature (PubMed records read; retraction status read from PubMed only)

| Citation | Verdict | Registry record |
|---|---|---|
| Zhang 2018, 126 ± 26 d | matches | Zhang HD et al., J Breath Res 2018;12:036003, PMID 29400658, doi 10.1088/1752-7163/aaacf1. The abstract states 126 ± 26 days in 109 healthy subjects. |
| Carvounis 2002, FEurea about 28% | matches | Carvounis CP et al., Kidney Int 2002;62:2223-9, PMID 12427149, doi 10.1046/j.1523-1755.2002.00683.x. The abstract gives 27.9 ± 2.4% in prerenal azotaemia (24.5% with diuretics; 58.6% in ATN). |
| Dalmo 2014, 11% | unverified | No PubMed hit for author Dalmo with carbamylation, and none of 40 Firecrawl paper-search results. This is not proof that it does not exist, but the 11% figure and the "20 times" factor rest on a source I could not locate. |

- Not checked: Chen 2026, Malatesta 2026, Wynckel 2000, Stim 1995 and Han 1997.
- The SD of 26 days spans people and includes measurement error, and it comes from healthy subjects only.

## 6. The intended statement

- Supported, in simulation only: Route 1 beats the population reference for pre-event urea at a within-run CV of 0.5%, with six draws over 14 days and recovery from day 4. It ties or loses at 1% and loses at 3% and 11%. Pre-event creatinine is not stored, as an algebraic argument that was not simulated.
- Needs softening:
  - "about 20 times more precise than today's". The baseline is an unverified mouse work-up figure, not a human within-run CV.
  - "a recovering AKI". Recovery must start early. A slower recovery loses.
  - "cannot recover pre-event creatinine". THEOREMS_v4.md section 5 itself allows it where the ratio is preserved.
- Missing conditions: constant gain over the window; an undisturbed red-cell pool (no bleeding, transfusion or turnover shift); a population comparator whose unexplained spread is about 0.25 log units.

Suggested wording: "In simulation, the person's own CarbHb increments recovered pre-event urea better than a population regression, but only when the assay's within-run CV was near 0.5% (the only repeatability figure found, from a mouse work-up, is about 11%), six samples spanned the rise and early recovery of urea, the carbamylation gain stayed constant, and the red-cell pool was undisturbed. A 10% drift in gain, a 15% influx of new cells, a properly modelled transfusion or a slower recovery each removed the advantage. The marker stores urea, not creatinine, so pre-event creatinine follows only if the urea-to-creatinine ratio is preserved."

## REPORT_v4.md claims to correct

- Line 11: say that the 95% is the surviving share of the steady-state pre-event signal, not of the measured level.
- Line 16: "three or more times" is enough only without noise. Three draws over 7 days failed (1.108).
- Line 18: "onset wrong by a day changed nothing" holds only for an onset assumed too early.
- Lines 44 and 49: the transfusion result rests on a breaker that leaves increments 2 to 5 unchanged. Done properly it loses (0.280, 33%).
- Line 47: correct, and consistent with my L-error check.
- Lines 53 to 57: add the conditions on constant gain, the undisturbed pool and the comparator spread. Make "recovers" read "recovers within about a week". Drop or qualify "20 times".
- Line 59: "establishes" is too strong; "suggests" fits a simulation.
- Line 65: no red-cell production model exists in the run.
- Missing: the failure fallback rates and the fact that the D3 and D4 medians mix the estimator with admission urea.
- Line 66: accurate. Line 67: accurate.
