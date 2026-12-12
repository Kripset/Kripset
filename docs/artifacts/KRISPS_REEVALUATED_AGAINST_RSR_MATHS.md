# Krisps reevaluated against the full RSR maths

Dec 11, 2026 · @nelson

Read-only analysis. No code, repo or data was changed. Sources: the RSR paper (`RSR_1_Existing_Format.docx`, Propositions 1 to 8, Theorems R1 to R3), THEOREMS v3 to v6 and IDEAS\_v6 (as uploaded to the project), REPORT and REVIEW v3 to v6, PREREG\_v6\_fix, the [RSR maths summary page](https://assistant.ai/artifact/YCKqhW6vR6E1ZxQ8avVHoq), the Krisps repo on GitHub `main`, `RSR_NOVELTY.md`, the cohort-borrowing spec v2.1, `PROOF_AUDIT.md`, the cleanup audit and study 1 to 3 outputs. Nothing below is a new equation unless it is marked **derived here, needs approval**.

## The short version

1. Most of Krisps' estimator code matches the source paper more closely than the earlier audit could show. The "offset-aware set" that was flagged as a repo invention is Theorem R2(a) of the paper, and the projection step is Proposition 6(g). Two divergences remain in `rsr.py` and both are fixable.
2. Definition B is still the right bridge, and the paper already contains its error calculus (Proposition 8(c) plus Proposition 6(b)). But one claim in it is wrong: a **valid** verdict carries no error guarantee. Only **invalid** verdicts do. That needs a fix before anything is implemented.
3. The real-data "win" in study 2 never exercises RSR's hard problem. Both versions of GPT were observed directly, so there was nothing counterfactual to recover. Theorems M and M\* say exactly where RSR earns its keep in monitoring: when the old version can no longer be run and the only memory of it sits in a forgetting baseline.
4. The 10% / 5% / 1% runs should go ahead, but the comparison they were pre-registered to answer ("which level holds up best") cannot be answered by those data at 1%. They need a design change.

## 1. What matches, what diverges, what is new

### Matches the source

| Krisps item | Source in the paper | Note |
| --- | --- | --- |
| `m0 = -A^-1 g`, `ma = -A'^-1 g'`, master identity | Assumptions A1, A2; Proposition 1(a), (b) | Exact match |
| Norm-class set and ellipsoid (`norm_bounded_reference_set`) | Propositions 2 and 3 | Exact match, threshold ξ < 1 |
| Route 2 centred estimate and set | Theorem R2(a) | Match. The audit called this "source" already |
| "Offset-aware" set `‖(A'−D̄)m + (g'−b̄)‖ ≤ ε‖m‖ + β` | **Theorem R2(a), the set S\_c** | Previously flagged as a repo extension. It is in the paper, with the offset |
| Splitting α between the two spread bounds | Proposition 6(b), union bound | A special case of the paper's channel calculus |
| Split-conformal order statistic | Proposition 6(f), channel K3 | Match |
| Route 1 known-basis extrapolation | Theorem R1 (special case) | Match |
| Route 3 slab channels, summed miss probability | Theorem R3(b), (d) | Match |
| `Ellipsoid.project` | **Proposition 6(g)** | Previously labelled "tooling, not RSR". The paper proves the error-never-increases property, so it is RSR theory |

### Diverges from the source (in `rsr.py` on `main`)

- **Radius of the offset set.** The code bounds ‖m‖ ≤ (‖g\_c‖ + β)/(σ\_c − ε), a ball around the origin. The paper gives ‖m − m\_c‖ ≤ (ε‖m\_c‖ + β\_c)/(σ\_c − ε), a ball around the centred estimate. Both are valid. The paper's is much tighter, and it is the one that should be tabulated. The earlier review's "loose ball" warning is explained by this.
- **Hurwitz requirement.** The code refuses the offset set unless A' − D̄ is Hurwitz. The paper only needs it invertible and says explicitly that A\_c need not be Hurwitz (Scope of Proposition 3). The code is stricter than the theory and will reject legitimate cases.
- **No estimation-error widening.** Proposition 6(f) widens the conformal radius by δ\_Δ when alterations are estimated rather than known, and the miss probability becomes α + β. The code takes the radius as given. On known-truth benchmarks this is fine; on any estimated cohort it under-states the miss probability.

### In the source but missing from Krisps

Residual-centred Route 2 with shrinkage (Theorem R2(b)), preserved structure and its learning bound (Propositions 4 and 5), the reconstruction horizon and alteration number Ψ (Proposition 7), and the detection result (Proposition 8). Proposition 8 matters most for Krisps, see section 2.

### New in Krisps (not in the source)

- Definition B and C1 to C3 (the monitoring layer).
- The closed form sup/inf of wᵀm over the ellipsoid. Standard convex algebra, correct, but not in the paper.
- Static Route 2 on benchmark score vectors (study 1). Approved in chat, not yet recorded in `RESEARCH_DECISIONS.md`.
- The cohort-borrowing spec: FAB intervals (Pratt 1963, Yu and Hoff 2018) and the three-way TOST verdict with paired errors. These are standard published statistics wrapped in Definition B. Neither uses any RSR equation.
- Undocumented benchmark generator constants in `rsr_benchmark.py`. Unchanged by the new sources. They are Krisps' own choices.

## 2. Is Definition B still the right bridge?

**Yes, with one correction and one change of emphasis.**

### The paper already supplies the error calculus

Proposition 8(c): a test that rejects only when the observation is far from *every* point of a set J containing m₀ with probability 1 − α\_J has size at most nominal plus α\_J. Proposition 6(b): channels combine by the union bound with no independence needed. Together these are Definition B's "each verdict inherits S\_t's miscoverage, joint verdicts add". So that part is source-grounded, not new. The novelty statement should cite it that way.

### The correction: "valid" is not guaranteed

Definition B says every 0/1 verdict is wrong with probability at most α. That holds for **Valid = 0** (a correct reference is wrongly rejected only if m₀ ∉ S\_t). It does not hold for **Valid = 1**. S\_t is a set, and Proposition 1(d) and Proposition 2 say it contains many candidate references. A wrong reference that happens to sit inside S\_t gets Valid = 1 with no bound on how often. Study 1 shows the size of this on real data: wrong references were rejected only 20% to 28% of the time.

Continuity (C3) does not have this problem, because it is an interval claim: if m₀ ∈ S\_t the true gap is inside the computed interval, so both 0 and 1 verdicts fail only when m₀ ∉ S\_t.

**Recommendation (needs your approval):** restate C1 the way C3 is stated, with a tolerance δ. Valid if every point of S\_t is within δ of r\_t, invalid if no point is, undecidable otherwise. Then both verdicts are guaranteed at α, and Valid = 1 means "close enough, certified" rather than "not refuted". The alternative is to keep the current C1 and rename Valid = 1 to "not refuted", stating that it has no error guarantee.

### The change of emphasis: what Theorems M and M\* say about monitoring

Proposition 1(d) says one post-change observation identifies nothing. Theorem M (h′ = λ(x − h)) says a slow state retains the pre-change level only with error amplified by e^{λT}. Theorem M\* says that in a pool with a finite lifetime L, the pre-change share is exactly zero once T ≥ L, so the old level is not identified at any precision.

Two direct consequences for Krisps (**derived here, needs approval** before it goes in the paper; both are the theorems with a specific survival function, not new maths):

- An **EWMA adaptive baseline** is Theorem M's slow state. After a change T ago, the pre-change level's share in it is e^{−λT}, and recovering the old level from it amplifies noise by e^{λT}.
- A **sliding-window baseline** of length L is Theorem M\* with S(s) = 1 for s < L. Its pre-change share is 1 − T/L, and it is exactly zero after one window. Any degradation is fully normalised after L, provably.

That is the formal content of "resistance to degradation normalisation" in your original plan, and it is a sharper comparator result than anything in studies 1 to 3. C2 resists normalisation only because every S\_t targets the same fixed m₀. It does not re-anchor to the last accepted reference.

It also tells us where Krisps is and is not doing RSR:

- **When the old version can be re-run** (study 2: both GPT snapshots answered the same items), the reference is directly observed. That is Theorem R3(a) with a complete record. There is no identification problem, which is why the method reduced to paired tests. Honest, useful, but not RSR's contribution.
- **When the old version cannot be re-run** (retired model or API, weights changed in place, an agent whose memory or tools drifted, a service whose only history is a rolling dashboard), Theorems M and M\* bite, and RSR's Routes 2 and 3 are the only principled source of the missing information. Study 1 is the only Krisps study of this kind, and it tied, which matches the clinical finding: a cohort beats the population reference only when it is matched (AKI 0.89 with a matched cohort, 0.99 to 1.12 mismatched).

The clinical evidence also predicts the monitoring layer's behaviour: narrow sets came from outside information (an old record or a matched cohort), never from post-change data alone. Krisps should expect frequent ⊥ verdicts when only post-change data exist, and report them.

### Open item C2 now has a clearer answer

The accumulated-drift worry is the wrong risk, provided the target stays the original m₀. The real risks are two. Proposition 7: the set widens with time since the change, so verdicts become ⊥ after the horizon s\_g. And repeated verdicts over time add their α by the union bound, so a monitor checking daily for a year has no joint guarantee unless α is budgeted per window or the bounds are made anytime-valid (your upgrade 2).

## 3. Novelty statement and the 10% / 5% / 1% runs

### `RSR_NOVELTY.md` needs these changes

1. §5 provenance table: move the offset-aware set and the α split to "Source: Theorem R2(a), Proposition 6(b)"; move projection to "Source: Proposition 6(g)"; add Proposition 8(c) as the source of Definition B's error calculus.
2. §4: fix the Valid = 1 guarantee claim (section 2 above).
3. §2 and §6: the source paper calls RSR "a general computational framework", and Proposition 8 already discusses detection against an uncertain baseline. The new contribution must be stated against the paper too: three-valued verdicts with abstention, the anchored update rule, and the capability functional. Not the error calculus.
4. §7 C2: replace "needs a proof against accumulated drift" with the horizon and repeated-testing points above.
5. Add the Theorem M / M\* comparator result for adaptive baselines, once approved.
6. The "gap Krisps fills" claim from study 2 should say plainly that the RSR estimator contributed nothing there.

### The 10% / 5% / 1% runs

No results yet; the runs were still in progress on your Mac when this was written. The design has three problems:

- **The question is mostly answered by construction.** Both proofs (FAB coverage and the three-way test) give per-capability error ≤ α at any α. So "which level holds up best" is a trade-off between share decided and error budget, not a finding. Report it as a curve of share decided against α.
- **At 1% the data cannot check the guarantee.** Study 2 has 16 units (8 tasks × 2 models). With Bonferroni over 8 tasks the per-unit limit at 1% is 0.125%. The 200 resplits reuse the same items, so they are strongly correlated, and the "truth" is a noisy held-out half. Label noise in that half will exceed 0.125%, so apparent violations at 1% will be artefacts and apparent compliance will be uninformative. Verify control with the exact check already in `verdict_check.py`, and use the real data only for share decided.
- **None of the levels tests any RSR equation.** To test RSR, add an arm where the old version is treated as not re-runnable: recover its scores from the Epoch cohort (Route 2) or from an archived aggregate (Route 3), against a population-average comparator. That mirrors the clinical Route 2 / Route 3 / Kreg design and is where the theorems make predictions.

Also adopt the clinical pre-registration discipline from PREREG\_v6\_fix for these runs: code hashes, a fixed seed scheme and a deviations log. The current Krisps pre-registrations have none of these.

## 4. The repo audit's blocked items, now

| Blocked item | Before | Now |
| --- | --- | --- |
| Source documents not available | Audit blocked | **Partly unblocked.** The paper is in project files. But the repo audit read `RSR_2_Native_Word_Equations (1).docx` and `PROTOCOL.md`; the project has `RSR_1_Existing_Format.docx` (created 5 Dec 2026). Same title, possibly a different version. `PROTOCOL.md` is still missing. THEOREMS, CLAIM\_A\_EXACT, IDEAS\_v6 and PREREG v3 to v5 are only in the uploads folder under id names. None is in the repo |
| Offset-aware set needs approval | Treated as repo extension | **Resolved as source** (Theorem R2(a)). Two code fixes still needed: the radius and the Hurwitz check |
| Which equations are approved | None recorded | Can now be built: an equation register keyed to paper section numbers. Still nothing recorded in `RESEARCH_DECISIONS.md` |
| Benchmark generator constants | Undocumented | Unchanged. The sources don't cover them |
| No tests on `rsr.py` | Open | Unchanged. The tests could now assert the paper's own identities and its Table C4 checks |
| Definition B approval | Pending | Still pending, now with the C1 fix to decide |
| Real-data study files in a temporary folder on your Mac | At risk | Unchanged and still at risk of deletion on reboot |

## Decisions for you

1. **C1 validity.** Decided 11 Dec 2026: C1 gets a tolerance δ. Valid if every point of S\_t is within δ of r\_t, invalid if none is, undecidable otherwise. Still to be written into RSR\_NOVELTY.md and RESEARCH\_DECISIONS.md.
2. **10% / 5% / 1% runs.** Re-frame as a share-decided curve with exact error checks, and add a not-re-runnable arm that tests Route 2 and Route 3 (recommended), or keep the pre-registration as written and report that 1% cannot be checked.
3. **Theorem M / M* comparator result.*\* Approve it as the formal basis for "resistance to degradation normalisation" (recommended), so it can go into the novelty statement and paper.
4. **Source version.** Confirm whether `RSR_1_Existing_Format.docx` is the same paper as `RSR_2_Native_Word_Equations (1).docx`, and upload `PROTOCOL.md`.

## Limits of this review

Theorems M and M\* were checked through the THEOREMS files and the summary page, not re-derived here. The Proposition 8(c) link and the Valid = 1 counterexample follow directly from the definitions but have not been independently audited. The sliding-window and EWMA statements are specialisations of the theorems written for this review.
