# What the RSR paper offers Krisps: inferences, new maths and use cases

- **Source:** *Reference State Recovery: Set-Valued Estimation of an
  Unobserved Counterfactual Baseline* (RSR_1_Existing_Format.docx, read in
  full on 2026-12-12).
- **Status:** proposals only. Nothing below has been run.
- **Rule:** every item marked "test" is pre-registered before any data is
  examined, as we did for H1 to H3.

## 0. Where Krisps stands now

Krisps currently uses three pieces of the paper:

- the Route-2 cohort idea (static form);
- conformal radii (Prop. 6(f));
- the verdict layer (Definition B).

Studies 1 to 3 and upgrade 1 showed four things:

- The static estimator equals a cohort mean shift (study 1). The paper
  found the same result: Theorem R2(c), and its benchmark, where a
  population average was more accurate than Routes 1 and 2.
- Krisps' real advantage is the **verdict** with a per-capability error
  guarantee (study 2, upgrade 1).
- Within one capability, the verdict test is already optimal (the UMP
  result in the audit).
- The remaining gains must come from **more information** or from
  **structure across capabilities and versions**.

Most of what the paper offers is this kind of structure, and Krisps uses
almost none of it yet.

## 1. Preserved capability structure: the paper's constitutional hypothesis, tested on AI models (highest value)

**From the paper.**
- Section 4: the preserved space L, with ‖LᵀΔ‖ ≤ tρ.
- Prop. 5: a Wedin-type bound for learning L from a stack of alterations.
- Hypotheses HC1 to HC4 and predictions PR1 to PR5.
- These are stated as stage-E3 tests that need real cohorts observed before
  and after the change. The paper never ran them; it had no real data.

**Mapping to Krisps.**
- Each version change j gives a capability change vector `δ_j ∈ ℝ^p`, with
  one entry per benchmark.
- Stacking them gives `M = [δ_1 … δ_n]`.
- If updates move capabilities along only r < p directions, then the left
  null space L is the set of **capability combinations that updates do not
  change**. One example might be "maths minus coding", if those always move
  together.
- In the static form (A′ = −I), the paper's Δ reduces to these change
  vectors. Prop. 5 then applies directly:
  `sin θ(L̂, L) ≤ ‖E‖/σ̂_r`, where E is the evaluation noise. E is known from
  the benchmark standard errors.

**New maths for Krisps.**
1. **Structural-novelty verdict.** For a new update, test whether
   `‖L̂ᵀδ_new‖` exceeds `t̂·‖δ_new‖` plus a noise allowance.
   - The tolerance t̂ comes from a conformal quantile on held-out updates
     (Prop. 6(f)), so the false-alarm rate is at most α.
   - It flags an update that changed capabilities **in a way no previous
     update did**. Examples: a safety or refusal change that leaked into
     reasoning, or a distillation that broke a long-stable trade-off.
   - No current tool (ADWIN, CUSUM, change-point methods, or per-benchmark
     tests) asks this question. They all look one metric at a time.
2. **Sharper per-capability verdicts.** Along preserved directions the
   change is about 0. Where L̂ is trustworthy, projecting the noisy change
   vector onto the learned change subspace reduces noise on every
   capability.
   - This is the paper's narrowing argument (Prop. 4(b): the set loses k
     dimensions).
   - It is a source of power that the per-capability UMP limit does not
     rule out, because it uses other capabilities.
   - **Validity caveat.** This changes the model: it adds an assumption,
     HC2-style exchangeability. So it gets its own guarantee via conformal
     calibration and is reported separately from the assumption-light
     verdict.

**Test (pre-register first).**
- **PR1:** the singular values of the stacked change vectors show a gap at
  the noise level, and k̂ is stable under resampling.
- **PR2:** on held-out updates, `‖L̂ᵀδ‖ ≤ t̂‖δ‖` holds at the nominal rate.
- **PR3:** the subspaces learned from two disjoint halves (Open LLM
  Leaderboard fine-tunes versus Epoch version pairs, or two halves split by
  model family) have a small largest principal angle.
- **Data in hand:**
  - Open LLM Leaderboard: 550 base→fine-tune pairs × 6 benchmarks.
  - Epoch: 70 pairs × up to 30 or more benchmarks.
- **What a negative result means:** the outcome is informative either way.
  If PR1 fails, the paper's rival R0 ("no structure") holds for AI updates.
  That is publishable in its own right and would close off this route
  cleanly.
- **Why it matters for the paper:** it would be the first real-data test
  of RSR's central hypothesis, in a domain where before/after data are
  abundant, unlike patients.

## 2. Detection under an uncertain reference (Prop. 8)

**From the paper.**
- **(b)** Detection power is capped by the precision of the baseline:
  noncentrality `δᵀ(Σe/n + Σ_B)⁻¹δ ≤ δᵀΣ_B⁻¹δ`. More measurements of the new
  state stop helping once the baseline error dominates.
- **(c)** Declaring a deviation only when the observation is far from
  **every** point of a reference set has size at most `α + α_J`.

**Inferences for Krisps.**
1. **Optimal evaluation budget.** With unpaired items, the variance of the
   gap is `σ_old²/n_old + σ_new²/n_new`. A fixed total budget is best split
   as `n_old/n_new = σ_old/σ_new` (Neyman allocation).
   - In practice, monitoring tools re-run only the new version and treat
     the old score as known. Prop. 8(b) says this caps their power.
   - **Use case:** a "re-baseline rule" that tells the operator how many
     items to spend re-measuring the old version.
2. **Set-valued references (Prop. 8(c)).** When the old version can't be
   re-run (deprecated API, as with GPT-4-0314 now), the reference is only
   known as a set from published scores and cohort information. Prop. 8(c)
   gives a valid test against the whole set, with size at most `α + α_J`.
   - **Use case:** auditing an update to a model whose earlier version is
     gone. This is common, and no current tool handles it with a guarantee.

**Test.** Re-analyse LLMDrift with the old-version items subsampled to
mimic budget splits. Check that the decided share follows the predicted
allocation curve.

## 3. Harness shifts versus model shifts: the paper's forcing offset b

**From the paper.**
- Prop. 1(b) and Theorem R2(a): the observed change mixes a structural
  alteration Δ with a **forcing offset** b.
- If b is ignored, coverage collapses: 75% at a 5% offset and 8% at a 20%
  offset in the paper's simulations.

**Mapping.**
- A benchmark score change mixes a **model change** with an **evaluation
  pipeline change**: prompt template, answer parser, judge model, or API
  defaults.
- LLMDrift's LeetCode collapse (0.52 → 0.10) is known to come largely from
  a formatting change (code wrapped in markdown fences). That is an offset,
  not a capability loss.

**New maths.**
- Treat the harness as the offset b.
- A control model run under both harness versions is a "cohort observed on
  both sides" for b. Theorem R2(a) then separates the two:
  `G_model = G_total − b̂`, with the error identity carried through and with
  b̂'s uncertainty added to σ.
- **Prop. 6(c) as an alarm.** If the evidence channels give an empty set,
  some premise is false. Examples: a parser change, contamination, or a
  shift in a judge model. This becomes a built-in **evaluation-integrity
  check**.

**Test.**
- LLMDrift ships raw answers, so we can re-score with a fence-tolerant
  parser. That gives a real b to recover.
- Pre-register that the offset-corrected LeetCode verdict changes from
  "degraded" towards "continuous", and check whether it does.

## 4. Reconstruction horizon, applied to re-baselining deployed models (Prop. 7)

**From the paper.**
- The horizon `s_g` is how long after the reference was measured the
  reference set stays informative.
- Closed forms are given for constant drift, random walk and saturating
  growth.
- One dimensionless "alteration number" Ψ governs it.

**Mapping.**
- A deployed endpoint (the GPT-4o daily series in study 3) drifts silently.
- The horizon answers **how often the monitor must re-measure its
  reference** to keep verdicts valid. This is upgrade 3 (the drift budget)
  in the paper's own terms.

**New maths.**
- Estimate the drift rate from the daily series.
- Choose the growth law (random walk, α = 1/2, versus constant drift,
  α = 1) using the paper's self-check (Theorem R1(e)).
- Derive a re-baselining interval that keeps the reference error within the
  verdict tolerance τ with probability 1 − α.

**Test.** On the OSF series (74 days):
- fit on the first half;
- predict the interval;
- check on the second half that verdicts stay within their error rate when
  re-baselined on that schedule.

## 5. Projection never hurts: Krisps as a safety wrapper for other predictors (Prop. 6(g))

**From the paper.** If the reference lies in a closed convex set J,
projecting **any** outside estimate onto J never increases its error.

**Use case.**
- Scaling-law forecasts, leaderboard regressions, and vendor-claimed scores
  are all outside estimates of a new version's capabilities.
- Projecting them onto Krisps' validated set gives a forecast that is
  **guaranteed no worse** whenever the set covers the truth, which happens
  with probability at least 1 − α.
- This positions Krisps as complementary to forecasting tools, not a rival.
  That is a strong adoption story.

**Test.**
- Project the study-1 ridge and kNN predictions onto the Krisps conformal
  ball.
- Report the change in error. The theorem predicts it is never worse when
  the true value lies in the ball.

## 6. Choosing which benchmark to run next (Prop. 6(d), Theorem R3)

**From the paper.**
- A channel's value is the width it removes.
- p independent linear constraints fix the reference, and each missing one
  leaves one direction open.

**Use case: active evaluation.**
- Under a compute budget, run next the benchmark whose expected verdict
  interval shrinks the most, or which would most likely move a capability
  from "undecided" to decided.
- Combined with item 1, a benchmark that lies in the preserved space adds
  little. A benchmark in the change space adds a lot.

**Test.** On Epoch, simulate the order in which benchmarks are revealed.
Compare the decided share after k benchmarks for:
- value-of-channel ordering;
- random ordering;
- a "most popular benchmark first" ordering.

## 7. Two cautions the paper itself supports

- **Don't claim the estimator wins.** The paper's own pre-registered
  benchmark found that population averages beat Routes 1 and 2, and our
  study 1 found the same. The publishable advantages are the guaranteed
  verdict, the structural-novelty test, and the integrity alarm.
- **Route 1 needs ordered version chains.** Epoch's dates are tied within
  model groups, so release order can't be recovered there. Route-1-style
  chain analysis needs a source with dated versions. LLMDrift has two
  points per model, which is not enough for its self-check (that needs
  K ≥ 3).

## Recommended order

| # | Item | New for Krisps | Data in hand | Effort |
|---|---|---|---|---|
| 1 | Preserved capability structure + novelty verdict | a new kind of detector, and the first real test of RSR's hypothesis | yes (Open LLM Leaderboard, Epoch) | medium |
| 3 | Harness offset + integrity alarm | separates evaluation artefacts from real change | yes (LLMDrift raw answers) | low to medium |
| 2 | Re-baseline budget + set-valued references | allocation rule; audits of deprecated models | yes (LLMDrift) | low |
| 5 | Projection wrapper | a "never worse" guarantee for forecasters | yes (study 1) | low |
| 4 | Horizon / re-baseline schedule | upgrade 3 in RSR terms | yes (OSF) | medium |
| 6 | Active evaluation | budget-aware benchmarking | yes (Epoch) | medium |
