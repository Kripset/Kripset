# NEW detector: Cohort-Anchored Flip Test (CAFT / CAFT-2)

Status tags: **proven** (proof here), **cited** (standard result, reference given), **empirical** (measured,
no proof), **not claimed**. Everything labelled NEW is ours; everything else is RSR-derived or cited.

## What it tests

A model upgrade A → B is scored on the same items. Krisps' verdict layer treats the score difference as a
capability difference. CAFT tests that assumption: *are the item-level flips the flips a capability shift
would produce, given how hard each item is for an independent cohort of models?* If not, the difference is
probably a measurement artefact (a parser or scoring break, or contamination), and the verdict on that
capability should not be issued as a capability verdict.

## Link to RSR (RSR-derived framing, NEW construction)

- Version A's item record is the **reference state**, observed directly (RSR Route 3, complete record).
- The cohort of other-lab models plays the part of RSR's **labelled cohort** (Route 2): it supplies the
  item-difficulty reference b_i that neither A nor B can contaminate, because their labs are excluded.
- CAFT is a check on the **capability-continuity** part of the monitoring layer (Decision 2026-12-11,
  "Both, linked"): it asks whether B is a continuation of A on a common difficulty scale.

## Definitions (all NEW)

**Def D1, cohort difficulty.** Rasch difficulties b_i fitted by joint maximum likelihood on the cohort
(all models from labs other than A's and B's). Items with fewer than 10 cohort responses are dropped.
*Assumption:* one difficulty number per item is a usable summary for the cohort. LLM data violates this
(multidimensional items); CAFT does not need Rasch to be true, only to rank items usefully. Conformal
calibration (Thm D4) absorbs the misfit; it does not remove it.

**Def D2, cohort-anchored transition model M0.**
P(y_B,i = 1 | y_A,i, b_i) = σ(θ_B − b_i + κ(2y_A,i − 1)), θ_B and κ by maximum likelihood.

**Def D3, directional conditional-fit scores.** With p̂_i from M0 (or from Rasch with κ = 0, written "Rasch" below):
- T_break = Σ (p̂_i − y_B,i)/(1 − p̂_i) / √Σ p̂_i/(1 − p̂_i)
- T_leak  = Σ (y_B,i − p̂_i)/p̂_i / √Σ (1 − p̂_i)/p̂_i

**Def D3b, loss-difficulty slope.** S_loss = −β₁, where β₁ is the logistic-regression slope of
1{y_B,i = 0} on standardised b_i among items with y_A,i = 1.

**Def D4, CAFT-2 decision.** Break side = mean calibration rank of (T_break conditional, S_loss); leak side =
mean calibration rank of (T_leak Rasch, T_leak conditional). Each side gets a conformal p-value against
genuine upgrade pairs from other labs. Alarm if 2·min(p_break, p_leak) ≤ α. The side with the smaller p is the
attributed artefact type.

## Results

**Prop D1 (proven). T_break and T_leak are Rao score statistics.**
Break mixture: P_ρ(y_i = 1) = (1 − ρ)p_i. Leak mixture: P_ρ(y_i = 1) = p_i + ρ(1 − p_i). Items independent given p.

*Proof.* Break: log L = Σ y_i log((1−ρ)p_i) + (1−y_i) log(1 − (1−ρ)p_i). At ρ = 0,
∂/∂ρ log L = Σ [−y_i + (1−y_i)p_i/(1−p_i)] = Σ (p_i − y_i)/(1 − p_i). Its variance under ρ = 0 is
Σ p_i(1−p_i)/(1−p_i)² = Σ p_i/(1−p_i). Leak: ∂/∂ρ log L at 0 = Σ [y_i(1−p_i)/p_i − (1−y_i)] = Σ (y_i − p_i)/p_i,
variance Σ (1−p_i)/p_i. Dividing by the square root of the variance gives Def D3. ∎

So each score is the locally most powerful test of its mixture when p is known (Cox & Hinkley 1974, §6.3; **cited**).
With p estimated, the nominal N(0,1) reference is not used; calibration is conformal.

**Prop D2 (proven, known p). Signal size of a uniform break.**
Under the break mixture with rate ρ, E[T_break] = ρ √Σ p_i/(1 − p_i).

*Proof.* E[y_i] = (1−ρ)p_i, so E[(p_i − y_i)/(1−p_i)] = ρ p_i/(1−p_i). Sum and divide by √Σ p_i/(1−p_i). ∎

Reading: the signal grows with the number of items the model "should" get right. Conditioning on A (κ > 0)
raises p_i on items A answered correctly, which is why the conditional break score beat the Rasch-only one in
the training-lab search (17% vs 14.5% at δ = 0.05; **empirical**, not proven to hold in general).

**Prop D3 (proven). A uniform break flattens the loss-difficulty curve.**
Among items A answered correctly, let ℓ(b) be the genuine loss probability. After a uniform break of rate ρ
on B's correct answers, P(loss | b) = ρ + (1 − ρ)ℓ(b), so dP/db = (1 − ρ)ℓ′(b), and on easy items
(ℓ ≈ 0) the loss rate rises from ≈ 0 to ≈ ρ.

*Proof.* An item A got right is lost if B genuinely loses it, or B keeps it and the break hits it:
ℓ + (1 − ℓ)ρ = ρ + (1 − ρ)ℓ. Differentiate. ∎

Genuine upgrades lose mostly hard items (positive slope); breaks add a difficulty-flat floor.

**Thm D4 (cited). False-alarm guarantee.**
If the test unit's side scores are exchangeable with the n calibration units', each conformal p-value is
super-uniform (Vovk, Gammerman & Shafer 2005; Lei et al. 2018), and by Bonferroni P(alarm) ≤ α.
*Assumption that can fail:* genuine upgrades in the test labs behave like those in the calibration labs.
H2-1 checks it on held-out labs; it held (0/48), but 4 blocks per pair means about 12 independent pairs.
*Design constraint found the hard way (proven, trivial):* the smallest attainable p is 1/(n+1), so a k-way
Bonferroni rule can alarm only if n ≥ k/α − 1 (59 for k = 3, α = 0.05). v1's held-out-groups analysis had
n = 54 and could never alarm.

**Not claimed.** No power guarantee. No swap detection: no correctness-only statistic we tried detected a
same-accuracy model swap (best 10.5% on training labs, 0% on the fresh test). Leak detection did not
transfer from HELM Lite to MMLU (see RESULTS_DETECTOR.md).

## Novelty, bounded

Prior work checked on 2026-12-12 is listed in PREREG_DETECTOR.md §2. The scores in Def D3 are the efficient
scores of standard mixture alternatives; score-test person-fit and preknowledge detection exist in educational
measurement. What we did not find elsewhere: conditioning version B on version A *and* on an other-lab cohort,
reading break vs leak off the residual, and calibrating against real upgrade pairs so the false-alarm rate is
promised on upgrades rather than on a fitted model. That combination is the NEW part.
