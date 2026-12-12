# Study 10 results: which benchmark to run first

**Pass.** 131 consecutive-release pairs from 13 organisations (Epoch, real scores).

| Order | Verdict from the first benchmark (pairs) | Same, averaged by organisation | p vs Krisps rule |
|---|---|---|---|
| **Krisps value rule** | **67.9%** | **65.0%** | |
| Smallest error bar first | 67.2% | 64.2% | 0.375 |
| Random | 41.6% | 36.1% | 0.0002 |
| Most popular first | 29.0% | 22.4% | 0.0005 |

- The rule learns only from other organisations. It usually starts with SimpleQA Verified or MATH
  Level 5. Popularity nearly always starts with GPQA Diamond.
- **It does not beat the simple "smallest error bar" rule on the main outcome.** Over all stopping
  points it does (28.6% against 26.5%, p = 0.014), but that comparison was not a pass rule.
- It does not raise the share decided once every benchmark has been run. It gets verdicts sooner.
- No held-out truth exists here, so no error rate is claimed. Error bars are unpaired.
- Pairs are consecutive releases by one organisation, not always versions of the same product.
