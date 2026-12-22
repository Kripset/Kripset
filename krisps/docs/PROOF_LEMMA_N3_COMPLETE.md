# Lemma N3, case C(iii): proof of the remaining subcase

**Status:** proven here; self-reviewed, not externally reviewed. Closes the one subcase that
`NEW_MATHS.md` §4 first tagged as a conjecture. With it, Theorem N3 (clear-then-share keeps the family
error at or below α) is proven under A1 and A4.

**Claim.** Take σ = 1, |G| ≤ t, t > z_ℓ, 0 < ℓ ≤ a ≤ 1/4. Then
`e(a) − e(ℓ) ≤ a·P(U(ℓ)) + aℓ`.

**Proof.** Put `u = t − G ≥ 0` and `v = t + G ≥ 0`. By symmetry take G ≥ 0, so `v ≥ t > z_ℓ`.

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

**Numerical check** (`check_subcase3.py`): 2.4 million grid points. The lemma and each step hold;
the largest excess of any step is 8 × 10⁻¹⁷, which is rounding.
