# RSR v3: which routes recover the healthy reference and beat the population (simulation)

Pre-registered (PREREG_v3.md, frozen 2026-12-05T11:03:27Z, hashes in FREEZE_v3.txt and verified by an independent reviewer). **Simulation only.** The open real data could not be reached from this workspace. The independent review is in review/REVIEW_v3.md, and its corrections are applied below.

## The claim tested, per route

The general claim is that a person's healthy value can be recovered more accurately than the best population reference. Here the test is an acute fall in kidney function, and the target is pre-event creatinine.

The main comparator is Kreg, a regression of healthy creatinine on age, sex and weight. Its median error was about 0.10. The reviewer found it is close to the best this simulator allows (residual log-SD 0.147, against 0.145 for a flexible predictor), so it is not a weak opponent.

- **Route 1 (Claim A proper):** the person's own post-onset draws only, plus cystatin C on the same draws.
- **Route 2:** the admission draw plus a matched cohort.
- **Route 3, as tested:** one old creatinine value 0.5 to 5 years earlier, used raw with no drift law applied.

## The maths, checked twice

The reviewer derived these independently from the ODE.

- **Creatinine alone, onset unknown.** The baseline is not identified. The Jacobian has rank 1 for 2 unknowns.
- **Creatinine plus cystatin C, onset unknown.** The onset and both baselines are identified in closed form:

  τ = ln(r_c/r_y)/(k_y − k_c),  C0 = a_c(1 − r_c e^{k_c τ}).

  The determinant is (k_c − k_y)(ρ − 1)e^{−(k_c + k_y)τ}/ρ³. The closed form round-trips to 7e−13, and noise-free fits recover the baseline to 2.5e−14.

  The conditions are: steady state before onset; one step fall; constant generation of both markers; the same fold change in clearance for both; and different relaxation rates.

  If cystatin C has an unknown non-renal clearance, identification fails. It returns only if **both** the ratio of the distribution volumes and the creatinine secretion fraction are supplied, and those are population constants. I found no prior paper using two markers to date onset and recover the baseline, but my search was not exhaustive, so I do not claim it is new.
- **Information bound, computed before the run.** The reviewer reproduced all 27 cells. The bound was below Kreg in one cell only: presentation 4 h after onset with a 90% fall in GFR.

## Primary results (S0)

Designed draws were at 0, 3, 6, 12, 24 and 48 h after admission. Creatinine CV was 3% and cystatin C CV 4%. There were 10 replicates of 400 people each.

| Claim | Method median error | Kreg median error | Ratio | Holm p | Share closer [95% CI] | Holds |
|---|---|---|---|---|---|---|
| C1 Route 1 dual-marker, onset unknown | 0.690 | 0.101 | 6.68 | 1.00 | 13% [12, 14] | No |
| C2 the same, onset ≤ 6 h before admission | 0.101 | 0.101 | 1.01 | 1.00 | 48% [44, 52] | No (tie) |
| C3 Route 2 cohort regression | 0.090 | 0.101 | 0.89 | 0.005 | 57% [56, 59] | Yes |
| C4 Route 3 one old value | 0.045 | 0.101 | 0.43 | 0.005 | 73% [72, 74] | Yes |
| C5 dual-marker + Kreg (population-assisted) | 0.116 | 0.101 | 1.14 | 1.00 | 47% [46, 49] | No |

With 10 replicates, a p of 0.005 is the smallest this design can produce. It shows the results are stable across simulation seeds. It is not evidence about patients.

**Predictions recorded before the run.**
- C1, C3 and C4 came out as predicted.
- I predicted C2 might hold for the most severe falls (f = 0.1). It did not: ratio 1.08, 52% [45, 59].
- I predicted the non-renal clearance and cystatin generation breakers (B1, B2) would do the most damage. They did not: 0.762 and 0.657, against 0.690 in S0.
- C5 was expected to show a small gain at most, and it lost. The cause is the person-level variance from the fit's own Jacobian, which is overconfident. 20.5% of people had |z| > 2 against 4.6% expected, so the hybrid trusted bad fits.

## Secondary results (descriptive)

Each cell gives the median error, with the share of people closer than Kreg in brackets. Kreg's error was 0.097 to 0.101 throughout.

| Scenario | Route 1 dual | Route 1, onset known exactly | Route 2 cohort | Route 3 old value |
|---|---|---|---|---|
| S0 designed draws | 0.690 (13%) | 0.346 (25%) | 0.090 (57%) | 0.045 (73%) |
| S1 routine daily draws | 0.795 (8%) | 0.429 (19%) | 0.088 (56%) | 0.043 (74%) |
| S2 low assay noise | 0.570 (19%) | 0.158 (37%) | 0.092 (55%) | 0.039 (76%) |
| S3 high assay noise | 0.762 (9%) | 0.605 (14%) | 0.089 (58%) | 0.052 (67%) |
| B1 non-renal cystatin clearance | 0.762 (9%) | 0.363 (23%) | 0.091 (55%) | 0.042 (72%) |
| B2 cystatin generation +30% | 0.657 (12%) | 0.308 (26%) | 0.090 (57%) | 0.041 (75%) |
| B3 creatinine generation −30% | 0.346 (16%) | 0.227 (30%) | 0.082 (62%) | 0.043 (74%) |
| B4 GFR falls over 12 h | 0.414 (17%) | 0.627 (7%) | 0.086 (59%) | 0.042 (75%) |
| B5 fixed absolute secretion | 0.725 (8%) | 0.347 (22%) | 0.082 (59%) | 0.043 (74%) |

**The one corner where the person's own data win (exploratory, not pre-registered as a claim).** With onset known exactly and presentation within 6 h, creatinine alone reached 0.047 to 0.058 (65% to 77% closer than Kreg). With onset known only to ±3 h it fell to 0.104 to 0.164 (32% to 50%).

## Robustness, from the reviewer's own runs

**Route 3.**
- Its ratio to Kreg stayed below 1 when any single assumption was made worse (0.53 to 0.71).
- With all four made worse at once it reached 1.03, a loss.
- The degraded values were the reviewer's choices, not sourced.

**Route 2.**
- In my runs the cohort shared each breaker with the test patients, so "held under all breakers" was true by construction.
- With a cohort whose falls were milder than the patients', the ratio was 0.99, so the gain disappeared.
- With creatinine generation falling in the patients but not the cohort, the ratio was 1.12, a loss.
- Without cystatin C the ratio was 0.95.

**Calibration.** Retuning healthy creatinine to Pottel's spread (log-SD about 0.16) kept both wins: Route 2 at 0.92 and Route 3 at 0.49.

## Verdict per route (simulation)

- **Route 3 (one old value) beats competition.** The margin is large under the assumed drift (about 1 mL/min per year) and within-person CV (4.4%, from an abstract). It shrinks to a tie when every assumption is made worse at once.
- **Route 2 beats competition modestly** (about 11% lower error). This needs a cohort that matches the patients' event and disease process (Table 4) and cystatin C at admission. With a mismatched cohort the gain vanishes or reverses.
- **Route 1 (Claim A) does not beat competition in the acute setting.** It stays exploratory. Even with onset known exactly it fails overall (0.346). It wins only for onset known to the hour and presentation within 6 h.
- **The second-marker design identifies onset in theory under five conditions.** In simulation it carries too little information to compete.
- **The chronic results are unchanged.** Fitted dynamics did not beat the population average; OLD+LX did; skin autofluorescence needs a device CV of about 0.01.

## Why Route 1 fails here (interpretation)

The person's post-onset data carry the pre-event value only through transients, which fade as e^{−kτ}.

- **Cystatin C.** Its post-onset half-life ranges from about 2 h at normal function to about 18 h after a severe fall (f = 0.1). So it is not always "hours". Either way, its transient has largely faded by a typical presentation 12 to 36 h after onset.
- **Creatinine.** Its own transient is also limiting. Even with onset known exactly, the information bound exceeds Kreg's error once presentation is 12 h or later after onset.

This is Theorem M in the acute setting. It is consistent with the chronic results (old records win; fitted dynamics do not), but I would not yet call it a single explanation of everything.

**A design rule for a future Route 1 measurement (opinion, untested).** Choose a marker whose memory is long compared with the time since onset, and whose person-specific gain cancels. Carbamylated haemoglobin, which integrates urea over the red-cell lifespan, fits the first part on paper. Its precision near normal kidney function and the urea-to-creatinine link would need a measurement study. I have not tested it.

## Limits and deviations

- Everything here is simulated. The proxy refused physionet.org (MIMIC-IV and eICU demos) and wwwn.cdc.gov (NHANES).
- Several parameters come from abstracts only: Pottel 2008, Carobene 2017, Sjöström 2005, Zhai 2016, and Pickering 2013 (partly read).
- **Not declared in the pre-registration.** Two simulator details found by the reviewer: a floor of 45 mL/min on healthy GFR (v3lib.py), and onset falling on the first grid step (0.05 h). The second shifts draw values by at most 1% and does not change a conclusion.
- The predictions drew on the earlier exploratory acute review, so they were not made blind.
- Route 3 as tested is "one old value", not "old record plus laws". A drift law was described in THEOREMS.md but not applied.
