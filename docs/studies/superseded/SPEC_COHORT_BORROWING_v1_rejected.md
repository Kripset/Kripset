# Upgrade 1: cohort-borrowing verdicts (spec for approval)

**Status:** proposed 2026-12-11. Nothing is coded until the owner approves.

## Idea in one paragraph

Study 2 judged each capability of a new version on its own test items, and
abstained when there were too few. But many earlier version changes are
public: they show how much capabilities typically move when a model is
updated. This is the RSR Route-2 idea, where a cohort of past alterations
informs the current one. Here the cohort tightens each verdict interval
without breaking the error guarantee. Small tests, such as 50 coding items,
borrow strength from the cohort and get decided where study 2 abstained.

## Objects

- **Unit:** `u = (j, k)` is one version change `j` on capability (benchmark)
  `k`.
- **True gap:** `G_u = acc_new − acc_old`.
- **Estimate:** `Ĝ_u`, with standard error
  `σ_u = sqrt(se_old² + se_new²)`.
  - This is conservative when old and new answer the same items and are
    positively correlated.
  - `Ĝ_u | G_u ≈ N(G_u, σ_u²)` by the CLT. This is assumption A1.
- **Cohort for capability `k`:** all other changes `j' ≠ j` in other model
  groups. It gives moment estimates:
  - `μ̂_k = mean Ĝ`;
  - `τ̂_k² = max(mean((Ĝ − μ̂_k)² − σ²), τ_min²)`.
- **Assumption A2:** the target change is exchangeable with the cohort changes
  on capability `k`. This is the Route-2 exchangeability premise, and it is
  checked by grouping by model family.

## Estimator and interval

- **Shrinkage weight:** `w_u = τ̂_k² / (τ̂_k² + σ_u²)`.
- **Point:** `Ĝ_u^EB = μ̂_k + w_u (Ĝ_u − μ̂_k)`.
- **Interval:** the robust empirical-Bayes confidence interval (EBCI) of
  Armstrong, Kolesár and Plagborg-Møller (2022, *Econometrica*):
  `Ĝ_u^EB ± cva_α(σ_u² / τ̂_k²) · w_u σ_u`.
  - `cva_α(m)` is the smallest `χ` such that the worst-case non-coverage of
    `|Z − b| ≤ χ` is at most `α`, taken over all normalised-bias
    distributions with `E[b²] = m`.
  - The exact formula comes from the paper. It will be checked in the
    literature check and the proof audit before any coding.
- **Verdict:** Definition B continuity, unchanged:
  - degraded if `sup < −τ`;
  - improved if `inf > τ`;
  - continuous if inside `[−τ, τ]`;
  - otherwise undecided.

## Guarantee (to be proved and audited)

Under A1 and A2, the EBCIs have **average coverage of at least `1 − α` across
units**. So the average wrong-verdict rate is at most `α`.

This is weaker than study 2's per-unit guarantee. One specific unit can be
covered less often if it is unusual for its cohort. The paper must say so.

## Comparators

1. **Study-2 Krisps:** a per-unit interval `Ĝ_u ± z σ_u`, with no borrowing.
2. **Naive point comparison.**
3. **Parametric (non-robust) EB intervals:** these carry a known
   under-coverage risk.
4. **ADWIN and Page-Hinkley,** where per-item streams exist.

## Pre-registered hypothesis H3

On held-out model groups (leave one group out), at `α = 0.10` and
`τ = 0.02`, cohort-borrowing Krisps:

- decides **more** units than study-2 Krisps;
- keeps the empirical wrong-verdict rate at or below about `α`;
- shows the largest gain on benchmarks with few items.

If the decided share does not rise, or the error exceeds `α`, H3 has failed,
and that is reported.

## Data (real; CC BY 4.0)

- **Cohort:** the Epoch AI Benchmarking Hub. There are 77 model groups with at
  least 2 versions and 71 consecutive version pairs that share at least 3
  benchmarks, each with a mean score and standard error.
  - **Caveat:** some "versions" inside a group are reasoning-effort settings
    rather than updates. Pairs will be labelled as an update or a
    configuration change, and both will be reported.
- **Truth:** a held-out half of items from Epoch's public per-item Inspect
  logs. Whether these can be downloaded is still to be confirmed.
- **Second test:** LLMDrift, item-level and already downloaded, as an
  out-of-domain check.

## Open questions for the owner

- **Average versus per-unit guarantee.** Average-coverage guarantees are what
  make borrowing gain power. Is an average guarantee acceptable for the
  paper's claim?
- **Effort settings.** Should configuration changes, such as a different
  reasoning effort, count as changes?
