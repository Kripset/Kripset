# Pre-registration: error level comparison (written 2026-12-11, before any run at these levels)

- **Question:** at family-wise levels α ∈ {0.01, 0.05, 0.10}, which level
  "holds up best"?
- **Procedure:** the direct three-way test with paired σ, as in spec v2.1.
  - Per capability the level is `α/K`, with K = 8 tasks on LLMDrift. This is
    the same Bonferroni scheme as study 2.
  - τ = 0.02.
  - 200 random half-splits: one half produces the verdict, the other half is
    the truth.
- **Comparators at each level:** the interval rule (paired and unpaired) and
  the direct test (unpaired).
- **Metrics, for each level and method:**
  1. **Decided share.**
  2. **Observed wrong-verdict rate.** Reported with a 95% Wilson upper bound.
  3. **Validity:** whether that upper bound is at or below the nominal limit.
     The limit is `α` family-wise. Per unit it is `α/K`.
  4. **Error gap:** nominal limit minus observed error. This measures how
     conservative the procedure is.
- **Decision rule for "holds up best", fixed in advance:**
  1. Discard any level whose validity check (metric 3) fails.
  2. Among the levels that remain, the best is the one with the highest
     decided share.
  3. **Robustness:** also report the per-task minimum decided share and the
     per-task maximum error at each level.
- **Truth caveat:** the truth half is itself a noisy estimate, so the
  "error" here is error against a noisy reference. This caveat applies
  equally to every level.
- **Epoch:** this runs only if per-item logs give held-out truth. If they do
  not, Epoch reports decided share only, with no error rate, and says so.
