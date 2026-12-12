# RSR across three diseases: what the simulations support after review

This report brings together three pre-registered simulation rounds:
- v3 and v4: acute kidney injury (AKI);
- v5: diabetes and prostate cancer.

It folds in the independent review of v5 (review/REVIEW_v5.md). Where the review and my first draft disagreed, I checked the code. The review was right on every material point, and this version follows it.

The question each time was whether a route recovers this person's healthy or pre-disease value more accurately than the best population reference. That reference is Kreg, a regression fitted in healthy people. The win rule is the one frozen in v3:
- the median error ratio is below 1;
- the Holm-adjusted one-sided Wilcoxon p is below 0.05;
- the lower 95% bootstrap bound of the share of people closer than Kreg is above 50%.

Everything here is simulation. The open real-data sources (PhysioNet demos, NHANES) were refused by the network proxy throughout.

![Pre-registered outcomes by route and disease](cross_disease_routes.png)

**Figure.** Each point is a route's median relative error divided by Kreg's, on a log scale. Filled circles: the pre-registered claim held. Open circles: it failed. The square is a secondary, descriptive result.

Reviewer caveats:
- `*` Holds only at 0.5% CV. Current carbamylated haemoglobin assays run at about 11%, where the ratio is 6.10. The target is pre-event urea, from a different simulator round.
- `†` Holds only under a proportional HbA1c calibration, with a glucose sensor that starts while glucose still equals the target. Under the ADAG calibration it ties.
- `‡` The cohort is labelled with the counterfactual benign PSA, which no real cohort records.
- `§` Does not replicate on fresh seeds.

## Frozen results and how they stand after review

| Disease | Route | Route vs Kreg error | Ratio | Frozen verdict | After review |
|---|---|---|---|---|---|
| AKI | R1, creatinine + cystatin C | 0.690 vs 0.101 | 6.68 | Fails | Fails |
| AKI | R1, carbamylated Hb at 0.5% CV | 0.096 vs 0.169 | 0.56 | Holds | Would win only if a 0.5% assay existed; today's 11% CV gives 6.10 |
| AKI | R2, matched cohort | 0.090 vs 0.101 | 0.89 | Holds | Holds (not re-reviewed this round) |
| AKI | R3, one old value | 0.045 vs 0.101 | 0.43 | Holds | Holds; strongest result in the series (not re-reviewed this round) |
| Steroid hyperglycaemia | R1, serial HbA1c (F4) | 0.047 vs 0.068 | 0.66 | Holds | Not robust: ties under the ADAG calibration (0.067 vs 0.068) and under a narrower population spread |
| Type 2 diabetes | R1, serial HbA1c (F5) | 0.534 vs 0.066 | 8.09 | Fails | Fixed by construction; a consistency check, not a test |
| Type 2 diabetes | R2, matched cohort (secondary) | 0.056 vs 0.066 | 0.85 | Not tested | Descriptive only |
| Type 2 diabetes | R3, one old glucose (F6) | 0.062 vs 0.066 | 0.94 | Fails | Clear loss under a narrower spread (0.060 vs 0.048) |
| Prostate cancer | R1, two-source PSA fit (F1) | 0.600 vs 0.290 | 2.08 | Fails | Fails robustly, and with bounds that favoured it |
| Prostate cancer | R2, cohort (F2) | 0.177 vs 0.290 | 0.61 | Holds | Oracle result: the label is unobservable |
| Prostate cancer | R3, one old PSA (F3) | 0.260 vs 0.290 | 0.89 | Holds | A tie: 51.1% [49.6, 52.7] on fresh seeds; a loss at density spread 0.30 |

The reviewer reproduced F1 to F6 exactly from the stored outputs, and freeze integrity passes. The changes come from code and modelling flaws, plus sensitivity runs on fresh seeds (996000 to 996909).

## The flaws the review found, and what they change

**1. The steroid scenario leaks the target.** In run_v5.py (lines 91 to 94 and 113), the glucose sensor trace starts at the steroid start. At that instant glucose still equals the pre-onset value. One sensor reading there estimates x0 with median error 0.020, against 0.044 for the HbA1c method. If a sensor is in place before glucose rises, the target is simply measured, and Route 1 has nothing to add. The fair version starts the trace after the rise. I have not rerun it.

**2. The HbA1c calibration is too steep.** v5lib.py line 59 makes HbA1c proportional to glucose with no intercept, a slope of 1.04 % per mmol/L. The ADAG relation has a slope of 0.627 and an intercept of 1.627. Under the ADAG calibration the HbA1c response is about 1.66 times smaller relative to assay noise, and steroid Route 1 ties Kreg: 48.5% closer [47.0, 50.1].

**3. The wrong assay precision applies.** The 0.5% CV is within-run (Jaisson 2018). The draws fall on different days, so between-run precision applies, and it is normally worse. My own 1% CV variant already lost (0.082 vs 0.068).

**4. F5 cannot be a test.** Every simulated type 2 onset is at least 1095 days before diagnosis, and red-cell lifespan is capped at 200 days. So the pre-onset share (1 − T/L)² is exactly zero for everyone. The negative result is true, but by construction.

**5. Prostate Route 2 is an oracle.** The cohort regression is fitted to the true benign PSA of men with cancer, which is the counterfactual itself. It shows what a perfectly labelled cohort could do, not that one exists.

**6. The prostate breaker was mislabelled.** My "accelerating benign growth" breaker actually made benign PSA fall by 29% over six years. A properly convex, rising version still leaves F1 failing (0.575 vs 0.304).

**7. The intervals are too narrow.** Bootstrap intervals pool people across replicates and ignore clustering by replicate.

## What I would still claim

1. **Route 3 is the strongest route in acute disease.** In AKI one old value gave 0.43, 73% closer. More generally, Route 3 beats the population reference when the record predates onset and within-person variation is smaller than between-person variation. In slow diseases the record is often contaminated. Route 3 then ties (prostate cancer) or loses (type 2 diabetes).
2. **Route 2 works given a cohort labelled with the target, from the same population.** That held in AKI and descriptively in type 2 diabetes, where pre-onset glucose is obtainable in principle from long cohorts. For prostate cancer no such cohort exists.
3. **Theorem M* gives a sharp necessary condition for Route 1.** The marker's memory must still hold pre-onset blood. In long-standing type 2 diabetes it does not, and Route 1 must fail. This works as a statement of where the method cannot apply. It is not an empirical confirmation.
4. **Route 1 fails for prostate cancer from serial PSA.** The reason is information, not identification. The model is identified (Jacobian rank 4), but the Cramér-Rao SD of log benign PSA is 42 at a 4-year doubling time. Seven annual values carry almost no information about the benign component.

## What I would drop

- The sentence "the routes win where the theorems predict and fail where they predict, across three diseases". Two of the six outcomes were fixed in advance (F5 by construction, F1 by the conditioning analysis). The predictions were not blind. F3 does not replicate, and F4 depends on the calibration. The AKI results also come from earlier rounds with different simulators.
- Any claim that Route 1 beats the population reference in steroid hyperglycaemia. Under a standard calibration it ties, and it never beat Routes 2 or 3 in that scenario.
- Any claim that carbamylated haemoglobin makes Route 1 work in AKI today. It needs an assay about twenty times more precise than current methods.
- Any wording that implies validation in real patients.

## The honest position on the central claim

The strict claim is that the person's own post-onset data alone recover the healthy value better than the population. No simulation in v3 to v5 shows that robustly with any assay that exists today. Theorem M* states the condition under which it could, and both candidate markers (carbamylated haemoglobin, HbA1c) fall short in practice, either on assay precision or on calibration and timing. The routes that do beat the population reference use outside information: an old record (Route 3) or a labelled cohort (Route 2). I would frame the paper around that, with Route 1 as a defined condition and an open measurement problem, not a demonstrated result.

## What would move this forward

- **Rerun the steroid scenario fairly:**
  - start the sensor trace after the glucose rise;
  - use the ADAG calibration;
  - use a between-run HbA1c CV taken from a published precision study.

  If Route 1 still ties, the diabetes example becomes a negative one.
- **Allow physionet.org and wwwn.cdc.gov** under assistant.ai Settings, Capabilities. I could then calibrate Route 3 in AKI on real repeat creatinine, which is where the strongest result sits.
- **Fix the statistics:** replicate-clustered bootstrap intervals for every claim.

## Limits

- **Assumed parameters:**
  - benign PSA drift;
  - tumour PSA at diagnosis;
  - glucose rise shapes;
  - HbA1c gain variation;
  - the 6% within-person CV for an old glucose value.
- **Sources read in abstract only** (not read in full):
  - Carobene 2018 (PSA within-subject CV);
  - Choo 2004 (PSA doubling times);
  - Pearson and Carter 1994;
  - Fong 2013;
  - Weykamp 2011;
  - Tabák 2009.

  Read in full: Lindholz 2026, Jaisson 2018, Zhang 2018, and the Gonzalez-Gonzalez 2013 passage.
- **Failure rates.** Route 1 fits failed in 2.8% of the steroid main run, 10.9% at 1% CV and 13.7% in type 2 diabetes. Failures were replaced by the value at diagnosis.
- **Where the v5 exploration ran:** notebook cell 234 of results/notebook.ipynb (N 150, NREF 600, seed shift +9,000,000).

## Files

- PREREG_v5.md and FREEZE_v5.txt (frozen 2026-12-05T15:06:20Z).
- THEOREMS_v5.md and maths_checks.json.
- v5lib.py, run_v5.py and analyse_v5.py.
- out/*.json and results_v5.json.
- explore_v5.json.
- review/ (REVIEW_v5.md and the reviewer's scripts and outputs).
- cross_disease_routes.png.
