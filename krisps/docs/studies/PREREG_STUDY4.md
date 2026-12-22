# Study 4 pre-registration: preserved capability structure in real AI updates

**Written:** 2026-12-12, before any change vector was computed or inspected.

**Source:** this study tests RSR paper §4 (Prop. 5; HC1–HC2; predictions
PR1–PR3) in the static Krisps form (A′ = −I), where each alteration is a
capability-change vector.

## Data

- **Primary data:** Open LLM Leaderboard v2, `olb_pairs.csv`.
  - 550 base→fine-tune pairs.
  - The change vector is `δ = post − pre` over six benchmarks: IFEval, BBH,
    MATH Lvl 5, GPQA, MUSR and MMLU-Pro. All are normalised scores on a
    0–100 scale.
  - **Groups:** base model, used for all splitting.
- **Whitening.** Each coordinate is divided by its noise standard
  deviation, `sqrt(SE_pre² + SE_post²)`, where
  `SE = 100·sqrt(a(1−a)/n)/(1−c)`.
  - `a` is the raw accuracy recovered from the normalised score.
  - The values of `(n, c)` are fixed in advance:

    | Benchmark | n | c |
    |---|---|---|
    | IFEval | 541 | 0 |
    | BBH | 6511 | 0.25 |
    | MATH Lvl 5 | 1324 | 0 |
    | GPQA | 1192 | 0.25 |
    | MUSR | 756 | 0.30 |
    | MMLU-Pro | 12032 | 0.10 |

  - These are approximations. Sensitivity analysis: repeat the analysis with
    every noise standard deviation multiplied by 0.5 and by 2.
  - After whitening, pure evaluation noise has covariance close to I.
- **Secondary data:** Epoch. This runs only if at least 30 version pairs
  share the same set of at least 4 Epoch-run benchmarks. Otherwise it is
  skipped, and the skip is reported.

## Predictions and pass rules

- **PR1 (low rank).**
  - Let `S = (1/n) Σ δ_w δ_wᵀ` be the uncentred second moment, matching the
    paper's left null space of the stacked alterations.
  - `k̂` is the number of eigenvalues of S at or below the Marchenko–Pastur
    pure-noise edge `(1 + sqrt(p/n))²`.
  - **Pass if:**
    - `k̂ ≥ 1`; **and**
    - `k̂` takes the same value in at least 80% of 200 bootstrap resamples
      of base-model clusters.
- **PR2 (holds on held-out updates).**
  - Base models are split at random: 60% train, 40% test, over 100 splits.
  - L̂ is the eigenvectors of the train S for its k̂ smallest eigenvalues
    (k̂ taken from the train data).
  - **PR2a (structure).** The test-set energy share `Σ‖L̂ᵀδ_w‖² / Σ‖δ_w‖²`
    is compared with `k̂/p`, which is what a random k̂-dimensional subspace
    would capture.
    - Pass if the median over splits is below `k̂/p` **and** the 90th
      percentile is below `k̂/p`.
  - **PR2b (noise-level, the strong form).** On test units, check the share
    with `‖L̂ᵀδ_w‖² ≤ χ²_{k̂, 0.90}`.
    - Pass if the median share over splits is at least 0.85.
    - The 0.05 slack allows for the approximate noise model.
- **PR3 (transfer).**
  - Split base models into Qwen-family bases versus all others.
  - Fit L̂ on each part, using the pooled k̂.
  - The largest principal angle between the two subspaces is compared with
    the angles between 10,000 pairs of random k̂-dimensional subspaces of
    ℝ⁶.
  - **Pass if** the observed angle is below the 5th percentile of the random
    angles.

## Novelty detector

- **Method.**
  - In each PR2 split, the train part is split further into a fitting half
    and a calibration half.
  - The score is `‖L̂ᵀδ_w‖²`.
  - The threshold is the conformal `(1−α)` quantile of the calibration
    scores, with α = 0.05.
  - A test update is flagged if its score is above the threshold.
- **Reported:**
  - the false-alarm rate on test units, which should be at most about α by
    exchangeability (a sanity check, not a discovery);
  - the flag rate by the leaderboard's "Type" column. This part is
    **descriptive only**;
  - the five most-flagged updates, with their change vectors.

## What failure means

- **PR1 fails:** rival R0. AI updates have no preserved capability
  structure at this resolution.
- **PR2 fails:** structure exists in the sample but does not generalise.
- **PR3 fails:** the structure is family-specific (rival R1).

Every outcome is reported. Nothing is re-tuned after the data are seen.
