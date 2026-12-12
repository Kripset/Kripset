# Pre-registration v2: CAFT-2, frozen after the brute-force search, before any look at the fresh data

Written 2026-12-12, after: (a) the pre-registered CAFT v1 run on HELM Lite (held-out labs) and
(b) an exploratory search of 14 candidate statistics on HELM Lite *training labs only*
(leave-one-lab-out). The fresh data (HELM MMLU, 52 subjects never used before) was downloaded and
its model list checked for which pre-registered pairs exist; no statistic has been computed on it.

## Why a v2

v1 kept its false-alarm promise (4/114) but had almost no power: Bonferroni over three components,
and a swap component (−κ) that detected nothing. In the training-lab search:
- no correctness-only statistic detected same-accuracy model swaps (best 10.5% at a 5% false-alarm rate);
- contamination-style gains were detectable (directional leak score: 48% at δ = 0.05, 70% at δ = 0.10);
- parser-style breaks were weakly detectable (conditional break score and difficulty slope of losses: ~17% / ~40%).

## CAFT-2 (frozen)

For unit u with cohort difficulty b (Def D1 of v1) and fitted transition probabilities p̂ (Def D2):
- break side: C1 = T_break (Def D3, conditional), C7 = −(slope of P(loss | y_A = 1) on standardised b,
  logistic regression);
- leak side: C4 = T_leak computed with Rasch probabilities for B alone (κ = 0, θ_B by ML),
  C2 = T_leak conditional (Def D3).
Each side's score = mean, over its two statistics, of the statistic's rank fraction within the calibration
units (share of calibration values strictly below it). Each side gets a conformal p-value against the same
calibration units' side scores. Alarm if 2 · min(p_break, p_leak) ≤ 0.05. Swap is dropped: CAFT-2 makes
**no** claim about swaps and the swap results are reported only as a check.

## Fresh test

Data: HELM MMLU (crfm-helm-public/mmlu), 52 subjects excluding the five in HELM Lite, exact_match,
no perturbations. Subjects sorted alphabetically and split into 4 blocks by index mod 4; a unit = (pair, block).
Cohort Rasch fit per block, excluding the pair's lab (and the substitute's lab for swaps).
Pairs: the v1 lists, minus pairs absent from HELM MMLU (train: davinci-002→003, llama-65b→2-70b,
palmyra-x-v2→v3; test: assistant-instant-v1→1.2, assistant-v1.3→2.0, assistant-2.0→2.1, gemini-1.0-pro-001→002,
gemma-7b→gemma-2-9b-it, command→command-r, j2-jumbo→jamba-instruct). That leaves 15 calibration pairs and
12 test pairs. Injections, seeds, δ grid and swap construction as in v1. Baselines B1–B7 as in v1,
calibrated the same way (single statistic, conformal, α = 0.05).

## Hypotheses (pass rules)

- **H2-1 validity**: CAFT-2 false alarms on held-out genuine units ≤ 5% + one-sided 95% binomial margin.
- **H2-2 leak**: at δ = 0.05, CAFT-2 power on A2 leak ≥ 30% and ≥ 2× the best of B1–B5.
- **H2-3 break**: at δ = 0.10, CAFT-2 power on A1 break ≥ 20% and ≥ the best of B1–B5 + 10 points.
- **H2-4 vs prior-art person fit**: at δ = 0.05, CAFT-2 power on A1 ∪ A2 ≥ the better of B6, B7 + 5 points.
- **H2-5 attribution**: among CAFT-2 alarms on A1/A2, the side with the smaller p names the injected type ≥ 80%.
