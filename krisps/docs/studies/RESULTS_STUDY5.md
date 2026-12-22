# Study 5 results: evaluation-pipeline offsets versus model change (pre-registered in PREREG_STUDY5.md)

- **Data:** LLMDrift, using the raw answers.
- **Harnesses compared:**
  - **S** is the authors' strict scorers.
  - **L** is lenient parsers, fixed in advance.
- **Harness offset of a change:** `b = (L_new − S_new) − (L_old − S_old)`.
  It is tested with a paired item-level interval, Bonferroni-corrected over
  8 units.
- **Verdicts:** direct test, paired σ, family-wise α = 0.10, τ = 0.02.

| Task | Family | Strict old→new | Lenient old→new | Harness offset b [95% CI] | Verdict (S) | Verdict (L) |
|---|---|---|---|---|---|---|
| PRIME | GPT-4 | 0.840→0.502 | 0.840→0.511 | +0.009 [0.001, 0.017] | degraded | degraded |
| PRIME | GPT-3.5 | 0.517→0.681 | 0.500→0.761 | **+0.097** [0.061, 0.133] | improved | improved |
| HAPPY | GPT-4 | 0.836→0.352 | 0.858→0.352 | **−0.022** [−0.040, −0.004] | degraded | degraded |
| HAPPY | GPT-3.5 | 0.306→0.482 | 0.312→0.506 | +0.018 [−0.002, 0.038] | improved | improved |
| USMLE | GPT-4 | 0.866→0.821 | 0.863→0.816 | −0.001 | undecided | undecided |
| USMLE | GPT-3.5 | 0.543→0.547 | 0.616→0.628 | +0.007 | undecided | undecided |
| **HOTPOTQA** | **GPT-4** | **0.012→0.378** | **0.455→0.455** | **−0.365** [−0.382, −0.348] | **improved** | **continuous** |
| **HOTPOTQA** | **GPT-3.5** | 0.228→0.140 | 0.382→0.354 | **+0.059** [0.045, 0.074] | **degraded** | **undecided** |

## Pre-registered outcomes

- **P5.1 confirmed.** The harness offset is significant and larger than τ in
  4 of 8 units.
- **P5.2 confirmed.** The verdict changes category in 2 of 8 units.

## Headline finding

GPT-4's HotpotQA "improvement" from 0.012 to 0.378, reported in study 2 and
also in public commentary on LLMDrift, is **entirely a format effect**.

- Under the lenient reader, the March and June versions score the same:
  0.455 and 0.455.
- The March version gave correct but verbose answers, which strict exact
  match scores as wrong.
- This is the RSR forcing offset b in practice. A score change that is
  really a change in how the scorer reads the output, ignored, gives a
  confident and wrong verdict.

## Interpretation and caveats

1. **Neither harness is "truth".** The lenient containment rule can
   over-credit long answers. The pre-registered claim is narrower: these
   verdicts **depend on the harness**, so Krisps must flag them.
2. **Integrity alarm.**
   - A capability verdict is "pipeline-sensitive" when `|b|` is
     significant and larger than τ.
   - Krisps reports both verdicts for such units.
   - Reporting either verdict alone would have misled in 2 of 8 units here.
3. **Study 2 needs a correction.** The HotpotQA level examples cited there
   (0.012→0.378) must carry this flag in the manuscript.
4. **Why it is new.** No current drift or change detector separates
   scorer-format effects from capability change. Krisps can do it, with
   the same error-controlled machinery.
