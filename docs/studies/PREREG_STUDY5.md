# Study 5 pre-registration: separating evaluation-pipeline offsets from model change

**Written:** 2026-12-12, before any lenient scorer was run on the data.

**Source:** this study tests the RSR forcing offset b (Prop. 1(b), Theorem
R2(a)).

- In RSR, an observed change is a mix of a structural alteration Δ and an
  offset b. Ignoring b breaks coverage.
- In Krisps, a measured capability gap mixes two things: a real model
  change, and a **harness offset**. The harness offset comes from how the
  scorer reads each version's output format.

## Setting

- **Data:** LLMDrift. The version changes are GPT-4 0314→0613 and GPT-3.5
  0301→0613. Raw answers are available.
- **Harness S (strict):** the authors' published scorers, as reimplemented
  in study 2.
- **Harness L (lenient):** fixed in advance, reading the same raw answers:
  - **PRIME:** the last standalone "yes" or "no" in the answer
    (case-insensitive), with or without brackets.
  - **HAPPY:** the last integer 0–9 in the answer, with or without
    `\boxed{}`.
  - **USMLE:** the last option letter A–E in a pattern such as "(X)",
    "answer is X" or "answer: X".
  - **HOTPOTQA:** correct if the normalised reference answer is contained in
    the normalised answer.
  - **Other tasks:** ARC, LEETCODE, OPINIONQA and SENSITIVEQ are excluded.
    Their scores are not re-derivable from the answer text (they come from
    code execution or from fields the authors computed), or exact match is
    already the only sensible rule.
- **Definitions:**
  - Offset per version: `b_v = score_L(v) − score_S(v)`.
  - Harness offset of the change: `b = b_new − b_old`.
  - Strict gap: `G_S = G_L − b`.

## Predictions

- **P5.1.** For at least one of the 8 units (task × family), the harness
  offset `b` is significant.
  - The test uses a paired item-level 95% interval for
    `(L_new − S_new) − (L_old − S_old)`, Bonferroni-corrected over 8 units.
  - The interval must exclude 0, **and** `|b| > τ = 0.02`.
- **P5.2.** At least one unit's study-2 verdict, made with the direct test
  and paired σ at family-wise α = 0.10, **changes category** between
  harness S and harness L.
- **P5.3 (integrity alarm).** Any unit for which P5.1 fires is reported as
  "pipeline-sensitive". The Krisps report must then show both verdicts
  rather than one.

## Reporting and interpretation

- **Reported for every unit:** `b_old`, `b_new`, `b`, its interval, and the
  verdicts under S and under L.
- **No winner is declared between S and L.** The point is that a verdict
  which depends on the harness must be flagged.
- **If P5.1 fails everywhere:** the observed LLMDrift changes are robust to
  harness choice. That is also a reportable and useful result.
