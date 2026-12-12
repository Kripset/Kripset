# Upgrade 1: cohort-borrowing verdicts, per-capability guarantee (spec v2 for approval)

**Status:** proposed 2026-12-11. v2 replaces v1, which the owner rejected
because v1 guaranteed coverage only on average. Nothing is coded until the
owner approves.

## Idea in one paragraph

Study 2 judged each capability of a new version on its own test items. When
there were too few items, it abstained. Many earlier version changes are
public, and they show how capabilities typically move when a model is updated.
This is the RSR Route-2 idea: a cohort of past alterations informs the current
one. v2 uses the cohort only to decide *where to place* each capability's
interval. It never uses it to decide *how much error* the interval may have.

As a result, the 10% error limit holds for **every single capability**,
including one that behaves unlike its cohort. When the cohort is informative,
intervals get shorter and more capabilities are decided. When it is not, the
interval gets wider, which means more "undecided" verdicts but never more
wrong ones.

## Objects

- **Unit:** `u = (j, k)` is one version change `j` on capability (benchmark)
  `k`.
- **True gap:** `G_u = acc_new − acc_old`.
- **Estimate:** `Y_u = Ĝ_u`, with standard error
  `σ_u = sqrt(se_old² + se_new²)`.
  - **A1:** `Y_u | G_u ~ N(G_u, σ_u²)`, with `σ_u` treated as known.
  - A1 holds by the CLT for benchmarks of about 100 or more items.
  - For smaller benchmarks, the FAB *t*-interval (Yu & Hoff 2018, §2.2) is
    the drop-in replacement. It is out of scope for v2 and will be reported
    as a limitation.
- **Cohort prior for capability `k`:** `N(μ_k, τ_k²)`.
  - It is fitted by moments only from changes in **other model groups**:
    - `μ_k = mean Ĝ`;
    - `τ_k² = max(mean((Ĝ − μ_k)² − σ²), τ_min²)`.
  - **A3 (independence):** `(μ_k, τ_k)` is independent of `Y_u`.
  - This is met by construction for the model's own noise, because the target
    model group is excluded.
  - One residual link remains. Old and new versions of different models are
    scored on the same benchmark items. Taking differences cancels most of
    it, and §Checks tests what is left.
- **No exchangeability assumption is needed for validity.** v1's A2 is
  dropped. Exchangeability now affects only how short the intervals are.

## Interval: FAB *z*-interval

This is Pratt (1963) in the form given by Yu & Hoff (2018, *Biometrika*,
arXiv 1612.08287, §2.1, Prop. 2.1 and Lemma 2.2). It was verified against the
paper text.

- **Spending function:**
  - `g(w) = Φ⁻¹(α w) − Φ⁻¹(α (1 − w))`, for `w ∈ (0, 1)`;
  - `w_u(θ) = g⁻¹( 2 σ_u (θ − μ_k) / τ_k² )`.
  - `w_u` is continuous and strictly increasing in `θ`.
- **Interval:** `C_u(Y) = (θ_L, θ_U)`, which solve:
  - `θ_U = Y + σ_u Φ⁻¹(1 − α w_u(θ_U))`;
  - `θ_L = Y + σ_u Φ⁻¹(α (1 − w_u(θ_L)))`.
  - These are two one-dimensional root-finds, and each is monotone.
- **Behaviour (corrected after the proof audit):**
  - When `Y` is near the cohort centre `μ_k`, the interval is shorter than
    `Y ± z_{1−α/2} σ_u`.
  - Far from the centre, the interval gets wider without bound. A very
    atypical capability therefore gets an interval that is honest but long.
  - Coverage is unaffected (see `PROOF_AUDIT.md`).
  - Each endpoint equation has exactly one root, because
    `θ − Y − σ_u z_{1−αw(θ)}` is strictly increasing.
- **Verdict:** Definition B continuity, unchanged, applied to `C_u`:
  - degraded if `θ_U < −τ`;
  - improved if `θ_L > τ`;
  - continuous if `C_u ⊂ [−τ, τ]`;
  - otherwise undecided.

## Guarantee and proof

**Claim.** Assume A1 and A3. Then for **every** unit `u` and **every** value
of its true gap `G_u`:

`P( G_u ∈ C_u(Y_u) | G_u ) = 1 − α`, exactly.

As a consequence, `P(wrong verdict on u | G_u) ≤ α` for every unit.

**Proof.**
1. Fix `θ = G_u`. Because of A3, `w = w_u(θ)` is a fixed number in `(0, 1)`
   that does not depend on `Y_u`.
2. By construction, `θ ∈ C_u(Y)` if and only if `Y ∈ A(θ)`, where
   `A(θ) = (θ − σ_u z_{1−αw}, θ − σ_u z_{α(1−w)})`. This is the
   test-inversion identity (paper eq. 3).
3. With `Z = (Y − θ)/σ_u ~ N(0, 1)` and `−z_p = z_{1−p}`:
   `P(Y ∈ A(θ)) = P(z_{αw} < Z < z_{1 − α(1−w)}) = (1 − α(1−w)) − αw = 1 − α`.
4. This holds for every `θ`, so no average over units is involved.
5. By Lemma 2.2 of the paper, `C_u` is an interval, because `w_u` is
   continuous and nondecreasing.
6. **Wrong verdicts.** A verdict of degraded, improved or continuous is wrong
   only if `G_u ∉ C_u`. So the wrong-verdict probability is at most `α`. ∎

**What a bad cohort costs.** The prior enters only through `w_u(·)`, and
step 3 holds for any `w`. A wrong or misleading cohort therefore cannot raise
the error rate. It can only lengthen the interval. This is the property that
v1 (robust EBCI, average coverage) lacked.

**Scope of the guarantee.**
- It is per unit, like study 2. It is not family-wise across all units.
- A family-wise version would use Bonferroni (`α/m`) inside the same
  construction, and that is listed as an option.
- The guarantee rests on A1 with a plug-in `σ_u`. §Checks measures the error
  that the plug-in introduces.

## Addition (v2.1): direct three-way verdict test, and paired errors

The owner approved this addition on 2026-12-11.

### Paired standard error

When the old and new versions answer the same items, the standard error uses
the per-item differences `d_i = x_new,i − x_old,i`:

`σ_u = sd(d) / √n`

This replaces `sqrt(se_old² + se_new²)`.

- A1 then follows from the CLT applied to `d_i`.
- No new assumption is needed.
- It requires per-item logs. LLMDrift has them. For Epoch, this still has to
  be confirmed.

### Verdict as a test, not read off an interval

The verdict has three possible claims, and each one has its own hypothesis
test.

**Claims.**
- **Degraded** if `Y < −τ − c σ`.
- **Improved** if `Y > τ + c σ`.
- **Continuous** if `−τ + z_{1−α} σ < Y < τ − z_{1−α} σ`. This is TOST, the
  two one-sided tests procedure for equivalence.
- **Undecided** otherwise.

**Choice of `c`.** `c = c(τ/σ)` solves

`max{ Φ(−c) + Φ̄(2τ/σ + c), Φ(−2τ/σ − c) + Φ̄(c) } = α`.

- This gives `z_{1−α} ≤ c ≤ z_{1−α/2}`.
- `c → z_{1−α}` once `τ/σ ≳ 1`.
- The interval rule used `z_{1−α/2}` everywhere.

**Proof of per-unit control.** Fix `G`. There are three cases.

1. **`|G| ≤ τ`.** The wrong claims are degraded and improved. Their total
   probability is `P(|Y| > τ + cσ)`.
   - This probability increases with `|G|`.
   - So its maximum is at `G = ±τ`, where it equals `α` by the choice of `c`.
2. **`G < −τ`.** The wrong claims are continuous and improved. Both lie
   inside the event `{Y > −τ + z_{1−α} σ}`, because `c ≥ z_{1−α}`.
   - The probability of that event is at most `Φ̄(z_{1−α}) = α`.
3. **`G > τ`.** This is symmetric to case 2.

So `P(wrong verdict | G) ≤ α` for every `G`. ∎

The exact numerical check is in `verdict_check.py`. The worst case over a
2,401-point grid of `G` is `0.1000` at `α = 0.10`.

### Negative result: the cohort cannot sharpen the verdict

Each directional claim must have level exactly `α` at its boundary
(`G = ∓τ`). The one-sided normal test is uniformly most powerful (UMP) for
that problem, so each one-sided threshold cannot fall below `z_{1−α}`. Within threshold rules, a prior can therefore lower a threshold by at most `c(τ/σ) − z_{1−α}`. That is 0.057 at `τ/σ = 0.5`, 0.002 at `τ/σ = 1`, and effectively zero above that.

- The numerical check confirms this. Moving the error budget towards the
  side the cohort favours lowered the critical value there by less than
  0.01, and raised the other side's from 1.28 to 1.93.
- **Conclusion:** cohort borrowing improves the *reported effect-size
  interval* (FAB). It cannot improve the per-capability *verdict*.
- The verdict gains come from testing directly and from paired errors.
  Beyond that, the only lever left is more items, which is upgrade 2.

### Exploratory result on LLMDrift

This analysis is exploratory, not pre-registered, and uses the study-2
splits.

- The settings are study 2's: the same family-wise budget `α/K = 0.0125`,
  `τ = 0.02`, and 200 splits.
- The comparison uses normal-approximation versions of the rules.

| Rule | Decided | Wrong verdicts |
|---|---|---|
| Interval, unpaired σ | 51.9% | 0.0% |
| Interval, paired σ | 55.6% | 0.2% |
| Direct test, unpaired σ | 53.2% | 0.0% |
| **Direct test, paired σ** | **57.8%** | **0.4%** (limit 1.25%) |

- The gains are concentrated in SENSITIVEQ (13% to 41% decided), LEETCODE
  (55% to 66%) and USMLE (0% to 5%).
- ARC and USMLE stay mostly undecided. Their true gaps sit close to `τ`, and
  the test sets are too small to resolve them. No valid method can decide
  those without more items.
- Output file: `verdict_llmdrift_exploratory.csv`.

## Checks before any claim

1. **Formula check.** Reproduce Yu & Hoff's numerical FAB example to 3
   decimals before using real data.
2. **Coverage by Monte Carlo.** For a grid of true `θ` values, including `θ`
   far outside the cohort (the "atypical capability" case), confirm that
   coverage is `1 − α ± MC error` for each `θ` separately.
3. **A3 residual check.**
   - Recompute each prior with the target's benchmark items replaced by a
     disjoint half, where per-item logs exist.
   - Compare the verdicts with and without this change.
4. **Proof audit.** Run an adversarial proof audit on the proof above before
   it goes into the manuscript.

## Comparators

1. **Study-2 Krisps:** `Y ± z_{1−α/2} σ_u`, with no borrowing. Also compared: the direct test with paired errors, with no borrowing.
2. **v1 robust EBCI:** reported as the average-coverage alternative, to show
   the trade-off.
3. **Parametric EB intervals:** these have a known risk of under-covering.
4. **Naive point comparison.**
5. **ADWIN and Page-Hinkley,** where per-item streams exist.

## Pre-registered hypothesis H3 (revised)

The design uses held-out model groups (leave one group out), with
`α = 0.10` and `τ = 0.02`. FAB-Krisps should:

- **(a)** decide more units than study-2 Krisps;
- **(b)** keep the empirical wrong-verdict rate at or below `α` (plus binomial
  MC error) **in every subgroup**. This includes the most atypical decile of
  units, ranked by `|Ĝ − μ_k| / τ_k`, which is where v1 and parametric EB
  would be expected to fail;
- **(c)** show the largest gain on benchmarks with few items.

H3 fails if (a) or (b) fails, and that will be reported.

## Data (real; CC BY 4.0)

- **Cohort:** the Epoch AI Benchmarking Hub.
  - 77 model groups with at least 2 versions.
  - 71 consecutive version pairs that share at least 3 benchmarks, each with
    a mean score and standard error.
- **Truth:** a held-out half of items from Epoch's per-item Inspect logs.
  Whether these can be downloaded is still to be confirmed.
- **Second test:** LLMDrift, item-level and already downloaded, as an
  out-of-domain check.
- **Effort settings:** pairs that differ only in reasoning-effort setting
  are labelled "configuration change". They are reported separately from true
  updates, and also pooled. This is the default unless the owner decides
  otherwise.

## References

- Pratt, J. W. (1963). Shorter confidence intervals for the mean of a normal
  distribution with known variance. *Annals of Mathematical Statistics*,
  34, 574–586.
- Yu, C. & Hoff, P. D. (2018). Adaptive multigroup confidence intervals with
  constant coverage. *Biometrika*, 105(2), 319–335. arXiv:1612.08287.
- Burris, K. & Hoff, P. D. (2020). Exact adaptive confidence intervals for
  small areas. *Journal of Survey Statistics and Methodology*, 8(2), 206–230.
- Armstrong, T. B., Kolesár, M. & Plagborg-Møller, M. (2022). Robust
  empirical Bayes confidence intervals. *Econometrica*, 90(6), 2567–2602.
  This is the v1 comparator.
