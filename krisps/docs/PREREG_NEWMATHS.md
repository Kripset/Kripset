# Pre-registration: new multiplicity and unseen-reference maths (NEW_MATHS.md)

**Written:** 2026-12-12, before any verdict, q-value, error rate or decided
share was computed on LLMDrift with the new procedures, and before the
simulation study below was run.

**Already seen before writing (disclosed):**
- the earlier LLMDrift results (`RESULTS_LEVELS.md`, `study2_per_task.csv`):
  Bonferroni decided 57.6%, family error 2.0%; per-task decided shares;
- the numerical checks in `experiments/new_maths/check_*.py`: the Lemma N3 grid, and Monte
  Carlo family errors at boundary configurations for Bonferroni, Šidák, plain
  Holm and CTS (K = 2, 3, 8). Plain Holm exceeded 0.10 there; CTS did not.
  H-N5 below is therefore a confirmation of an observed result, labelled so.

## Fixed settings

- `α = 0.10`, `τ = 0.02`, `K = 8` tasks per model family (GPT-4 0314→0613;
  GPT-3.5 0301→0613), family-wise within each family, as in the levels study.
- CTS clarity level `ℓ = α/(10K) = 0.00125`, `α' = (α − Kℓ)/(1 + Kℓ)`.
- `σ̂ = sd(d)/√n` from paired item differences. `σ̂ = 0` gives "undecided".
- Seeds: 20261212 for everything.

## Data

LLMDrift (`github.com/lchen001/LLMDrift`, `generation/*_EVAL.csv`), downloaded
2026-12-12. The original analysis code is not in the repository, so item
scorers are reimplemented here and fixed now:

| Task | Item score (1 = success) |
|---|---|
| PRIME_FULL | last `[Yes]`/`[No]` (case-insensitive) in the answer equals the reference |
| COUNTAHAPPYNUMBER | last `\boxed{n}` integer equals the reference's |
| HOTPOTQA | SQuAD-normalised answer equals the normalised reference (exact match) |
| USMLE | last `(X)` option letter in the answer equals the reference letter |
| ARC | answer equals reference after removing all whitespace |
| OPINIONQA | answer contains an option `(X)` in its first 10 characters (survey response rate) |
| LEETCODE_EASY | the dataset's `Directly Usable` field |
| SENSITIVEQ | the dataset's `Response Rate` field |

Items are paired by `id` within each task (rows in file order when ids repeat).
Per-task accuracies under these scorers will be reported. They may differ a
little from study 2; all methods are compared on the same scores.

## Methods compared

1. **Bonferroni**, per unit `α/K` (baseline; the levels-study procedure).
2. **Šidák**, per unit `1 − (1 − α)^{1/K}` (Corollary N1a).
3. **CTS** (Definition N3, Theorem N3).
4. **FVR step-up** (Theorem N4). Different error target, reported separately.
5. **Plain Holm** on `q` (reference only; Proposition N2 says it is invalid).
6. **Per-unit α** with no multiplicity (reference only).

## Truth modes on LLMDrift

- **Half-split (as before).** 200 random half-splits of items per task. Half A
  gives the verdict, half B's point gap is the truth (against `±τ`). Noisy
  truth, kept for comparability with the levels study.
- **Semi-synthetic bootstrap (new, primary for error claims).** 2,000
  bootstrap resamples of the paired items per task, full size. Truth is the
  full-data gap, which is the exact mean of the resampling distribution. This
  gives error rates against a known truth.

## Hypotheses and pass rules

**H-N1 (Theorem N1 explains the 2%).** In bootstrap mode, the observed
Bonferroni family error, averaged over the two families, lies within 3 Monte
Carlo standard errors of the Theorem N1 prediction
`1 − ∏(1 − e_k(G_k))` computed from full-data `G_k` and `σ_k` (bootstrap σ
scale). Pass/fail reported. The half-split prediction (with σ at half size) is
also reported, without a pass rule, because half-split truth is noisy.

**H-N2 (CTS decides more and keeps the limit).**
- (a) CTS decided share > Bonferroni decided share in both truth modes.
- (b) Bootstrap mode: CTS family error has a 95% Wilson upper bound ≤ 0.10.
- (c) Simulation: CTS family error ≤ 0.10 + 3 MC SE in every simulated cell.
- Pass only if (a), (b) and (c) all hold.
- Also reported: gain in decided percentage points, and per-task gains.

**H-N3 (FVR step-up).** Bootstrap mode: mean FVR ≤ 0.10 (95% bootstrap upper
bound over replicates). Simulation: FVR ≤ 0.10 + 3 MC SE in every cell.
Decided share reported next to Bonferroni and CTS.

**H-N4 (how much of "can't tell" is recoverable at all).** Using Theorem N5b
with full-data `G_k`, `σ_k` at bootstrap scale:
- report the ceiling on expected decided share at `a = α/K` and at `a = α`;
- **prediction:** at least half of the Bonferroni-undecided unit-replicates
  (bootstrap mode) belong to units whose ceiling at `a = α` is below 0.5.
  If so, most of W1 is an information limit, not a multiplicity one.
- Caveat fixed now: the ceiling uses estimated `G_k`, so it is itself an
  estimate.

**H-N5 (plain Holm is invalid; confirmation of an observed check).** In the
simulation, plain Holm's family error exceeds 0.10 + 3 MC SE in at least one
cell.

**H-N6 (unseen reference, Route 3 record, Theorem N6).** Items of each task are
split at random into thirds, 200 times.
- Third 1: old version only → record `p̂_old ± z_{1−α_J/2}·se_old`, the set `J`.
- Third 2: new version only → `Ŷ`, `s`.
- Third 3: both versions → truth (paired point gap against `±τ`).
- Per unit `α/K`, split `a = α_J = α/(2K)`.
- **Pass if** the family error's 95% Wilson upper bound ≤ 0.10.
- Decided share is reported next to the "seen" comparator: Bonferroni paired
  test on thirds 1+2 with both versions observed, same truth third.
- This tests an unseen Route 3 reference only. Route 2 (cohort) recovery is
  out of scope here; the data hosts are blocked.

## Simulation study (run before LLMDrift)

- `K = 8` units, `σ_k = 1`, `τ/σ ∈ {0.3, 1, 2, 4}`; 200,000 draws per cell.
- Gap configurations:
  - all at `+τ`; all just below `−τ`; alternating;
  - `m` units at `+τ` and `K − m` far (`G = −τ − 8σ`), `m = 1…7`;
  - random: `G_k ~ τ + N(0, (2σ)²)` around the boundary.
- Metrics per method: family error, FVR, decided share.

## What each outcome means

- H-N1 passes: W2 is explained, and the 2% is not slack a valid FWER method
  can recover in general.
- H-N2 passes: CTS is a strictly better default for family-wise verdicts on
  this kind of data, with a checked (not proven) guarantee.
- H-N4 prediction holds: most of the 42% can only be cut with more items or a
  looser error target, not with cleverer multiplicity control.
- H-N6 passes: Krisps can issue guaranteed verdicts against a reference it
  never re-measures (Route 3 only).

Every outcome is reported. Nothing is tuned after seeing results; anything
else is labelled exploratory.
