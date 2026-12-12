# Referee report: acute kinetic recovery of a pre-injury baseline, and the proposed restructuring of RSR

Independent review, 5 December 2026. Everything here is exploratory. Nothing in this folder touches rsr_bench2, rsr_explore or the paper source.

**Files in this folder**

- `acute_lib.py`: model, estimators, bootstrap.
- `run_acute.py`: the main run (seeds 720001 to 720086; calibration group seed 720999). Output `results_acute.json`.
- `results_extra.json`: bypass-like dilution and signed bias (seeds 720201 to 720220), code in the notebook cell "Extra breaker" (log.md, 5 December).
- `tables_acute.md`: every table below, written by code from the two JSON files.

Labels used below. **Fact**: a number my code printed or a statement I read in a source. **Interpretation**: what I think the fact implies. **Opinion**: a judgement a reasonable referee could dispute.

---

## Verdicts in one place

| Task | Verdict |
|---|---|
| A. Identification | The known-onset claim is correct as algebra, and stronger than stated (a step change in generation at onset is also absorbed). The unknown-onset claim is correct. The error formula is exact for a late onset guess and an underestimate for an early one. Non-step GFR and an unknown volume path break point identification; with them only a set is identified, and it is wide. |
| B. Simulation | With literature parameters and realistic noise, the person-only kinetic estimator KIN does **not** beat the healthy-population mean K1 in any setting except dense sampling (5 draws in the first day), a severe GFR fall (90%) and onset known to within about 0.8 h. With once-daily sampling it never beats K1. KIN combined with a population prior beats K1 by a modest margin (20 to 35% lower median error) but that estimator uses population data. |
| C. Restructuring | Calling the kinetic method "Route 3" is not honest under the paper's own definitions; it is Route 1 data plus a law with a known-onset anchor, and mechanically it is Theorem M applied to the measured variable's own transient. A cardiac-surgery win would be a retrospective validation of pre-event value recovery, not clinical proof of RSR. "Versatile across the disease spectrum" is not supported. |
| D. Earlier SAF analysis | The tables match the JSON exactly. One input is wrong in the optimistic direction: the ICC of 0.965 is an average-of-two-timepoints ICC, so today's device CV is nearer 0.052 than 0.037. The conclusion "today's device fails" is therefore stronger, not weaker. The "requirement" framing overstates what a most-favourable model can establish. |

---

## A. Identification for the creatinine model

Model: dC/dt = (G − GFR·C)/V, steady state before onset, so C(t) = C0 for t ≤ t0.

**A1. Onset known, step fall, constant G′, GFR1, V after onset.** (Fact, algebra.)
C(t) = a + b·e^{−k(t − t0)} for t ≥ t0, with a = G′/GFR1, b = C0 − a, k = GFR1/V. The data identify (a, b, k) generically from three distinct post-onset times provided b ≠ 0 and k > 0; with equal spacing Δ, e^{−kΔ} = (C3 − C2)/(C2 − C1). Then C0 = a + b. G and V are not needed. This is stronger than the author's claim: a step change in G at t0 (for example a fall in generation with critical illness) is also absorbed, because C0 is the initial condition, not G/GFR0. What is required is that the post-onset system is time-invariant and the pre-onset state was steady.
Check: noise-free, the fitted C0 matched the closed form to a median of 1e-3 to 4e-3 relative (the gap is the k grid), and an Euler solver matched the step solution to 0.13% (notebook cell "Write the creatinine kinetic simulation script", log.md).

Two qualifications the claim leaves out:
1. Identification is generic, not well conditioned. The memory of C0 in the data decays as e^{−k1(t − t0)}, so the extrapolation back to t0 amplifies noise by roughly e^{k1(t1 − t0)} and by the inverse spread of the sampling times within the transient. This is Theorem M with λ = GFR1/V. With the literature inputs below, k0 has median 0.164 per hour (5 to 95%: 0.105 to 0.265), so for a 50% fall the time constant is about 12 h. Samples at 24 h and 48 h sit on the plateau and carry almost nothing about C0.
2. The estimand is the **pre-event** value C(t0). It equals a healthy reference only in a person who was healthy and in steady state before the event.

**A2. Onset unknown.** (Fact, algebra.) Not identified. Any t0 ≤ t1 gives the same post-onset curve family, so the data determine only the fitted curve, and C0 = Ĉ(t0) moves with the unknown t0. The identified set, for onset in a window [t1 − W, t1], is the image of that window under the fitted curve: [Ĉ(t1 − W), Ĉ(t1)] for a rising series. Its upper end is the (fitted) first reading, so the admission value K0 is the upper bound of the set. A physiological lower bound (C0 > 0) trims the lower end.
Simulation (fact): with W = 48 h the set covered C0 in 87 to 100% of people, with median width 1.1 to 1.95 times C0. A 95% population range for healthy creatinine is about 0.6 times C0 wide, so the set is uninformative.

**A3. Onset known with error δ (t0_hat = t0 + δ).** (Fact, algebra.)
Ĉ0 − C0 = (C0 − C∞)(e^{−k1 δ} − 1), so the relative error is (1/f − 1)(1 − e^{−f k0 δ}) for δ > 0 and (1/f − 1)(e^{f k0 |δ|} − 1) for δ < 0, with f = GFR1/GFR0.
- For δ > 0 the error is exactly the creatinine rise over [t0, t0 + δ]. The author's statement is exact there.
- For δ < 0 the error is larger than that rise and grows exponentially. The author's statement understates it.
- For small δ the relative error per hour is (1 − f)·GFR0/V, about 8% per hour at f = 0.5 with the inputs here.

**A4. Non-step GFR fall.** (Fact, algebra.) If GFR(t) is an unknown function, C0 is not identified. Any C0′ can be reached by some non-negative GFR path, subject to the maximal rise rate G′/V (anuria). If GFR is assumed non-increasing after t0, C is non-decreasing, and the identified set is [max(0, C(t1) − (G′/V)(t1 − t0)), C(t1)]. The lower end needs G′/V, which is a population quantity. A parametric ramp (linear fall over an unknown τ) adds one parameter and is generically identified with four or more transient samples. I did not test that estimator.

**A5. Volume changing with fluids.** (Fact, algebra.) Mass balance is d(VC)/dt = G − GFR·C.
- If V(t) is known (charted inputs and outputs, as in Pickering 2013), the system is a known linear time-varying ODE, and C0 is still identified as its initial condition with known t0.
- If V(t) is unknown, dilution and GFR are confounded, and C0 is not identified.
- An instantaneous dilution at onset (bypass priming) is not absorbed. The post-onset curve starts at C0/(1 + φ), so KIN estimates C0/(1 + φ), a bias of −φ/(1 + φ).
- Simulation (fact): signed median bias −0.047 to −0.140 for φ = 0.05 to 0.15 with dense sampling. This is close to the predicted −0.048 to −0.130.

**Summary of A.** Point identification holds only for a step fall, a known onset, a known or constant volume, and time-invariant G′ and GFR1 within the sampling window. Everything else gives a set. Relaxing any of these four premises is the clinical norm, not the exception.

---

## B. Simulation

### Parameters (each with its source)

| Quantity | Value used | Source | Read in full? |
|---|---|---|---|
| Healthy creatinine by sex | men 0.90 [0.63 to 1.16], women 0.70 [0.48 to 0.93] mg/dL, flat 20 to 70 y; lognormal, log-SD = ln(upper/lower)/3.92 | Pottel 2008, doi 10.1016/j.cca.2008.06.017 | No (abstract) |
| Alternative healthy reference | women 69 [52 to 89], men 86 [61 to 108] µmol/L | Erlandsen and Randers 2018, doi 10.1002/jcla.22433 | No (abstract) |
| Within-person biological CV | 4.4% (enzymatic), 4.7% (alkaline picrate) | Carobene 2017 (EuBIVAS), doi 10.1373/clinchem.2017.275115 | No (abstract) |
| Analytical CV | 1.1% enzymatic, 4.4% alkaline picrate | Carobene 2017 | No (abstract) |
| Creatinine generation | G = (27 − 0.173·age)·weight/1440 mg/min | as tabulated in Pickering, Ralib and Endre 2013, doi 10.1186/cc11931 (their ref. 38, not identified) | Mostly (first ~30k characters of full text) |
| Volume of distribution | V = 0.6·weight (total body water) | Pickering 2013 | as above |
| Fall in generation in illness | 1.5% per day; 30% loss as a sensitivity | Pickering 2013 (citing their refs 20, 21, unread) | as above |
| GFR falls | 33.3, 50, 66.7% step losses | Pickering 2013 | as above |
| GFR falls | 90% | Waikar and Bonventre 2009, doi 10.1681/ASN.2008070669 | No (abstract) |
| Dilution by crystalloid | 11 to 19% fall in creatinine with 1 L/h for 6 h | Pickering 2013 abstract | as above |
| Kcov | IDMS MDRD (175) back-calculated at eGFR 75 mL/min/1.73 m² | KDIGO/ADQI convention as described in Thongprayoon 2016 (doi 10.1186/s12882-016-0220-z) and Bernier-Jean 2017 (PMC5410063) | No; Thongprayoon partly |
| Post-bypass falls in creatinine | >10% fall in 52% of adults (Ho) and a fall in 54% of 3,123 (Lassnigg) | as quoted in Bojan 2013, doi 10.1371/journal.pone.0079308 | No |
| Post-bypass creatinine and haematocrit | r² 0.91 | Takaki 2015, doi 10.1093/icvts/ivv184 | No (abstract) |

**Not found, so treated as assumptions and varied:**
- **Person factor on G.** Log-SD 0.15. Weight cancels from k = GFR/V, so it needs no source.
- **ICU sampling schedules.** I found no source giving post-event draw times. "Daily": first draw 2 to 12 h after onset, then +24 h and +48 h. "Dense": first draw 2 to 6 h after onset, then every 6 h to +24 h (5 draws).
- **Hour-scale biological noise.** The EuBIVAS CVI is week to week in healthy people; its size between draws hours apart in ICU patients is unknown. The primary noise is √(1.1² + 4.4²) = 4.5%. Sensitivity runs use 1.1% (analytical only) and 6.2% (picrate).
- **Size of bypass dilution.** φ = 0.05 to 0.15, at onset, returning with a 24 h half-life.

**One check on the inputs (fact).** The implied healthy GFR at 80 kg had median 132 mL/min (5 to 95%: 84 to 212). That is somewhat high, so k0 may be too fast. I therefore ran k0 × 0.75 and × 0.5. A slower k0 helps KIN.

**Estimators.**
- K0: first reading.
- K1: Pottel mean by sex.
- Kcov: MDRD75 back-calculation.
- LIN: straight line through the readings to the assumed onset.
- KIN: profile least squares of a + b·e^{−k(t − t0_hat)} on relative residuals, with C0 floored at 0.05 mg/dL.
- KIN+K1 and KIN+Kcov: log-scale inverse-variance combination. The KIN variance comes from a per-person parametric bootstrap that includes the onset error. The prior widths are the rms log error of K1 (0.162) and Kcov (0.247) in a separate calibration group.
- Onset error: uniform in ±δ, never after the first draw.
- "Unknown onset" uses a guess 24 h before the first draw. Because C0 is not identified, any point guess is arbitrary; the floor makes that row's error about 0.93.

n = 4000 people per cell. Intervals are 1000-resample bootstraps over people.

### Primary results

Median relative error in C0. The bracket is the share of people closer than K1.

**Dense sampling.**

| Estimator | f = 0.67 | f = 0.5 | f = 0.33 | f = 0.1 |
|---|---|---|---|---|
| K0 admission value | 0.172 (33%) | 0.276 (15%) | 0.388 (6%) | 0.546 (2%) |
| K1 population mean by sex | 0.105 | 0.107 | 0.110 | 0.111 |
| Kcov MDRD at eGFR 75 | 0.197 (29%) | 0.193 (29%) | 0.197 (29%) | 0.196 (29%) |
| LIN to exact onset | 0.175 (31%) | 0.256 (17%) | 0.298 (13%) | 0.186 (32%) |
| KIN, onset exact | 0.126 (44%) | 0.115 (47%) | 0.109 (50%) | 0.094 (53%) |
| KIN, ±1 h | 0.128 (44%) | 0.120 (46%) | 0.116 (48%) | 0.113 (48%) |
| KIN, ±3 h | 0.134 (41%) | 0.155 (38%) | 0.184 (33%) | 0.218 (28%) |
| KIN, ±6 h | 0.156 (37%) | 0.213 (29%) | 0.276 (22%) | 0.373 (16%) |
| KIN, ±12 h | 0.181 (32%) | 0.280 (21%) | 0.388 (14%) | 0.552 (9%) |
| KIN, ±24 h | 0.206 (28%) | 0.343 (15%) | 0.484 (9%) | 0.725 (5%) |
| KIN + K1 prior, onset exact | 0.091 (68%) | 0.084 (66%) | 0.082 (66%) | 0.072 (66%) |
| KIN + K1 prior, ±3 h | 0.094 (66%) | 0.099 (62%) | 0.104 (58%) | 0.104 (56%) |
| KIN + K1 prior, onset unknown | 0.114 (44%) | 0.111 (42%) | 0.113 (40%) | 0.121 (40%) |
| KIN + Kcov prior, onset exact | 0.141 (37%) | 0.119 (43%) | 0.107 (48%) | 0.084 (56%) |

**Daily sampling.**

| Estimator | f = 0.67 | f = 0.5 | f = 0.33 | f = 0.1 |
|---|---|---|---|---|
| K0 admission value | 0.259 (17%) | 0.429 (6%) | 0.621 (2%) | 0.951 (1%) |
| K1 | 0.109 | 0.109 | 0.109 | 0.107 |
| Kcov | 0.196 (29%) | 0.202 (28%) | 0.202 (29%) | 0.199 (28%) |
| KIN, onset exact | 0.322 (21%) | 0.304 (25%) | 0.217 (30%) | 0.152 (39%) |
| KIN, ±3 h | 0.320 (21%) | 0.326 (22%) | 0.272 (23%) | 0.256 (25%) |
| KIN + K1 prior, onset exact | 0.106 (57%) | 0.106 (60%) | 0.102 (60%) | 0.088 (63%) |
| KIN + Kcov prior, onset exact | 0.164 (34%) | 0.173 (32%) | 0.171 (34%) | 0.129 (41%) |

**Key 95% intervals (facts):**

- Dense, f = 0.1:
  - KIN exact: 0.094 [0.090, 0.098], share 0.53 [0.52, 0.55].
  - K1: 0.111 [0.107, 0.114].
  - KIN+K1: 0.072 [0.070, 0.075], share 0.66 [0.65, 0.68].
- Dense, f = 0.33: KIN exact 0.109 [0.104, 0.113], share 0.50 [0.48, 0.51]. This is a tie.
- Daily, f = 0.5: KIN exact 0.304 [0.287, 0.320], share 0.25 [0.23, 0.26].

**Bias (fact).** KIN is nearly unbiased: signed median −0.001 to −0.020. With daily sampling its lower quartile is about −0.92, which means about a quarter of people hit the floor. The error is variance, from extrapolating a three-parameter curve fitted to three noisy points.

### Crossover in onset precision (facts)

Onset-error grid: 0, 0.5, 1, 1.5, 2, 3, 4, 6, 8 and 12 h.

- **Daily sampling.** KIN never beats K1, at any f. It beats Kcov only at f = 0.1, with onset known to within about 1.3 to 1.7 h.
- **Dense sampling against K1.** The median crosses at δ* = 0.15 h (f = 0.5), 0.37 h (f = 0.33) and 0.82 h (f = 0.1). At f = 0.67 it never crosses. The share closer than K1 exceeds 50% only at f = 0.1, for δ up to 0.81 h.
- **Dense sampling against Kcov.** δ* is 2.7 to 5.1 h for f ≤ 0.5. Kcov is a weak comparator here: median Kcov/C0 = 1.193 against the Pottel reference, so it is biased high.

**Interpretation.** For KIN to beat a population mean, onset must be known to within about an hour, sampling must be dense within the first day, the fall must be severe, and noise must be near 4.5% or less. This matches the analytic slope of (1 − f)·k0 per hour.

### Sensitivity (f = 0.5, facts)

- **Noise is decisive.**
  - Analytical noise only (1.1%), dense: KIN 0.027 (84% closer than K1); at ±3 h, 0.115 (49%).
  - Analytical noise only, daily: 0.077 (55%).
  - Picrate noise (6.2%): KIN loses everywhere (dense 0.160, daily 0.392).
- **Slower kinetics help.** With k0 × 0.5, dense KIN is 0.072 (62%) and daily 0.117 (45%).
- **Reference mismatch.** With the truth drawn from Erlandsen and K1 from Pottel, K1 rises to 0.114 to 0.116 and Kcov becomes as good as K1 (0.120 to 0.124). Dense KIN is 0.111 (48%), a tie.

### Premise breakers (onset exact, facts)

| Scenario | Dense, f = 0.5 | Daily, f = 0.5 |
|---|---|---|
| K1 reference | 0.105 to 0.112 | 0.108 to 0.114 |
| Gradual fall over 6 h | KIN 0.207 (29%) | 0.299 (23%) |
| Gradual fall over 24 h | KIN 0.114 (50%); K0 0.036 | 0.281 (22%); K0 0.068 |
| Recovery from 24 h, half-time 24 h | KIN 0.120 (45%) | 0.927 (0%) |
| Generation −30% over 72 h | KIN 0.143 (40%) | 0.932 (6%) |
| Dilution 5 to 10% over 6 h after onset | KIN 0.095 to 0.102 (50 to 53%) | 0.211 to 0.260 |
| Bypass-like dilution at onset, φ = 0.10 | KIN 0.128 (45%), bias −0.105 | 0.267 (26%), bias −0.139 |
| Bypass-like dilution at onset, φ = 0.15 | KIN 0.149 (40%), bias −0.140 | 0.280 (25%), bias −0.199 |

Full table, including f = 0.33: `tables_acute.md`.

**Interpretation.**
- A gradual fall is the most damaging premise failure for KIN.
- With slow falls, creatinine has barely moved at the first draw, so K0 becomes the best estimate. That is not a success of any method.
- Bypass dilution biases KIN downward by about φ/(1 + φ), which is exactly the cardiac-surgery situation.
- Dilution that occurs after onset barely hurt KIN in this one-compartment model. I would not rely on that, because the model has no distribution compartment.

**Circularity (interpretation).** The primary cells are generated by the same one-compartment, step, constant-parameter model that KIN assumes. With zero noise KIN is exact by construction, so those cells test only noise conditioning. The breakers are still inside my one-compartment model. Two-compartment distribution, rising tubular secretion of creatinine as GFR falls, and real hour-scale variability are all absent. Only real data with a hidden measured baseline can test the method. The proposed MIMIC design is the right kind of test, subject to Section C.

---

## C. The restructuring proposal

### Naming

**Facts.**
- ROUTES.md and the paper (content7.js, Section 7) define Route 3 as "records and laws about the person". Its channels are old values, stored samples, an integral-control set point, a conservation law, a monozygotic twin and a remission state.
- Each channel supplies a constraint Cm0 = v that does not depend on post-onset visits (Theorem R3).
- Route 1 is the person's own post-onset visits. Theorem R1 (d)(i) already states that a known onset plus a known growth law recovers m0 exactly.

**Interpretation.**
- The kinetic method uses only post-onset readings of the person, a known law, and a known onset. That is Route 1 data with the R1 (d)(i) anchor.
- Mechanically it is Theorem M (memory decaying as e^{−λT}) with the measured variable as its own memory state, λ = GFR1/V.
- It uses no record of the person from before onset, so it does not meet Route 3's definition.
- It also sits outside the steady-state "visit" abstraction (A′, g, m_a) that Routes 1 and 2 are written in. It does not contradict Proposition 1 (d), because it uses several off-steady-state samples, not one adapted visit.
- Renaming it "Route 3" would redefine a route after seeing which method works, and would leave the old-records route (the only family that beat K1 robustly in the exploration) without its name.

**Opinion: an honest name** is "Route 1, transient form" or "memory route (Theorem M), acute case". If a new heading is wanted, call it Route 4 and keep Route 3 as defined.

### Does a cardiac-surgery win count as clinical proof?

**Opinion: no.** It would be a retrospective validation of pre-event value recovery in one setting. A referee would raise the following.

1. **Those patients already have a measured baseline.** The method has no use case in the validation population. The niche is previously well people with no bloods (trauma, witnessed arrest, toxin exposure), who differ in kinetics, fluids, rhabdomyolysis (which raises G) and onset precision. Success in surgery does not transfer by argument.
2. **The estimand differs.** A pre-operative creatinine in a cardiac-surgery population (much CKD and diabetes) is a pre-event value, not the RSR disease-free reference m0.
3. **Known biases.**
   - Bypass haemodilution coincides with onset. Creatinine falls after bypass in about half of adults (as cited in Bojan 2013), and post-operative creatinine tracks haematocrit (Takaki 2015).
   - My breaker shows a bias of about −φ/(1 + φ).
   - Injury after surgery is often not a step at bypass time.
4. **Sampling.** If MIMIC post-operative creatinine is drawn about daily, my simulation predicts KIN loses to K1. This should be checked in the data before any claim.
5. **Selection circularity.** Selecting "AKI" patients with KDIGO criteria computed from the hidden pre-operative value leaks the target. Selection must use only post-operative data.
6. **Comparators.** Dauvin 2019 (doi 10.1038/s41746-019-0192-z; abstract read only) compared against "baseline = admission value". A fair test also needs K1 by sex, Kcov, a population-trained model, and KIN + K1. KIN + K1 is the one most likely to win, and it is category (c).
7. **Registration.** Given the history of post hoc forms in this project, the test should be pre-registered.

### Is "versatile across the disease spectrum" supported?

**Facts across all evidence.**
- **Frozen benchmark.** C1 (R1 < K1) and C3 (Route 2 < K1) failed at every spread in both generators. C2 held in 2 of 6, and REPORT.md section 5 attributes the G1 k = 4 success to the mean-based K2. C4 held in 3 of 4; R1 against K0 in G2 failed, with share 0.501.
- **Exploration.** Only old-value methods (OLD+ivwI, OLDboth) beat K1 robustly. No visit-only method was robust.
- **SAF.** Today's device fails.
- **Creatinine.** Person-only KIN beats K1 only in a narrow corner. With a population prior it gains modestly.

**Interpretation.** The evidence supports versatility of the *framework*: one set-valued identification language, error identities, and a counting rule. It does not support versatility of *performance*. In every domain tested, person-only recovery beat a population reference only under narrow, quantified conditions.

### Defensible claims

1. One post-onset steady-state observation does not identify the reference (Proposition 1 (d)), and the identified set is computable.
2. With a known onset, a step change and a time-invariant post-onset system, the pre-event value is identified from three or more transient readings, without G or V. A step change in generation at onset is absorbed.
3. With unknown onset only a set is identified, with the admission value as its upper end. In simulation it is uninformative (width 1.1 to 1.95 times C0 for a 48 h window).
4. Error per unit onset error has the closed form above. To beat a population mean, onset must be known to within about an hour, with several draws inside the first day and a severe GFR fall (simulation, literature inputs).
5. Across glucose-insulin models, skin autofluorescence and creatinine, the person's own post-onset data carry information about the reference mainly through the level trajectory and its memory, not through fitted dynamics.
6. Combining a person's kinetic estimate with a population prior reduced median error by about 20 to 35% against the population mean when onset was known within 3 h. This is a category (c) result and should be labelled so.
7. Old values of the person (Route 3 as defined) are the only family that beat K1 robustly in the exploration.

### Claims to drop or not make

1. "The acute kinetic method is Route 3."
2. "Clinically proven", or "clinical proof", from a cardiac-surgery retrospective test.
3. "The RSR model is versatile across the disease spectrum" as a performance claim.
4. "Claim A holds in acute illness" without the conditions (dense draws, onset within about an hour, low noise, step fall).
5. "C0 is identified with unknown onset", or any point estimate presented under unknown onset.
6. "Baseline error per unit onset uncertainty is roughly the rise" without the asymmetry. For an early guess it is larger and grows exponentially.
7. Any statement that the new method changes, extends or supersedes the frozen benchmark's conclusions. It is a different model and a different estimand, and the benchmark's C1 and C3 failures stand as registered.
8. "SAF meets Claim A with a device CV of 0.01" as a sufficient condition. It is necessary in the most favourable model only.

### Relation to the frozen benchmark (fact and interpretation)

The new method changes no conclusion of rsr_bench2. Structurally it is the acute analogue of LX: a person's level trajectory extrapolated to a known onset. In the benchmark, LX beat K1 in G2 and OLD+LX beat K1 in both generators. The creatinine result is consistent with that: the information sits in the level path and the onset anchor, not in fitted dynamics. Any paper version must report the frozen results unchanged, with the acute work in a separate, clearly exploratory section or a new pre-registered study.

---

## D. Check of the SAF analysis (CLAIM_A_EXACT.md, memory_feasibility.json)

**Numbers.** Fact: every value in both tables and in the robustness table of CLAIM_A_EXACT.md matches memory_feasibility.json to the stated precision. The notebook code (cells 176 and 178) matches the description.

**An input error, in the optimistic direction.**
- I read Adl Amini 2022 (doi 10.3390/jcm11164709) through the research tool. The two-timepoint ICCs were "calculated based on mean rating (k = 2), absolute agreement, two-way random effects", and 0.965 is the "average score" row.
- That is the reliability of the average of the two visits. The single-occasion equivalent is 0.965/(2 − 0.965) = 0.932 (Spearman-Brown, my arithmetic).
- That gives a test-retest CV of √(1 − 0.932) × 0.36/1.80 = 0.052, not 0.037.
- The repeat interval was 14 to 21 days, not years, so long-term within-person drift is not in that figure either. The paper reports a spray-tan outlier, which is an example of a drift in the person factor.

Interpretation: the conclusion "today's device fails" is strengthened.

**Assumptions that make the stated requirement a lower bound, not a requirement.**
1. Glycaemia drives SAF with elasticity 1, although Sell 2016 found about 10% of variance explained.
2. Glucose is constant from birth to age 50 for everyone, and age is known and identical.
3. The post-onset glucose path (ramp shape, diseased level xD) is known without error.
4. Onset time is known exactly.

Under these assumptions, a CV near 0.01 is necessary, not sufficient. "Claim A is a measurement requirement and the bar is a number" overstates this.

**Other points.**
- The ratio estimator recovers the fold change x0/xD, so it depends on xD being measured. Its noise is not included.
- The decay rate comes from 27 donors (Verzijl 2000). Calling it "no population data" is defensible only if it is labelled a law constant.
- The text says "a marker with mean life of about a decade", but the marker tested has a half-life of 14.8 y, a mean life of 21.4 y.
- There are no Monte Carlo intervals (n = 3000, one seed per cell). The author correctly calls the 20-year result (0.063 against 0.066) a tie.

I did not re-read Verzijl 2000, Wolffenbuttel 2025 or Sell 2016.

---

## Single most useful next step

**Opinion.** Before any further simulation or a restructure, I would extract two numbers from MIMIC (or any ICU dataset), for patients with a known-time event and a measured pre-event creatinine:

1. the distribution of draw times in the first 24 h after the event;
2. hour-scale creatinine variability in stable patients.

My simulation shows these two quantities decide whether the person-only estimator can beat a population mean at all. If most patients have fewer than about four draws in the first day, or short-term noise is near 4.5%, the kinetic route cannot be the core of the paper. If both are favourable, pre-register the MIMIC test with:

- selection blind to the pre-operative value;
- K1, Kcov, a population-trained model and KIN + K1 as comparators;
- a haematocrit-based dilution correction;
- the estimand stated as the pre-event value.

---

## Coverage and limits of this review

**Read.**
- Full or near-full text: Pickering 2013 (first ~30k characters, without the reference list); Adl Amini 2022 (passages and tables through the research tool).
- Abstracts only: Waikar and Bonventre 2009, Pottel 2008, Erlandsen and Randers 2018, Carobene 2017, Jones 1998, Pickering and Endre 2010, Thongprayoon 2016, Dauvin 2019, Bojan 2013, Takaki 2015.

**Not found.** A source for ICU creatinine sampling times. A source for hour-scale within-person creatinine variation in ICU. Prior work that estimates baseline creatinine kinetically from a post-event series; I found none in two searches, which does not show there is none. Kinetic eGFR (Chen 2013, PMID 23704286, not read) runs in the opposite direction: it assumes the baseline.

**Not tested.** Two-compartment kinetics, secretion changes, a parametric-ramp estimator, a fully Bayesian kinetic model with priors on k, and real data.
