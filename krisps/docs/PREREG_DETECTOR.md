# Pre-registration: Cohort-Anchored Flip Test (CAFT), a NEW detector for Krisps

Written 2026-12-12, before any detector or baseline statistic was computed on the data.
Only data structure was inspected first (model names, releases, item counts per scenario,
whether instance ids repeat across releases). The SHA-256 of this file is recorded in
RESULTS_DETECTOR.md; any later change to it is listed there as a deviation.

## 1. What the detector is for

Krisps' headline is a verdict on a model upgrade (worse / better / no change / can't tell).
Every one of those verdicts assumes the before/after difference is a capability difference.
It isn't always. Three things move an upgrade's score without the model getting better or worse
at the task:

- **break**: the answer parser or scoring breaks on the new version's output format
  (real case: the Open LLM Leaderboard's MATH parser swap moved scores by +4.66 pts on average,
  arXiv 2612.11906);
- **leak**: the new version has seen some test items (contamination);
- **swap**: the endpoint now serves a different model with similar accuracy.

Existing change detectors (|Δacc|, McNemar, Page-Hinkley, CUSUM, ADWIN, change-point methods)
flag *that* something changed. They cannot say whether the change is a capability change.
CAFT asks a different question: **are the item-level flips between version A and version B
the flips a capability shift would produce, given how hard each item is for an independent
cohort of models?**

## 2. Prior work checked (so "novel" is bounded, not asserted)

Searched 2026-12-12 (web + paper index). Nearest work:

| Work | What it does | Difference from CAFT |
|---|---|---|
| Person-fit for contamination (OpenReview wjnwAzRGlw; ConStat, Dekoninck et al. 2024) | Flags a *single* model whose pattern misfits IRT | Unconditional; no reference version. Included as baseline B6. |
| DualEval (arXiv 2606.26429) | Joint model–item calibration; anomaly detection for contamination | Single-model anomaly, not version pairs |
| Cacioli 2026, RCI for LLM versions (arXiv 2604.27405) | Item-level reliable change; notes churn is difficulty-asymmetric | Describes churn; no artefact test, no error guarantee |
| Xu & Wu 2026 (arXiv 2608.17719) | Item-level regressions in API migrations, FDR control | Classifies items, does not separate artefact from capability |
| Sheng & Lu 2026 (arXiv 2608.13607) | Predicts sample-level regressions from confidence/KL | Needs logits; predicts flips, does not test their coherence |
| DISCERN (arXiv 2609.17560) | Anytime-valid SAFE/REGRESSION verdict on 109 real updates | Verdict on risk difference; no artefact test. **Directly relevant to the Krisps headline; flagged separately.** |
| Model substitution / equality testing (Cai et al. 2025, arXiv 2504.04715; MMD tests) | Detects swapped models from outputs | Needs output samples; CAFT uses only correctness bits + a cohort |

I found no prior test that conditions version B's item responses on version A's responses
and on cohort item difficulty, and reads artefacts off the residual. Claim scope: "new to the
best of a two-hour search", not "first ever".

## 3. NEW definitions (stated here so they can't drift after seeing results)

Data for one unit u = (version pair A→B, benchmark group g): binary correctness y_A,i, y_B,i on
the n items both versions answered.

**Def D1 (NEW, cohort difficulty).** Cohort = every HELM model not from A's or B's lab
(and not from the substitute's lab for swap units). Item difficulties b_i come from a Rasch
model fitted by joint maximum likelihood on the cohort × item matrix of group g
(items with < 10 cohort responses dropped; b centred to mean 0; θ, b clipped to [−8, 8]).

**Def D2 (NEW, cohort-anchored transition model M0).**
P(y_B,i = 1 | y_A,i, b_i) = σ(θ_B − b_i + κ(2y_A,i − 1)), with θ_B, κ fitted by maximum
likelihood (logistic regression with offset −b_i). κ is the persistence of A's item-level
successes beyond what difficulty explains. p̂_i are the fitted probabilities, clipped to [0.005, 0.995].

**Def D3 (NEW, directional conditional-fit scores).**
- T_break = Σ (p̂_i − y_B,i)/(1 − p̂_i) / √Σ p̂_i/(1 − p̂_i)
- T_leak  = Σ (y_B,i − p̂_i)/p̂_i / √Σ (1 − p̂_i)/p̂_i
- T_swap  = −κ̂

T_break and T_leak are the Rao score statistics for ρ = 0 in the mixtures
P = (1−ρ)p (break) and P = p + ρ(1−p) (leak). Proof in NEW_DETECTOR.md.

**Def D4 (CAFT decision).** Each component gets a split-conformal p-value against the calibration
set (training-lab genuine units): p_k = (1 + #{cal ≥ t_k}) / (n_cal + 1). CAFT alarms if
3 · min_k p_k ≤ α, α = 0.05. The argmin component is the attributed artefact type.
Guarantee claimed: P(false alarm) ≤ α, marginally, *if* the test unit is exchangeable with the
calibration units (split conformal + Bonferroni; standard, not new). Whether that assumption
holds across labs is exactly what H-D1 checks.

## 4. Data

HELM Lite public bucket (storage.googleapis.com/crfm-helm-public), releases v1.0.0–v1.13.0,
per-instance stats, test split, no perturbations. Groups: mmlu (5 subjects), med_qa, commonsense
(openbookqa), legalbench (5 subsets), gsm, math (7 subjects). Metrics: exact_match;
gsm final_number_exact_match; math math_equiv_chain_of_thought. ",stop=none" variants merged into
their base scenario. A unit needs ≥ 200 common items.

**Genuine upgrade pairs (fixed now, by lab):**
- TRAIN labs (calibration): openai (davinci-002→003; gpt-4-0613→1106-preview; 1106-preview→turbo-2024-04-09;
  gpt-4o-0513→0806; gpt-3.5-turbo-0613→gpt-4o-mini), meta (llama-65b→2-70b; 2-70b→3-70b; 3-70b→3.1-70b;
  3.1-70b→3.3-70b; 2-7b→3-8b; 3-8b→3.1-8b), mistralai (large-2402→2407; 7b-v0.1→7b-instruct-v0.3;
  mixtral-8x7b→8x22b), writer (palmyra-x-v2→v3; v3→004), 01-ai (yi-34b→yi-large-preview),
  microsoft (phi-2→phi-3-small).
- TEST labs (held out): research (instant-v1→instant-1.2; v1.3→2.0; 2.0→2.1; 3-sonnet→3.5-sonnet-0620;
  3.5-sonnet-0620→1022; 3-haiku→3.5-haiku), google (gemini-1.0-pro-001→002; 1.5-pro-preview-0409→1.5-pro-001;
  1.5-pro-001→002; 1.5-flash-001→002; gemma-7b→gemma-2-9b; text-bison→gemini-1.0-pro-001), qwen
  (1.5-72b→2-72b; 2-72b→2.5-72b; 1.5-7b→2.5-7b), cohere (command→command-r), ai21 (j2-jumbo→jamba-instruct;
  jamba-instruct→jamba-1.5-large), deepseek (llm-67b-chat→v3).

**Artefact injections (applied to B of held-out genuine units; 20 seeds each):**
- A1 break: m = round(δn) of B's correct items, chosen uniformly at random, set to wrong.
- A2 leak: m = round(δn) of B's wrong items, chosen uniformly at random, set to right.
- δ ∈ {0.02, 0.05, 0.10}. If B has fewer than m items of the needed kind, the unit is skipped at that δ.
- A3 swap: B replaced by the model C (lab ≠ A's lab) whose accuracy on the unit's common items is
  closest to B's, within 3 points; one per unit where such C exists.

Nothing is tuned except the conformal thresholds, which come only from training-lab genuine units.

## 5. Baselines (same calibration, same α, upper tail)

- B1 |Δacc|; B2 McNemar |b−c|/√(b+c);
- B3 Page-Hinkley max statistic, B4 two-sided Bernoulli CUSUM max, B5 single-change-point
  likelihood ratio (the statistic PELT/binary segmentation use for one change), all on the stream
  "A's items in random order, then B's items in the same order";
- B6 prior-art person fit: −l_z of B alone (Drasgow 1985) with cohort b and B's own θ;
- B7 l_z(A) − l_z(B).
B3–B5 are implemented directly (no river/ruptures), as stated.

## 6. Hypotheses and pass rules (decided now)

- **H-D1 validity**: CAFT false-alarm rate on held-out genuine units ≤ 0.05 + one-sided 95% binomial margin.
- **H-D2 beats change detectors**: at δ = 0.05, CAFT power on A1 and on A2 each exceeds the best of B1–B5
  by ≥ 20 points.
- **H-D3 beats prior-art person fit**: at δ = 0.05, CAFT power on A1∪A2 exceeds the better of B6, B7 by ≥ 10 points.
  This is the test of whether conditioning on version A adds anything. If it fails, CAFT is not worth claiming.
- **H-D4 swap**: CAFT power on A3 ≥ 50%.
- **H-D5 held-out groups**: calibrate on training labs × {mmlu, legalbench, commonsense} only; H-D2 still holds on
  test labs × {med_qa, gsm, math}.
- **H-D6 attribution**: among CAFT alarms on A1/A2/A3, the argmin component names the injected type ≥ 80% of the time.

Exploratory (no claim): which *un-injected* genuine pairs CAFT flags, and whether those line up with known
HELM pipeline changes between releases.

All rates are reported with Wilson 95% intervals. Failures are reported as failures.
