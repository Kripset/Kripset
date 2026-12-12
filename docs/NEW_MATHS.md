# New mathematics for Krisps, built on RSR

**Written:** 2026-12-12, before any of it was run on real data. Numerical
checks of the lemmas (marked *checked*) were run before writing; their scripts
are in `experiments/new_maths/` (core maths in `src/krisps/verdict.py`).

**Scope.** Krisps already has a per-capability three-way verdict built from the
RSR verdict layer. This document adds new results on top of it, aimed at four
weak claims:

| Weak claim (as of 2026-12-12) | Where it comes from |
|---|---|
| W1. About 42% of LLMDrift checks end "can't tell" at the 10% level | `RESULTS_LEVELS.md`: 57.6% decided |
| W2. Observed family error 2.0% against a 10% limit | same file; Bonferroni α/8 |
| W4. The GPT real-data win observed both versions, so it never tested an unseen reference | `krisps_vs_rsr_source` memory, study 2 |
| W5 / W3. Point estimates don't beat population averages; proofs not externally reviewed | study 1, RSR benchmark; `PROOF_AUDIT.md` is a self-review |

**Status tags used below.**
- **RSR**: result taken from the RSR paper (`RSR_1_Existing_Format.docx`) or
  from earlier Krisps specs built on it. Not new here.
- **NEW**: defined or proved in this document.
- **proven**: full proof given here, under the stated assumptions.
- **checked**: verified numerically on a stated grid, no analytic proof.
- **conjecture**: believed, not proved or checked.

No equation below replaces an RSR equation. Each NEW object sits on top of one.

---

## 0. What is taken from RSR and earlier Krisps work (RSR)

**Units.** A unit `k` is one capability (task) in one version change. The true
gap is `G_k = acc_new − acc_old`. The estimate is the mean of paired item
differences, `Y_k = mean(d_ik)`, with `σ_k = sd(d_k)/√n_k` (spec v2.1).

**A1.** `Y_k ~ N(G_k, σ_k²)` with `σ_k > 0` known (CLT, plug-in σ̂ in
practice).

**A4.** The `Y_k` are independent across units. On LLMDrift each task has its
own items, so the sampling noise of different tasks is independent given the
two model versions.

**Single-unit rule at level a** (Definition B verdict layer, RSR Prop. 8(c)
logic, spec v2.1, `PROOF_AUDIT.md` Claim 2). With `r = τ/σ`, `z_a = Φ⁻¹(1−a)`
and `c_a = c(r; a)` the root of `Φ(−c) + Φ̄(2r + c) = a`:
- **D** (worse) if `Y < −τ − c_a σ`;
- **I** (better) if `Y > τ + c_a σ`;
- **C** (no change) if `|Y| < τ − z_a σ`;
- **U** (can't tell) otherwise.

Truth: worse if `G < −τ`, better if `G > τ`, no change otherwise.

**Claim 2 (RSR-derived, proven in PROOF_AUDIT).** `sup_G P(wrong verdict | G) ≤ a`,
with equality at `G = ±τ`.

**RSR Prop. 8(b).** Detection power against an uncertain baseline is capped by
the baseline's precision.

**RSR Prop. 8(c).** A test that declares a deviation only when the observation
is beyond the threshold from every point of a set `J` that contains the
reference with probability `1 − α_J` has size at most `α + α_J`.

**RSR Prop. 6(b).** Splitting a total error budget across channels.

The levels study used the single-unit rule at `a = α/K` with `K = 8` tasks per
model family (Bonferroni), `α = 0.10`, `τ = 0.02`.

---

## 1. The decision p-value (NEW, proven)

**Definition N1.** For one unit, `q = inf{a ∈ (0, 1) : V(a) ≠ U}`, and `L(q)` is
the verdict reached there.

**Lemma N1 (nesting).** The D, I and C regions grow as `a` grows, and at any
`a ≥ q` the verdict equals `L(q)`.

*Proof.* `z_a` falls in `a`. `c_a` falls in `a` because the left side of
`Φ(−c) + Φ̄(2r + c) = a` falls in `c`. So each region `{Y < −τ − c_a σ}`,
`{Y > τ + c_a σ}`, `{|Y| < τ − z_a σ}` grows with `a`. The three regions are
disjoint at every `a` (PROOF_AUDIT step 2.2). If `Y` is in one region at `q`,
it stays in that region and cannot enter another at any larger `a`. ∎

**Closed form.** With `A(t) = Φ(−t) + Φ̄(2r + t)`:
- `q_D = A((−Y − τ)/σ)` when `Y < −τ`;
- `q_I = A((Y − τ)/σ)` when `Y > τ`;
- `q_C = Φ̄((τ − |Y|)/σ)` when `|Y| < τ`;
- `q` is the smallest that applies.

*Proof.* D holds at level `a` iff `c_a < (−Y−τ)/σ =: t`, iff `a > A(t)`,
because `A` is decreasing and `A(c_a) = a`. C holds iff `z_a < (τ−|Y|)/σ`, iff
`a > Φ̄((τ−|Y|)/σ)`. ∎

Checked in code: zero mismatches between `q` and the rule run directly at four
levels on 4,000 random units.

---

## 2. Why the observed error is 2%, not 10% (NEW, proven)

**Theorem N1 (worst-case family error of separable rules).** Assume A1 and A4.
Let each unit use the single-unit rule at a fixed level `a_k`. Then

`sup_G P(at least one wrong verdict) = 1 − ∏_k (1 − a_k)`,

and at any particular `G`,

`P(at least one wrong verdict | G) = 1 − ∏_k (1 − e_k(G_k))`,

where `e_k(G) = P(wrong verdict on unit k | G)` has the closed form below.

*Proof.* By A4 the wrong-verdict events are independent, so
`P(no wrong) = ∏ (1 − e_k(G_k))`. Each factor depends only on its own `G_k`,
so the infimum of the product is the product of the infima. By Claim 2,
`sup e_k = a_k`, attained at `G_k = ±τ`. ∎

**Closed form of `e(G)`** at level `a` (from the three regions):
- `|G| ≤ τ`: `e = Φ((−τ − c_aσ − G)/σ) + Φ̄((τ + c_aσ − G)/σ)`;
- `G < −τ`: `e = P(C) + P(I)`;
- `G > τ`: `e = P(C) + P(D)`;
- with `P(C) = [Φ((τ − z_aσ − G)/σ) − Φ((−τ + z_aσ − G)/σ)]⁺`.

**Corollary N1a (Šidák is exact).** `a_k = 1 − (1 − α)^{1/K}` gives worst-case
family error exactly `α`. Bonferroni `α/K` gives `1 − (1 − α/K)^K`, which is
0.0957 at `α = 0.10, K = 8`. The gain from Šidák is small: per-unit level
0.01308 instead of 0.0125.

**Corollary N1b (no separable rule can do better).** Any separable rule whose
worst-case family error is at most `α` has `∏(1 − a_k) ≥ 1 − α`. So no fixed
per-unit levels can all exceed Šidák's.

**What this says about W2.** The 10% limit is reached only when every unit's
true gap sits exactly at `±τ`. On LLMDrift most gaps are many standard errors
from `±τ`, so `e_k(G_k)` is close to 0 for most units, and the family error is
far below 10%. The 2% is therefore mostly not Bonferroni slack. It is the
distance between the worst case the guarantee must cover and the data that
actually arrived. Theorem N1 lets us **predict** the observed error from the
gaps; hypothesis H-N1 in the pre-registration tests that prediction.

---

## 3. Plain Holm does not work for three-way verdicts (NEW, checked)

The obvious fix for Bonferroni is Holm's step-down: sort the `q_k`, decide the
smallest if `q ≤ α/K`, the next if `q ≤ α/(K−1)`, and so on.

**Proposition N2.** Holm's step-down applied to `q` does **not** control the
family error of three-way verdicts at `α`.

*Evidence (checked, Monte Carlo, 2 million draws per cell, MC SE ≈ 0.0002).*
With `K = 2`, `τ/σ = 4`, one true gap at `+τ` and one just below `−τ`, the
family error is 0.1025. With both at `+τ`, it is 0.1023. Both exceed 0.10 by
more than 10 MC standard errors.

*Why.* Holm is valid because a correctly rejected hypothesis is false and can
no longer produce an error. Here every unit always has a true label, so every
unit can always be wrong. A unit sitting at the boundary is decided correctly
about as often as wrongly. When it is decided correctly, Holm releases its
budget to the others, and that pushes the total above `α`. The excess is of
order `α²`, small but real, so plain Holm cannot carry a pre-registered
guarantee.

---

## 4. Clear-then-share: a step-down that does keep the guarantee (NEW)

**Definition N3 (CTS).** Fix a clarity level `ℓ` (pre-registered:
`ℓ = α/(10K)`).
1. A unit is **clear** if `q_k ≤ ℓ`. Clear units take their verdict `L(q_k)`.
2. Let `U` be the number of unclear units. Each unclear unit is decided if
   `q_k ≤ α'/U`, where `α' = (α − Kℓ)/(1 + Kℓ)`.

With `α = 0.10, K = 8`: `ℓ = 0.00125`, `α' = 0.0891`. If 5 of 8 units are
clear, each of the other 3 is tested at 0.0297 instead of 0.0125.

**Lemma N3 (proven).** For one
unit, every `G`, every `ℓ ≤ a ≤ 1/4`:

`P(wrong at level a, and q > ℓ) ≤ a·(P(q > ℓ) + ℓ)`.

In words: once a unit is known not to be clear, its chance of a wrong verdict
at the looser level is at most about `a`.

*Reduction.* Take `σ = 1` (scale), write `t = τ/σ`, `W(x)` for "wrong at
level x", `U(ℓ)` for "undecided at ℓ", `e(x) = P(W(x))`. By Lemma N1,
`W(a) ∩ {q ≤ ℓ} = W(ℓ)` and `W(ℓ) ⊆ W(a)`, and `{q > ℓ} = U(ℓ)`. So the lemma
is equivalent to

`e(a) − e(ℓ) ≤ a·P(U(ℓ)) + aℓ`.  (★)

*Facts used.*
- (F1) `Φ̄(c_x) ≤ x`, because `Φ(−c_x) + Φ̄(2t + c_x) = x`.
- (F2) `Φ̄` is log-concave, so for `u, v ≥ 0`: `Φ̄(u+v) ≤ 2Φ̄(u)Φ̄(v)`, and
  `Φ̄(v−h)/Φ̄(v)` is nondecreasing in `v` for fixed `h > 0` (increasing hazard).
- (F3) `Φ̄` is convex on `[0, ∞)`.
- (F4) `c_ℓ ≥ z_ℓ ≥ z_{1/4} = 0.674` (PROOF_AUDIT step 2.1), and `z_a ≥ 0`.

*Case D (truth worse, `G < −t`), proven.* Let `δ = −t − G > 0`.
- `W(a) ⊆ {Y > −t + z_a}` (PROOF_AUDIT step 2.5), so
  `e(a) − e(ℓ) ≤ Φ̄(z_a + δ) − e(ℓ)`.
- `D(ℓ) = {Y < −t − c_ℓ}`, so `U(ℓ) = {Y ≥ −t − c_ℓ} \ W(ℓ)` and
  `P(U(ℓ)) = Φ(c_ℓ − δ) − e(ℓ)`.
- Since `(1 − a)e(ℓ) ≥ 0`, (★) follows from `Φ̄(z_a + δ) ≤ aΦ(c_ℓ − δ) + aℓ`.
- By (F2) and `Φ̄(z_a) = a`: `Φ̄(z_a + δ) ≤ 2aΦ̄(δ)`. So it is
  enough that `k(δ) = 2Φ̄(δ) − Φ(c_ℓ − δ) ≤ ℓ` for `δ ≥ 0`.
- For `0 ≤ δ ≤ c_ℓ`: `k(δ) = 2Φ̄(δ) + Φ̄(c_ℓ − δ) − 1` is convex by (F3), so
  its maximum is at an endpoint: `k(0) = Φ̄(c_ℓ) ≤ ℓ` by (F1), and
  `k(c_ℓ) = 2Φ̄(c_ℓ) − 1/2 ≤ 2ℓ − 1/2 ≤ 0`.
- For `δ > c_ℓ`: we need `2Φ̄(δ) ≤ Φ̄(δ − c_ℓ) + ℓ`. By (F2) the ratio
  `Φ̄(δ − c_ℓ)/Φ̄(δ)` is nondecreasing in `δ`; at `δ = c_ℓ` it is
  `(1/2)/Φ̄(c_ℓ) ≥ (1/2)/Φ̄(0.674) = 2` by (F4). So `Φ̄(δ − c_ℓ) ≥ 2Φ̄(δ)`. ∎

*Case I (truth better, `G > t`), proven.* Mirror image of case D.

*Case C (truth no change, `|G| ≤ t`).*
- **(i) No "no change" region at ℓ (`t ≤ z_ℓ`), proven.** Then
  `U(ℓ)` is the complement of `W(ℓ)`, so `P(U(ℓ)) = 1 − e(ℓ)`, and (★) reads
  `e(a) − e(ℓ) ≤ a(1 − e(ℓ)) + aℓ`. True, because `e(a) ≤ a` (Claim 2) and
  `(1 − a)e(ℓ) ≥ 0`.
- **(ii) `P(C at ℓ) ≤ ℓ`, proven.** Then `P(U(ℓ)) ≥ 1 − e(ℓ) − ℓ`, and
  `e(a) − e(ℓ) ≤ a − e(ℓ) ≤ a(1 − e(ℓ) − ℓ) + aℓ`.
- **(iii) `t > z_ℓ` (a "no change" region exists at ℓ), proven 2026-12-12.** This covers the
  subcase that was previously only grid-checked. (ii) is no longer needed but is kept.

  Put `u = t − G ≥ 0` and `v = t + G ≥ 0`. By symmetry take G ≥ 0, so `v ≥ t > z_ℓ`.

  1. *Error.* Inside the band only D and I are wrong, so `e(x) = Φ̄(c_x + u) + Φ̄(c_x + v)`.
  2. *Undecided mass.* Since t > z_ℓ, the undecided set at ℓ is two disjoint intervals (Prop. N5a):
     `P(U(ℓ)) = [Φ̄(u − z_ℓ) − Φ̄(u + c_ℓ)] + [Φ̄(v − z_ℓ) − Φ̄(v + c_ℓ)]`.
  3. *One side at a time.* For w ∈ {u, v}: `c_a ≥ z_a` and (F2) give
     `Φ̄(c_a + w) ≤ Φ̄(z_a + w) ≤ 2aΦ̄(w)`. Also `Φ̄(c_ℓ + w) ≥ aΦ̄(c_ℓ + w)`.
     So `Φ̄(c_a + w) − Φ̄(c_ℓ + w) ≤ a[2Φ̄(w) − Φ̄(w + c_ℓ)]`.
     It is enough to bound `h(w) = 2Φ̄(w) − Φ̄(w − z_ℓ)`.
  4. *If w ≥ z_ℓ, then h(w) ≤ 0.* By (F2) `Φ̄(w − z_ℓ)/Φ̄(w)` is nondecreasing in w. At w = z_ℓ it is
     `(1/2)/ℓ ≥ 2`. This covers v.
  5. *If 0 ≤ w ≤ z_ℓ, then h(w) ≤ ℓ.* Here `h(w) = 2Φ̄(w) + Φ̄(z_ℓ − w) − 1` is convex by (F3), so its
     maximum is at an endpoint: `h(0) = ℓ` and `h(z_ℓ) = 2ℓ − 1/2 ≤ 0`. With step 4, this covers u.
  6. Adding the two sides: `e(a) − e(ℓ) ≤ a·P(U(ℓ)) + aℓ`. ∎

  *Numerical check.* The earlier grid found no violation. A second grid of 2.4 million points
  checks the inequality and each step (`experiments/real_data/lemma/check_subcase3.py`); the largest
  excess is 8 × 10⁻¹⁷, which is rounding.

**Theorem N3 (CTS controls family error).** Assume A1, A4 and Lemma N3. Then
`P(at least one wrong verdict) ≤ α` for every `G`.

*Proof.* Let `Cl_k = {q_k ≤ ℓ}`, `u_k = P(not Cl_k)`, and `U_{−k}` the number of
unclear units other than `k`. For an unclear unit, `U = 1 + U_{−k}`, so its
level `a_k = α'/(1 + U_{−k})` depends only on the other units.
1. A clear unit is wrong only if it is wrong at level `ℓ` (Lemma N1), which
   has probability at most `ℓ` (Claim 2). Over all units: at most `Kℓ`.
2. For an unclear unit, condition on the other units. By A4, `a_k` is then
   fixed, and by Lemma N3 the error is at most `a_k (u_k + ℓ)`.
3. Union bound:
   `P(any wrong) ≤ Kℓ + Σ_k E[a_k] u_k + ℓ Σ_k E[a_k]`.
4. `Σ_k u_k E[1/(1+U_{−k})] = E[Σ_k 1{not Cl_k}/U] = P(U ≥ 1) ≤ 1`, using
   independence of `Cl_k` and `U_{−k}`, and `1 + U_{−k} = U` on `{not Cl_k}`.
   So the middle term is at most `α'`.
5. `a_k ≤ α'`, so the last term is at most `Kℓα'`.
6. Total: `Kℓ + α'(1 + Kℓ) = α` by the choice of `α'`. ∎

**Status of Theorem N3:** proven under A1 and A4, since Lemma N3 is now proven in every
case. The proof is self-reviewed, not externally reviewed.

**Decision (Nelson, 2026-12-12):** Krisps keeps the strict family-wise promise
and uses CTS as its default multiplicity procedure. The FVR procedure (§5)
is not the default.

**Cost.** In the worst case (all gaps at `±τ`) CTS is slightly more
conservative than Šidák: about 0.087 against 0.100 in the checks. It gains
when some units are clear, which is the usual case.

---

## 5. A different error target: false verdict rate (NEW statement, proven; proof adapted from Benjamini & Yekutieli 2005)

Family error (FWER) asks for no wrong verdict at all among K. A weaker target
is the expected share of wrong verdicts among decided ones.

**Definition N4.** `FVR = E[V / max(R, 1)]`, with `R` decided units and `V`
wrong ones.

**Procedure (BH step-up on `q`).** Sort the `q_k`. Let `R` be the largest `r`
with `q_(r) ≤ rα/K`. Decide every unit with `q_k ≤ Rα/K`.

**Theorem N4.** Under A1 and A4, `FVR ≤ α`.

*Proof.* For unit `i`, let `ρ_i` be the number of units the procedure would
decide if `q_i` were replaced by the smallest value that still gets `i`
decided. `ρ_i` depends only on the other units, and for the BH step-up it
equals `R` whenever `i` is decided (Benjamini & Yekutieli 2005, JASA 100:71–81,
§3: BH selection has `R_min = R`). If `i` is decided and wrong, then by Lemma N1
its verdict at level `αρ_i/K` is wrong. Hence

`FVR = Σ_i E[1{i decided and wrong}/R] ≤ Σ_i E[ P(wrong at level αρ_i/K | others)/ρ_i ] ≤ Σ_i E[(αρ_i/K)/ρ_i] = α`,

using Claim 2 for the last inequality. ∎

**What changes for users.** This is a different promise: "on average at most
10% of the verdicts we issue are wrong", not "the chance of any wrong verdict
in this report is at most 10%". Choosing it is a product decision, not a
mathematical one.

---

## 6. The "can't tell" region and a ceiling no valid method can pass (NEW, proven; uses Karlin–Rubin and Lehmann's UMP equivalence test)

**Proposition N5a (shape of "can't tell").** At level `a` the undecided set is
- `[−τ − c_aσ, −τ + z_aσ] ∪ [τ − z_aσ, τ + c_aσ]` when `τ > z_a σ`;
- `[−τ − c_aσ, τ + c_aσ]` when `τ ≤ z_a σ`. In this case "no change" can never
  be declared.

*Proof.* Complement of the three regions in §0. ∎

So a "no change" verdict needs `n > (z_a · sd(d)/τ)²`. With `τ = 0.02`,
`a = 0.0125` (`z = 2.24`) and an illustrative paired SD of 0.3 to 0.5, that is
about 1,100 to 3,100 items.

**Theorem N5b (decided-probability ceiling).** Under A1, let any per-unit rule
have wrong-verdict probability at most `a` at every `G`. Then

`P(decided | G) ≤ a + B_a(G)`, where
- `B_a(G) = Φ((−τ − G)/σ − z_a)` if `G < −τ`;
- `B_a(G) = Φ((G − τ)/σ − z_a)` if `G > τ`;
- `B_a(G) = P_G(|Y| < k)` if `|G| ≤ τ`, with `k` solving `P_{G=τ}(|Y| < k) = a`
  (`k = 0` if no solution).

*Proof.* `P(decided) = P(correct verdict) + P(wrong verdict) ≤ P(correct) + a`.
If `G < −τ`, a correct verdict is D. Claiming D is a test of `H: G ≥ −τ` with
size at most `a` (else the rule errs with probability above `a` at some
`G ≥ −τ`). The normal one-sided test is uniformly most powerful (Karlin–Rubin),
so its power `Φ((−τ − G)/σ − z_a)` bounds `P(D)`. The case `G > τ` is the
mirror. If `|G| ≤ τ`, claiming C is a test of `H: |G| ≥ τ` at size `a` (by
continuity of the normal family the bound extends to `|G| = τ`). Lehmann's
uniformly most powerful test for this interval hypothesis rejects when
`|Y| < k` (Lehmann & Romano, *Testing Statistical Hypotheses*, 3rd ed.,
Thm 3.7.1, symmetric case), so `P_G(|Y| < k)` bounds `P(C)`. ∎

**Link to RSR.** This is the three-way-verdict version of RSR Prop. 8(b):
there, power is capped by baseline precision; here, the share of decided
verdicts is capped by `σ` relative to the distance of `G` from `±τ`. Plugging
in each unit's full-data gap gives an estimated ceiling for W1: the part of the
42% that no valid method could resolve with these items.

The ceiling at `a = α = 0.10` bounds every procedure in this document that
keeps per-unit error at most 10% (which every FWER-10% procedure does). It
does not bound the FVR procedure, whose per-unit error is not capped at 10%.

---

## 7. Verdicts against an unseen, set-valued reference (NEW, proven; extends RSR Prop. 8(c))

The old version may be gone (deprecated API). Then its score is known only as a
set: an old record (RSR Route 3), a cohort-based set (Route 2) or a published
score with an error bar.

**Definition N6.** Let `J = [r_lo, r_hi]` contain the old accuracy `p_old`
with probability at least `1 − α_J`. Let `Ŷ` estimate the new accuracy with
standard error `s`. Run the single-unit rule at level `a` on `Y(r) = Ŷ − r`
and declare a verdict only if it is the same for every `r ∈ J`:
- **D** if `Ŷ − r_lo < −τ − c_a s`;
- **I** if `Ŷ − r_hi > τ + c_a s`;
- **C** if `Ŷ − r_lo < τ − z_a s` and `Ŷ − r_hi > −τ + z_a s`;
- **U** otherwise.

(`c_a` is computed with `r = τ/s`. The rule uses only the new version's own
sampling error, so `s` here is unpaired.)

**Theorem N6.** Under A1 for `Ŷ`, `P(wrong verdict) ≤ a + α_J`, whatever the
dependence between `J` and `Ŷ`.

*Proof.* As in RSR Prop. 8(c): on `{p_old ∈ J}`, a wrong verdict for all `r`
in `J` is in particular wrong at `r = p_old`, where `Y(p_old) ~ N(G, s²)` and
Claim 2 gives probability at most `a`. Add `P(p_old ∉ J) ≤ α_J`. ∎

**Budget split (RSR Prop. 6(b)).** Pre-registered: `a = α_J = α_unit/2`.

**What this does and does not fix in W4.** It gives the unseen-reference case
an error guarantee. Testing it with a Route 3 record (old score measured once,
on different items, never re-run) is possible on LLMDrift. Testing Route 2
recovery (reference rebuilt from a cohort of other models) needs a cohort of
version pairs (Epoch or Open LLM Leaderboard). Those hosts are blocked in this
session, so that test is **not** run here.

---

## 8. What is deliberately not claimed

- Nothing here makes point estimates more accurate. W5 stays a non-claim.
- The proofs are self-reviewed. W3 is unchanged until an outside reader checks
  them. Lemma N3 is now proven in every case
  (2026-12-12), but that proof is self-reviewed too.
- Plug-in `σ̂` makes every "exact" statement approximate (CLT level), as in
  earlier specs.

## References

- Benjamini, Y. & Yekutieli, D. (2005). False discovery rate–adjusted multiple
  confidence intervals for selected parameters. *JASA* 100, 71–81.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure.
  *Scand. J. Statist.* 6, 65–70.
- Lehmann, E. L. & Romano, J. P. (2005). *Testing Statistical Hypotheses*,
  3rd ed., §3.4 (Karlin–Rubin) and Thm 3.7.1.
- Šidák, Z. (1967). Rectangular confidence regions for the means of
  multivariate normal distributions. *JASA* 62, 626–633.
- RSR paper: Props. 6(b), 8(b), 8(c); Definition B (verdict layer).
