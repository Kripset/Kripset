# Study 8 pre-registration: rescuing preserved structure at subtask resolution

**Written:** 2026-12-12. Written after downloading and tabulating the raw
subtask scores of the 620 models, but **before any change vector
(fine-tune minus base) was computed**. The only things inspected so far are
the item counts and the list of subtasks.

**Why this study exists.** Study 4 failed PR1. With six coarse benchmarks,
every direction moved beyond noise (k̂ = 0). The exploratory analysis then
found two near-preserved directions spanning the GPQA–MUSR plane. That
finding had one unresolved confound: GPQA and MUSR are noisy and near
chance, so "preserved" could just mean "too insensitive to register change".
This study tries three new ideas to settle it. It invents no new equations:
every test uses RSR §4 (Prop. 4–5, PR1–PR3) or standard random-matrix
statistics.

## Data

- **Source:** the Open LLM Leaderboard per-model results files
  (`open-llm-leaderboard/results` on Hugging Face). The latest file was
  taken for each of the 620 models in the 550 Study 4 pairs (80 bases and
  540 fine-tunes).
- **Coordinates (p = 37 raw accuracies, on a 0–1 scale):**
  - 24 BBH subtasks;
  - the 7 MATH-hard subtasks;
  - the 3 MUSR subtasks;
  - GPQA extended only. Diamond and main are subsets of extended in the
    original dataset, so including them would duplicate items and
    correlate noise;
  - IFEval prompt-level strict accuracy;
  - MMLU-Pro (it has no subtasks in the file).
- **Item counts** are fixed from the files' standard errors (mode over 620
  models). Examples: BBH 250 (causal judgement 187, penguins 146, snarks
  178); MATH 307, 123, 132, 280, 154, 193, 135; MUSR 250, 256, 250; GPQA
  extended 546; IFEval 541; MMLU-Pro 12032.
- **Exclusions, fixed in advance:**
  - any model run on a limited subset (`limit` set). This removes one
    base, Mixtral-8x22B-v0.1, with its pairs;
  - any pair with a missing coordinate.
- **Whitening.** `z_j = δ_j / sqrt(v_j)`, with
  `v_j = 2·p̄_j(1−p̄_j)/n_j`.
  - `p̄_j` is the mean of the pre and post accuracies, clipped to
    `[0.5/n_j, 1 − 0.5/n_j]`.
  - This is the variance of a difference of two independent binomial
    proportions under "no change".
  - **Known bias:** base and fine-tune answer the same items, so the true
    noise of the difference is smaller. Fixed-scale tests would then be
    biased toward finding preserved directions. Idea 1 below removes this
    bias.

## Idea 1: self-calibrated noise (primary for PR1 and PR2b)

- `S = (1/n) Σ z_w z_wᵀ`, the uncentred second moment, as in Study 4.
- **Noise scale.** σ̂² is estimated as the median eigenvalue of S divided
  by the median of the Marchenko–Pastur law with ratio p/n. This is the
  standard Gavish–Donoho (2014) device for an unknown noise level.
- **Directions that move:** r̂ is the number of eigenvalues above
  `σ̂²(1 + sqrt(p/n))²`.
- **Preserved dimension:** `k̂ = p − r̂`.
- The fixed-scale version (σ² = 1, as in Study 4) is also reported, as
  secondary.

## Hypotheses and pass rules

**H8.1, PR1 (low rank).**
- **Pass if:**
  - `k̂ ≥ 1`; **and**
  - in 200 bootstrap resamples of base-model clusters, `k̂` stays within
    ±1 of the full-data value in at least 80% of resamples.
- **Rule change from Study 4, stated openly:** ±1 replaces exact equality,
  because p is now 37, not 6.

**H8.2, PR2b (noise level on held-out updates).**
- 100 random splits of base models, 60% train and 40% test.
- `k̂` and σ̂² are fitted on the train part. L̂ is the eigenvectors for the
  `k̂` smallest eigenvalues.
- **Pass if** the median over splits of the share of test units with
  `‖L̂ᵀz‖² / σ̂² ≤ χ²_{k̂, 0.90}` is at least 0.85.
- PR2a (energy share against `k̂/p`) is also reported.

**H8.3, PR3 (transfer).**
- L̂ is fitted separately on Qwen-family bases and on all other bases, using
  the pooled `k̂`.
- Similarity is the mean squared cosine of the principal angles. The
  largest angle is uninformative when k is large.
- **Pass if** the similarity exceeds the 95th percentile of 2,000 random
  pairs of `k̂`-dimensional subspaces of ℝᵖ.

**H8.4, Idea 2: informative-subtask control.**
- A subtask is *informative* if the across-base standard deviation of its
  base accuracy is at least 2 × its median binomial SE,
  `sqrt(a(1−a)/n)`, over bases.
- This uses base scores only, never change vectors.
- H8.1 and H8.2 are re-run on the informative subtasks only.
- **Reading:**
  - Structure is *not* explained by near-chance or insensitive subtasks
    **only if** H8.1 and H8.2 also pass here.
  - If they pass on all subtasks but fail here, the structure is a
    coarseness artefact.

**H8.5, Idea 3: sensitivity control for the Study 4 GPQA–MUSR prediction.**
- **Fixed from Study 4:** the plane is GPQA (here GPQA extended) and MUSR
  (here the three MUSR subtasks pooled, weighted by item count).
- **Headroom group:** pairs whose base is strictly above the across-base
  median on **both** GPQA-extended and pooled-MUSR raw accuracy.
- **Sensitivity.**
  - `S_b` is the across-base SD of raw accuracy, within headroom-group
    bases, divided by the median binomial SE.
  - The benchmark can separate models if `S_b ≥ 3`.
- **Fine-tune movement.** `V_f` is the mean of `z²` in the headroom group,
  using the Idea-1 σ̂² from the full data: `V_f = mean(z²)/σ̂²`.
  - Movement is at noise level if `V_f ≤ 1.5`.
- **Verdict, per benchmark (GPQA and MUSR):**
  - **Preserved capability** if `S_b ≥ 3` and `V_f ≤ 1.5`;
  - **Insensitive benchmark** if `S_b < 3`;
  - **Not preserved** if `S_b ≥ 3` and `V_f > 1.5`.
- **Benchmark comparison.** For contrast, `V_f` is also reported for the
  other subtasks, grouped by benchmark.

## What each outcome means

- **H8.1–H8.4 pass:** fine-tunes move capability in a low-dimensional
  subspace, and the rest is preserved. This would be the first real-data
  support for the RSR preserved space, and Krisps could ship a novelty
  detector on the preserved directions.
- **H8.1–H8.3 pass but H8.4 fails:** the apparent structure comes from
  benchmark coarseness.
- **H8.5 = preserved capability:** the Study 4 finding is real for strong
  models.
- **H8.5 = insensitive:** the Study 4 finding is an artefact of the
  benchmarks.

Every outcome is reported, and nothing is re-tuned after the data are seen.
Any further analysis is labelled exploratory.
