# Results: new multiplicity and unseen-reference maths

- **Maths:** `NEW_MATHS.md`. **Pre-registration:** `PREREG_NEWMATHS.md`,
  written before any of these numbers existed.
- **Code:** `experiments/new_maths/` (`run_llmdrift.py`, `sim_study.py`, `llmdrift_data.py`, `check_*.py`); core maths in `src/krisps/verdict.py`.
  **Raw output:** `experiments/new_maths/llmdrift_results.json`, `sim_results.json`.
- **Data:** LLMDrift, re-downloaded from GitHub on 2026-12-12, scored with the
  pre-registered scorers. α = 0.10, τ = 0.02, K = 8 tasks per family.

## The short version

| Weak claim | Improved? | Number |
|---|---|---|
| W1: too many "can't tell" | **Partly.** New procedure decides more, inside the same 10% family limit | +3.9 points, in both truth modes (62.8% → 66.7% half-split; 72.9% → 76.8% bootstrap) |
| W1, the rest | **Explained, not fixed.** Most remaining "can't tell" is an information limit | 66% of the undecided cases sit on units no valid method could decide even half the time |
| W2: 2% error vs 10% limit | **Explained.** Not Bonferroni slack. Theorem N1 predicts the observed error from the gaps | predicted 0.54%, observed 0.43% (MC SE 0.12%) |
| W4: never tested an unseen reference | **Partly.** Guaranteed verdicts against an old record, never re-run | error 0.5% (upper 1.8%), but decides 36.8% vs 68.8% when the old version is re-run |
| W3: proofs not externally reviewed | **No.** Still self-reviewed. The last open subcase of Lemma N3 was proven afterwards (2026-12-12) | |
| W5: point estimates don't beat averages | **No.** Not touched; stays a non-claim | |

**My reproduction differs from the levels study.** The original analysis code
isn't in the LLMDrift repo, so I rewrote the scorers. Under them, Bonferroni
decides 62.8% (not 57.6%) with 0.5% error (not 2.0%) in the half-split mode.
All methods below are compared on the same scores, so the comparisons hold.
The absolute levels are not the same as the earlier study's.

## Pre-registered outcomes

| Hypothesis | Result | Outcome |
|---|---|---|
| H-N1: Theorem N1 predicts the Bonferroni family error | bootstrap: predicted 0.54%, observed 0.43%, within 1 MC SE. Half-split: predicted 0.57%, observed 0.50% | **Pass** |
| H-N2a: CTS decides more than Bonferroni | half-split 66.7% vs 62.8%; bootstrap 76.8% vs 72.9% | **Pass** |
| H-N2b: CTS family error, Wilson upper ≤ 10% | 1.18%, upper 1.56% | **Pass** |
| H-N2c: CTS ≤ 10% + 3 SE in every simulation cell | 44 of 44 cells; max 0.0904 | **Pass** |
| H-N3: false verdict rate ≤ 10% | bootstrap FVR 0.77% (upper 0.86%); simulation: all 44 cells | **Pass** |
| H-N4: ≥ half of undecided cases are on units with ceiling < 0.5 | 66.2% | **Pass** |
| H-N5: plain Holm breaks 10% + 3 SE in the K = 8 simulation | max 0.1020 against a bar of 0.1020; no cell over | **Fail** (see below) |
| H-N6: unseen Route 3 reference, Wilson upper ≤ 10% | 0.5%, upper 1.8% | **Pass** |

## All methods on LLMDrift

| Method | Error target | Decided (half-split) | Decided (bootstrap) | Family error (bootstrap) | False verdict rate (bootstrap) |
|---|---|---|---|---|---|
| Bonferroni (current) | family ≤ 10% | 62.8% | 72.9% | 0.43% | 0.07% |
| Šidák (Cor. N1a) | family ≤ 10% | 63.0% | 72.9% | 0.47% | 0.08% |
| **CTS (Thm N3, new)** | family ≤ 10% | **66.7%** | **76.8%** | 1.18% | 0.18% |
| **FVR step-up (Thm N4, new)** | wrong share ≤ 10% | **75.1%** | **82.2%** | 5.5% | 0.77% |
| Plain Holm (invalid) | none guaranteed | 69.0% | 78.9% | 2.9% | 0.39% |
| Per-unit 10% (no multiplicity) | each unit ≤ 10% | 76.4% | 83.2% | 6.2% | 0.87% |

**Where CTS gains (bootstrap mode):** GPT-4 USMLE 57% → 77%; GPT-3.5
SENSITIVEQ 15% → 32%; GPT-3.5 LeetCode 88% → 95%; GPT-4 ARC 3% → 11%; GPT-3.5
ARC 9% → 15%. The clear tasks (PRIME, happy numbers, HotpotQA, GPT-4
OpinionQA) free their budget for these.

## What the numbers mean

**1. The 2% (here 0.5%) is not waste a valid method can reclaim.**
- Theorem N1 says the family error equals `1 − ∏(1 − e_k(G_k))`, and reaches
  10% only when every gap sits exactly on ±τ.
- Plugging in the full-data gaps predicts 0.54%. Observed: 0.43%.
- Almost all of it comes from GPT-3.5 (predicted 1.1%), whose ARC, USMLE and
  SensitiveQ gaps sit near τ. GPT-4's predicted error is about 10⁻⁸.
- So a low observed error does not mean the guarantee is loose. It means most
  LLMDrift changes are large. Any procedure that keeps a worst-case 10%
  promise will look this conservative on data like this.

**2. Cleverer multiplicity control buys a few points, not tens.**
- CTS (+3.9 points) is the gain available while keeping a family-wise
  guarantee.
- The ceiling (Theorem N5b) at the most generous per-unit level that a 10%
  family limit allows is **85.7%** in bootstrap mode, **81.8%** in half-split
  mode. No valid family-wise method can beat that on these items.
- Bonferroni is already close to the ceiling at its own per-unit level: 72.9%
  against 73.8% (bootstrap), 62.8% against 64.5% (half-split).
- The stubborn cases are GPT-3.5 USMLE (ceiling 21%), GPT-4 ARC (29%) and
  GPT-3.5 ARC (50%). Their gaps sit within about one standard error of τ.
  Only more items or a wider τ can resolve them.

**3. A looser error target buys more.** The FVR step-up decides 75.1%
(half-split) and 82.2% (bootstrap), with a measured wrong-verdict share of
0.77%. The promise is different: "at most 10% of issued verdicts wrong, on
average" instead of "at most a 10% chance of any wrong verdict". That is a
product choice for you.

**4. "No change" needs many items (Prop. N5a).** It can only be declared when
`n > (z · sd(d)/τ)²`. With LLMDrift's paired SDs (0.16 to 0.79) and Bonferroni
`z = 2.24`, that is about 330 items for GPT-3.5 OpinionQA, over 700 for every other
unit, and over 1,100 for 13 of the 16. Only GPT-3.5 OpinionQA has enough
items (1,506 against about 330 needed), and it is the one unit Krisps
declares "no change".

**5. Unseen reference.** With the old version seen only as a recorded score on
other items (never re-run), Krisps still keeps its error guarantee (0.5%
family error, upper 1.8%). It decides about half as often: 36.8% against 68.8%
with both versions observed on the same items. Most of the loss is pairing:
the record carries the old version's own sampling error, and the items are no
longer shared. This is the price RSR Prop. 8(b) predicts for a baseline you
can't re-measure.

## The failed hypothesis (H-N5)

Plain Holm's largest family error in the K = 8 simulation was 0.1020, exactly
at the pre-set bar of 10% + 3 SE, not above it. So the pre-registered test
fails. The earlier check with 2 million draws per cell (K = 2, τ/σ = 4) did
show the breach: 0.1025 with MC SE 0.0002. That check was run before the
pre-registration and is disclosed there. Plain Holm's excess is real but small
(order α²), and the K = 8 design with 200,000 draws was too weak to show it.
CTS needs no such caveat. Its largest error in any cell was 0.0904.

## Caveats

- **Plug-in σ̂.** All guarantees are CLT-level on real data, as in earlier
  Krisps work.
- **Theorem N3 rests on Lemma N3.** When this was written, one in-band
  subcase was only checked on a grid. It was proven later the same day (NEW_MATHS.md §4).
- **Truth.** Half-split truth is noisy (as in the levels study). Bootstrap
  truth is exact for the resampling world, which treats the observed items as
  the population.
- **The ceiling uses estimated gaps,** so it is itself an estimate.
- **Route 2 (cohort) recovery is still untested on real data.** The Epoch and
  Hugging Face hosts are blocked in this session.
  *Update 2026-12-12:* it has since been tested in study 11. Errors stayed low, but only 1.2% of checks were
  decided ([RESULTS_STUDY11.md](studies/RESULTS_STUDY11.md)).

## Decision

Nelson chose on 2026-12-12 to keep the strict family-wise promise, with CTS
as the default procedure. The FVR step-up is documented but not the default.
