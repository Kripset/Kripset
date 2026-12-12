# Results: 1% / 5% / 10% comparison (pre-registered in PREREG_LEVELS.md)

## Data and settings

- **GPT data:** LLMDrift, with two version changes:
  - GPT-4, 0314 → 0613;
  - GPT-3.5, 0301 → 0613.
- **Tasks:** 8.
- **Splits:** 200 random half-splits. One half produces the verdict and the
  other half is the truth.
- **Tolerance:** τ = 0.02.
- **Error control:** Bonferroni across tasks, so each unit is tested at α/8.

## Direct test with paired errors (the spec v2.1 procedure)

| Family-wise level | Decided | Observed family error | 95% upper bound | Limit | Valid? |
|---|---|---|---|---|---|
| 1% | 48.3% | 0.0% | 0.95% | 1% | yes |
| 5% | 53.8% | 0.75% | 2.2% | 5% | yes |
| **10%** | **57.6%** | **2.0%** | **3.9%** | **10%** | **yes** |

## All methods

Full table: `levels_llmdrift.csv`.

- Every method is valid at every level.
- At each level, the direct test with paired errors decides the most cases.
- The unpaired interval rule decides the fewest: 45.7%, 49.4% and 51.9% at
  1%, 5% and 10%.

## Pre-registered decision

1. Every level passes the validity check.
2. The level with the highest decided share is **10%**.

So 10% holds up best by the pre-registered rule.

## Robustness

- **Per-task maximum error:** at most 0.75% at every level.
- **Per-task minimum decided share:** about 0. ARC is undecided at every
  level, because its true gap sits too close to τ for the number of items
  available.
- **Error gap:** at 10%, observed family error is 2.0% against a 10% limit.
  The procedure is conservative. The likely reasons are:
  - the Bonferroni split across tasks;
  - true gaps that are mostly far from τ.

## Epoch Benchmarking Hub (decided share only)

Epoch's per-item logs are behind a human-verification wall, so there is no
held-out truth and no error rate. As pre-registered, only the decided share
is reported.

- **Units:** 266, from 70 version pairs in 44 model groups.
- **Bonferroni:** across each pair's shared benchmarks.

| Level | Direct test | Interval rule |
|---|---|---|
| 1% | 23.7% | 21.4% |
| 5% | 31.6% | 27.8% |
| 10% | 38.0% | 32.0% |

**Caveats:**
- The metadata dates are tied within groups, so release order (and
  therefore direction) cannot be established. Only the decided share is
  meaningful.
- The update-versus-configuration label is uninformative for the same
  reason.
- No verdict on Epoch is "continuous". The median σ is 0.044, which is too
  wide to show a change smaller than τ = 0.02.
