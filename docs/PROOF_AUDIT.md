# Proof audit: upgrade 1 (spec v2.1)

- **Date:** 2026-12-11
- **Audited file:** `SPEC_COHORT_BORROWING.md`, sections "Guarantee and proof"
  and "Direct three-way verdict test"
- **Type of audit:** this is a **self-review**, not an independent audit. It
  re-derives every step from the definitions, adds numerical checks, and
  compares against the source paper.
- **Outside check still needed:** an independent check, by a human referee or
  a separate review, is still recommended before submission.

## Claim 1: FAB interval, exact coverage for every capability

**Claim card**

- **Setup:** fix one unit `u`, with true gap `G_u = θ ∈ ℝ`.
- **A1:** `Y | θ ~ N(θ, σ²)`, with `σ > 0` known.
- **A3:** the cohort values `(μ, τ²)`, with `τ² > 0`, are independent of `Y`
  given `θ`.
- **Interval:** `C(Y) = {θ' : Y ∈ A(θ')}`, where
  - `A(θ') = (θ' − σ z_{1−αw(θ')}, θ' − σ z_{α(1−w(θ'))})`;
  - `w(θ') = g⁻¹(2σ(θ' − μ)/τ²)`.
- **Conclusion:** `P(θ ∈ C(Y) | θ) = 1 − α` for every `θ`.

**Verdict:** proved as written, under A1 and A3.
- Exactness depends on σ being known and Y being exactly normal.
- With a plug-in σ̂ and bounded accuracy scores, the guarantee becomes
  approximate (CLT-level). The manuscript must say "exact under A1".

**Dependency graph and obligations**

| # | Step | Kind | Status |
|---|---|---|---|
| 1.1 | `g` is continuous and strictly increasing on (0,1), and maps onto ℝ, so `g⁻¹` exists | internal: `Φ⁻¹(αw)` increases, `Φ⁻¹(α(1−w))` decreases, and the limits are ∓∞ | passed |
| 1.2 | Given θ and A3, `w(θ)` is a constant in (0,1) | internal | passed |
| 1.3 | `θ ∈ C(Y) ⇔ Y ∈ A(θ)` | definition of `C` (test inversion) | passed |
| 1.4 | `P(Y ∈ A(θ)) = Φ(z_{1−α(1−w)}) − Φ(z_{αw}) = 1 − α` | internal: recomputed, with signs checked using `−z_p = z_{1−p}` | passed |
| 1.5 | The set `A(θ)` is non-empty | it needs `αw < 1 − α(1−w)`, which is `α < 1` | passed |
| 1.6 | Endpoints are open rather than closed | Y is continuous, so the difference has probability zero | passed |
| 1.7 | `C(Y)` is an interval, with endpoints given by the two fixed-point equations | external: Yu & Hoff 2018, Lemma 2.2, which needs `w` continuous and nondecreasing | passed, checked against the paper text (arXiv 1612.08287, §2.1) |
| 1.8 | Each endpoint equation has exactly one root | internal: `θ − Y − σ z_{1−αw(θ)}` is strictly increasing, because `z_{1−αw}` falls as `w` rises; the same holds for the lower endpoint | passed (not stated in the spec; added below) |
| 1.9 | A random `(μ, τ)` does not break the claim | the coverage holds conditionally on `(μ, τ)`, so it holds after averaging over them | passed |
| 1.10 | A3 holds on the real data | assumption: residual dependence through shared benchmark items | **conditional**; spec check 3 tests it |
| 1.11 | Bayes-optimal width | external (Prop. 2.1); not needed for validity | out of scope |

**Error found: a false side-claim.**

The spec's "Behaviour" bullet says that far from the cohort centre, the
interval widens "up to `Y ± z_{1−α} σ_u` on one side". **This is false.**

Numerical check (`audit_checks.py`, check A): with σ = 1 and α = 0.10, the
FAB width keeps growing as Y moves away from μ. The standard z-interval width
is 3.29 for comparison.

| | Y = 0 | Y = 1 | Y = 2 | Y = 4 | Y = 8 | Y = 16 |
|---|---|---|---|---|---|---|
| τ = 0.5 | 2.56 | 2.56 | 3.22 | 4.98 | 8.54 | ≥ 9.68 |
| τ = 1 | 2.56 | 2.66 | 3.12 | 4.38 | 7.04 | ≥ 9.68 |
| τ = 2 | 2.79 | 2.85 | 3.01 | 3.52 | 4.80 | 7.47 |

- The value at Y = 16 is a lower bound only. The solver limits `w` to at
  least about `e⁻⁶⁹⁰`.
- An asymptotic argument agrees: for `w → 0`, `z_{1−αw} ≈ |g(w)|`, which
  grows linearly in `|θ − μ|`. So the width grows roughly in proportion to
  `|Y − μ|·2σ²/τ²`, without limit.
- **Effect:** coverage is not affected. Only the interval length is.
- **Fix:** replace the bullet with: "Far from the cohort centre the interval
  widens without bound. A very atypical capability gets an honest but long
  interval."
- The verdict no longer uses the FAB interval (v2.1 uses the direct test),
  so no verdict result depends on this claim.

**Coverage at each fixed θ by simulation** (check B): see the results section at the end. Every value is within Monte Carlo error.

## Claim 2: three-way verdict test, wrong-verdict rate at most α for every capability

**Claim card**

- **Setup:** A1 with σ > 0, τ ≥ 0, and `c = c(τ/σ)` the root of
  `Φ(−c) + Φ̄(2τ/σ + c) = α`.
  - The spec's `max{…}` is redundant, because the two terms are equal by
    symmetry.
- **Rule:**
  - **D** (degraded) if `Y < −τ − cσ`;
  - **I** (improved) if `Y > τ + cσ`;
  - **C** (continuous) if `|Y| < τ − z_{1−α} σ`;
  - **U** (undecided) otherwise.
- **Truth labels:** degraded if `G < −τ`, improved if `G > τ`, continuous
  otherwise.
- **Conclusion:** `P(wrong verdict | G) ≤ α` for every `G ∈ ℝ`.

**Verdict:** proved as written, under A1. The same caveat about plug-in σ
applies.

| # | Step | Kind | Status |
|---|---|---|---|
| 2.1 | `c` exists, is unique, and satisfies `z_{1−α} < c ≤ z_{1−α/2}` | internal: the left side falls in `c`, from `1/2 + Φ̄(2r) > α` towards 0. At `z_{1−α}` it equals `α + Φ̄(2r + z) > α`; at `z_{1−α/2}` it is at most `α/2 + α/2` | passed |
| 2.2 | The regions D, I and C do not overlap | `c ≥ 0`, and C lies strictly inside `[−τ, τ]` | passed |
| 2.3 | For `|G| ≤ τ`, the wrong set is `{|Y| > τ + cσ}`, and its probability rises with `|G|` | internal: a standard property of the folded normal | passed |
| 2.4 | The maximum is at `G = ±τ` and equals α | by the definition of `c` | passed |
| 2.5 | For `G < −τ`, the wrong set `C ∪ I` lies inside `{Y > −τ + z_{1−α}σ}` | needs `τ + cσ ≥ −τ + z_{1−α}σ`, which holds since `c ≥ z_{1−α}` and `τ ≥ 0` | passed |
| 2.6 | `P(Y > −τ + zσ | G) = Φ̄(z + (−τ − G)/σ) ≤ α` when `G < −τ` | internal | passed |
| 2.7 | The case `G > τ` | mirror image of 2.5 and 2.6 | passed |
| 2.8 | At the boundary `G = −τ`, which counts as continuous | handled by case 2.3, since `|G| ≤ τ` includes it | passed |
| 2.9 | The exact grid check matches | `verdict_check.py`: worst case 0.1000 over 2,401 values of G, for τ/σ ∈ {0.5, 1, 2, 4} | passed (a numerical check, not a proof) |

**Implementation defect, not a proof defect.**

- `verdict_llmdrift.py` returns the point label when the paired standard
  deviation is 0 (all item differences identical). That case falls outside
  A1, which needs σ > 0, so the proof does not cover it.
- **Fix:** return "undecided" when σ̂ = 0, or use a variance floor. Then
  re-run the exploratory numbers.

## Claim 3: "the cohort cannot sharpen the verdict" (negative result)

**Verdict:** correct only after a stated restriction.

- Each directional claim needs `P(D | G = −τ) ≤ α`, which forces
  `c_L ≥ z_{1−α}`. The same holds for `c_U`.
- When `τ/σ ≳ 1`, the shared value `c` already equals `z_{1−α}` to three
  decimals, so a prior has no room to help. This step passed.
- When `τ/σ` is small, `c` exceeds `z_{1−α}`. A prior can then lower the
  favoured side's threshold by at most `c(τ/σ) − z_{1−α}`. Examples: 0.057
  at `τ/σ = 0.5`, and 0.002 at `τ/σ = 1`.
- The phrase "no prior can improve it" must therefore be restricted.
- **Safe statement:** within this family of threshold rules, the cohort can
  lower a directional threshold by at most `c(τ/σ) − z_{1−α}`. That amount
  is negligible once `σ ≤ τ`.
- The UMP argument (Karlin–Rubin, which uses the monotone likelihood ratio
  of the normal family) covers each one-sided claim taken alone. It does not
  by itself cover the joint three-way rule. This is noted as a gap in
  generality, not as an error.

## Required spec edits

1. Replace the false bullet about FAB width, as described above.
2. Add step 1.8 (each endpoint equation has a unique root) to the proof.
3. Simplify the definition of `c` to the single equation.
4. Restrict the wording of the negative result.
5. Fix the σ̂ = 0 branch, then re-run the exploratory table.
6. State everywhere that "exact" means exact under A1. On real data the
   guarantee is approximate (CLT), and A3 remains conditional until check 3
   is run.

## Results: coverage at each fixed θ (check B)

With τ = 1, σ = 1, μ = 0 and 500 draws for each θ, the Monte Carlo standard error is 0.013.

| θ | Coverage |
|---|---|
| 0 | 0.920 |
| 1 | 0.906 |
| 3 | 0.886 |
| 6 | 0.918 |

- All four values are within 1.5 standard errors of the 0.900 target.
- The run at θ = 12 was stopped because it was too slow: root-finding in the
  far tail is expensive.
- This is a sanity check only. The proof is what carries the claim.
