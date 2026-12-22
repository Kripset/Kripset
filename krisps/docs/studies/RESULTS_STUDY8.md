# Study 8 results: rescuing preserved structure at subtask resolution

> **Corrected 2026-12-12.** The first version had three errors. The test numbers are unchanged, and a
> full re-run reproduced them.
> 1. It said 79 base models. The correct number is **76**.
> 2. It said the structure survives removing insensitive subtasks. The pre-registered control (H8.4)
>    needed H8.1 **and** H8.2 to pass on the remaining subtasks. H8.2 failed, so **the control was not passed**
>    and benchmark coarseness is not ruled out.
> 3. It said GPQA and MUSR cannot separate even strong models, so "no change" means nothing. That
>    spread was measured only among bases already selected as strong, which shrinks it by design.
>    Across all bases it is 2.5 for GPQA, still below 3. What the data show directly is that
>    fine-tunes of strong bases **do** move both benchmarks (1.9 and 2.8 times noise), so Study 4's
>    "preserved plane" does not hold there.

**Pre-registration:** `PREREG_STUDY8.md`, written before any change vector
was computed.
**Code:** `run_study8.py` (confirmatory) and `explore8.py` (exploratory).
**Raw output:** `study8_results.json`.

**Data**
- 511 real base→fine-tune pairs from 76 base models, after the
  pre-registered exclusions.
- 37 subtask accuracies per model, taken from the Open LLM Leaderboard
  per-model results files.

## Verdict in one line

The rescue **partly works**:
- **Real:** fine-tunes move capability mainly in 14 of 37 directions. The
  other 23 are strongly preserved. This holds on unseen base models
  and transfers between model families. The control for insensitive subtasks
  was **not** passed.
- **Not real:** preservation is *graded*, not exact.
- **Artefact:** the specific GPQA–MUSR plane from Study 4 does not hold for strong bases.

## Confirmatory results

| Test | Result | Pass rule | Outcome |
|---|---|---|---|
| H8.1 PR1, self-calibrated noise | k̂ = 23 preserved of 37; bootstrap within ±1 in 96% | k̂ ≥ 1 and ≥ 80% | **Pass** |
| H8.1, fixed noise scale (secondary) | k̂ = 21; 89.5% | same | Pass |
| H8.2 PR2b, held-out at noise level | median share 0.59 (10th–90th percentile: 0.47–0.74) | ≥ 0.85 | **Fail** |
| PR2a, held-out energy share vs a random subspace (reported) | 0.17× random | (no pass rule) | strong graded structure |
| H8.3 PR3, Qwen vs other bases | similarity 0.81 vs random 95th percentile 0.64 | > 0.64 | **Pass** |
| H8.4 informative subtasks only (31 of 37) | k̂ = 18; bootstrap 86.5%; PR2b 0.67 | H8.1 and H8.2 | H8.1 pass, **H8.2 fail** |
| H8.5 GPQA, strong bases | S_b = 1.87 (< 3) | | **Insensitive benchmark** |
| H8.5 MUSR, strong bases | S_b = 1.78 (< 3) | | **Insensitive benchmark** |

## What this means

**1. There is graded structure, but coarseness is not ruled out.**
- At six benchmarks (Study 4), every direction moved. At 37 subtasks, about
  60% of directions barely move.
- On base models never seen in fitting, the preserved directions carry
  **17% of the energy a random subspace of the same size would carry**.
- The structure is nearly the same for Qwen and non-Qwen families.
- With the 6 subtasks that cannot separate base models removed, H8.1 still
  passes but H8.2 fails, so the pre-registered control fails.
  These are the three shuffled-objects tasks, web of lies, causal
  judgement and murder mysteries.

**2. It is graded, not exact.**
- On held-out updates, the preserved directions move at a median of 1.21×
  the noise level per dimension. The 85th percentile is 1.96×, and the
  95th percentile 2.52×.
- The directions that move run at a median of 8.2× noise.
- The paper's strong form (PR2b: preserved directions stay at pure noise
  level) is rejected.
- Its graded form, `‖LᵀΔ‖ ≤ tρ` (RSR §4, level 1), is what the data show.

**3. The Study 4 GPQA–MUSR finding does not hold up.**
- Even among the 28 strongest base models, GPQA and MUSR cannot separate
  models beyond about 1.9× their own sampling noise.
- That spread is range-restricted (see the correction at the top).
- Where these benchmarks have room (strong bases), fine-tunes *do* move them
  beyond noise (V_f = 1.9 and 2.8).

## Exploratory (post hoc, for the next pre-registration only)

- **Bigger updates leak more into the preserved directions.** Spearman
  ρ = 0.47 between preserved-direction energy and moving-direction energy,
  on held-out units. This is exactly the shape of the paper's graded bound,
  where tolerance scales with the update norm ρ.
  - **Next confirmatory test:** a tolerance proportional to update size,
    with t fixed from this study.
- **By leaderboard type,** median leakage ratio:
  - pretrained-type entries: 0.75;
  - merges: 0.71;
  - chat and domain fine-tunes: about 1.2–1.3;
  - continued pretraining: 1.40;
  - "other": 2.64 (one unit, anecdotal).

## Implications for Krisps

1. **If a novelty detector is built, it should be graded.** None has been tested here.
   - Score: preserved-direction energy, either relative to update size or
     with a conformal threshold.
   - Its false-alarm control comes from conformal calibration, which does
     not need the exact form.
2. **Use subtask-resolution data whenever available.** At six aggregate
   benchmarks the structure is invisible.
3. **Krisps should refuse to read "no change" on GPQA and MUSR as
   preservation.**
   - Add a sensitivity check: the across-model spread must be at least 3
     standard errors.
   - It is a cheap, general guard against insensitive benchmarks, and it
     follows directly from H8.5.
4. **For the RSR paper:** the data fit low-rank, graded preservation (PR1 and PR3 pass), leave
   coarseness open (H8.4), and reject the strong noise-level form (PR2b fails).
