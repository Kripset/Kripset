# Results: Cohort-Anchored Flip Test (CAFT), v1 and v2

Run 2026-12-12. Pre-registrations (SHA-256 at time of writing, before the runs they govern):
- PREREG_DETECTOR.md `ea6a2636a4a8f0423667ec46e87c4f734809366eacdab68a3572d030ec2df294`
- PREREG_DETECTOR_v2.md `aeab3bc3d14044d728fbd3febbe87b4f51419279317c1a0b99e22169b29e1e5a`

No deviations from either pre-registration, except one design error in v1 that is reported, not fixed (§1).

## Short version

- **What works:** on fresh multiple-choice data (HELM MMLU, 52 subjects never used before, 12 held-out
  upgrade pairs from Research, Google, Qwen, AI21 and DeepSeek), CAFT-2 caught a random answer-parsing
  break hidden inside a real upgrade **27% of the time when it hit 5% of items and 91% at 10%**, with
  **0 of 48** false alarms on real upgrades. Accuracy change, McNemar, Page-Hinkley, CUSUM and change-point
  tests, held to the same false-alarm rate, caught **0%** at both sizes. Prior-art person fit caught 0% at 5%
  and 5–14% at 10%.
- **What doesn't:** contamination-style gains (leak) were detectable on HELM Lite training labs but not on
  MMLU (0.3% at 5%, 3.4% at 10%; there, plain change detectors did better). Same-accuracy model swaps were
  not detected by anything that uses only right/wrong bits. The pre-registered v1 failed most of its tests.
- **One-line claim the evidence supports:** *On multiple-choice benchmarks, CAFT-2 flags a scoring break
  hidden inside a real model upgrade, which accuracy-change and change-point tests cannot see at a 5%
  false-alarm rate on real upgrades, and in all 266 alarms it named the artefact type correctly.*

## 1. v1 (pre-registered), HELM Lite, held-out labs

107 calibration units (training labs), 114 test units (held-out labs × 6 benchmark groups). δ = share of items
the injected artefact touches. Power at a calibrated 5% false-alarm rate.

| | CAFT v1 | |Δacc| | McNemar | Page-H. | CUSUM | Change-pt | lz(B) | Δlz |
|---|---|---|---|---|---|---|---|---|
| False alarms on real upgrades | 4/114 | 7/114 | 10/114 | 8/114 | 8/114 | 10/114 | 6/114 | 6/114 |
| Break δ=0.05 | 3% | 5% | 6% | 6% | 7% | 6% | 13% | 12% |
| Break δ=0.10 | 6% | 4% | 6% | 4% | 4% | 7% | 44% | 49% |
| Leak δ=0.05 | 4% | 7% | 9% | 7% | 7% | 11% | 14% | 13% |
| Leak δ=0.10 | 6% | 11% | 11% | 10% | 10% | 15% | 28% | 24% |
| Swap (112 units) | 5% | 4% | 7% | 5% | 5% | 7% | 4% | 7% |

| Hypothesis | Result |
|---|---|
| H-D1 validity (FA ≤ 5% + margin) | **pass**: 3.5% [1.4, 8.7] |
| H-D2 beat change detectors by 20 pts | **fail** |
| H-D3 beat prior-art person fit by 10 pts | **fail** (person fit was better) |
| H-D4 swap ≥ 50% | **fail** (5%) |
| H-D5 held-out groups | **fail**, and could not have passed: with 54 calibration units the smallest conformal p is 1/55, and 3 × 1/55 > 0.05. Design error, kept as is. |
| H-D6 attribution ≥ 80% | **fail** (mixed) |

Why v1 failed: Bonferroni across three components, a swap component that carried no signal, and genuine HELM
Lite upgrades that are themselves messy. Among the 4 real upgrades v1 flagged is jamba-instruct on LegalBench,
where accuracy is exactly 0.0, almost certainly a real format failure in the published run (exploratory, not checked
against HELM's change logs).

## 2. Brute-force search (exploratory, training labs only)

14 candidate statistics, leave-one-lab-out over the 6 training labs (no test-lab data touched). At a 5% false-alarm rate:

| Statistic | Break 5% / 10% | Leak 5% / 10% | Swap |
|---|---|---|---|
| C1 conditional break score (NEW) | 17% / 35% | 4% / 5% | 3% |
| C7 loss-difficulty slope (NEW) | 18% / 41% | 8% / 8% | 4% |
| C4 leak score, Rasch (NEW form) | 6% / 13% | 48% / 70% | 9% |
| C2 conditional leak score (NEW) | 5% / 5% | 37% / 51% | 8% |
| −κ persistence (v1 swap) | 9% / 23% | 12% / 17% | 11% |
| −residual correlation | 3% / 2% | 3% / 2% | 5% |
| lz(B), prior art | 8% / 28% | 8% / 19% | 6% |
| |Δacc| | 3% / 4% | 9% / 14% | 5% |

Six combined rules were then compared; the frozen v2 (break = C1 + C7, leak = C4 + C2, Bonferroni over 2)
scored break 10% / 21%, leak 33% / 54% in this search.

## 3. v2 (pre-registered), fresh data: HELM MMLU, 52 unseen subjects

60 calibration units (15 training-lab pairs × 4 subject blocks), 48 test units (12 held-out pairs × 4 blocks),
median 3,224 items per unit, median real accuracy change 3.4 points. 20 seeds per injection.

| | CAFT-2 | |Δacc| | McNemar | Page-H. | CUSUM | Change-pt | lz(B) | Δlz |
|---|---|---|---|---|---|---|---|---|
| False alarms on real upgrades | **0/48** | 0/48 | 0/48 | 0/48 | 0/48 | 1/48 | 0/48 | 0/48 |
| Break δ=0.02 | 2.9% | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Break δ=0.05 | **27.4%** [24.7, 30.3] | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Break δ=0.10 | **90.5%** [88.5, 92.2] | 0 | 0 | 0 | 0 | 0 | 5.4% | 14.2% |
| Leak δ=0.05 | 0.3% | 6.2% | 9.1% | 3.9% | 3.4% | 12.5% | 0 | 0 |
| Leak δ=0.10 | 3.4% | 25.0% | 28.6% | 16.4% | 16.4% | 47.9% | 0 | 0 |
| Swap (48 units) | 0 | 0 | 0 | 0 | 0 | 2.1% | 0 | 0 |

| Hypothesis | Result |
|---|---|
| H2-1 validity | **pass**: 0/48, Wilson 95% [0, 7.4%]. Blocks of one pair are not independent; effective n ≈ 12 pairs. |
| H2-2 leak ≥ 30% and ≥ 2× change detectors | **fail** (0.3%) |
| H2-3 break at 10% ≥ 20% and ≥ best change detector + 10 | **pass** (90.5% vs 0%) |
| H2-4 beat person fit by 5 pts on break ∪ leak at 5% | **pass** (13.9% vs 0%) |
| H2-5 attribution ≥ 80% | **pass** (266/266 alarms named the right type) |

## 4. What this means for Krisps

- CAFT-2 belongs in front of the verdict layer as a **guard**, not as a verdict: before Krisps issues
  "worse/better/no change" on a capability, CAFT-2 asks whether the flips look like a capability change at all.
  When it fires, the right output is "pipeline-suspect" for that capability, not a verdict.
- The guard's false-alarm promise is the conformal one (Thm D4) and it rests on test upgrades resembling the
  calibration upgrades. It held on held-out labs here. It has not been tested on 2026 models.
- Breaks are the artefact it sees. It does not see leaks reliably and does not see swaps; Krisps should say so
  rather than imply full artefact coverage.
- Leak behaved oppositely on the two datasets, and I don't have a tested explanation. One guess (not checked):
  on MMLU, real upgrades already gain disproportionately on cohort-hard items, so a random leak looks like an
  ordinary upgrade.

## 5. Threat to the Krisps headline found during the literature check

DISCERN (arXiv 2609.17560, updated 2026-12-11) gives anytime-valid SAFE/REGRESSION verdicts on 109 real LLM
updates using public per-question records, very likely the same HELM data. Together with Xu & Wu (2608.17719),
this makes "verdict on an upgrade" crowded. A guard that says *when not to trust* such verdicts (CAFT-2) is a
cleaner point of difference than the verdict itself.

## Files

- code/caft.py : detector and baselines; code/run_caft.py : v1; code/explore_candidates.py : search;
  code/run_caft2.py : v2; code/helm_dl.py, helm_parse.py, helm_mmlu_dl.py : data download.
- caft_results.json, explore.json, explore_features.csv, caft2_results.json : raw outputs.
- Data not copied (regenerable): helm_items.csv.gz (477,219 rows), helm_mmlu_items.csv.gz (1,082,240 rows).
