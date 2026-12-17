# Handoff: RSR Paper 2, human baseline recovery

Written 17 December 2026 for a new Assistant project. Upload this file first. It is self-contained, so a new session can start here without the old project.

## 1. Goal and boundary

RSR (Reference State Recovery) asks when a person's disease-free baseline can be recovered after a disease has altered their regulation. On 17 Dec 2026 Nelson split the work into two papers:

- **Paper 1 (stays in the old "RSR" project).** Pure, domain-free identification theory with full proofs for all three routes. There is no physiology and no disease simulation in it.
- **Paper 2 (this project).** RSR applied to human baseline recovery. This covers which route's premises hold in people, what today's assays allow, the disease-by-disease results, the measurement designs and the wet-lab hypotheses.

**Rule for the boundary.** Paper 2 cites Paper 1 by theorem number and does not re-prove anything. A new general theorem belongs in Paper 1, so tell Nelson when one comes up. A result that depends on biology (kernels, assay CVs, onset dating) belongs here.

## 2. Thesis of Paper 2

With today's assays, strict recovery fails in every disease tried. Strict recovery means Route 1 alone (old name "Claim A"). The bottleneck is per-person marker calibration (gain and intercept), not memory. Paper 1 Theorem 4.2 says why: a free calibration imitates the baseline's signature.

Prior-assisted recovery (old name "Claim B") does beat the population reference wherever the person's own data carry information. Prior-assisted means a cohort prior plus the person's own likelihood (Paper 1 Proposition 6.4).

Designs that make the pre- and post-onset loadings orthogonal are the only route to strict recovery that the theory allows with realistic assay error. Stamp and calibrate is one such design. Today they exist only in simulation.

## 3. Paper 1 theorem map (draft 5 of 17 Dec, numbered by section; each route section and Table 2 state "Use when")

| No. | Result | Use in Paper 2 |
|---|---|---|
| Prop 2.2 | Master identity r(m0) = Δm0 + b; error of any candidate system | Every estimator |
| Thm 3.1 | Gauge: one altered state leaves R^p minus one half-line | Why one clinic visit cannot work |
| Prop 3.2 | Norm-class set (Rigal and Gaches 1967; Calafiore and El Ghaoui 2004); (d) bound attained below the stability radius | The fallback set |
| Thm 4.1 | Local identification criterion (Rothenberg 1971 form) | Test for any proposed design |
| Thm 4.2 | Efficient information = loading projected off the nuisance span | Assay CV thresholds, failure of strict recovery |
| Prop 4.3 | Bias from an omitted nuisance | Drifting assay intercept (v6: 0.005 %-pt/day gives about 9.5% bias) |
| Thm 5.1 | Drift: identified set over unknown starts; (c) known law, scale plus one parameter with three visits, linear growth with unknown start not identified, old coordinate gives finitely many candidates (old Theorem R1) | Glucose-insulin Route 1 |
| Thm 5.2 / Cor 5.3 | Angle law; orthogonal loadings optimal | Memory designs |
| Thm 5.4 | Kernel memory: flat path gives no identification, precision falls with the pre-onset share, horizon at L | HbA1c (1 − T/L)², red-cell lifespan |
| Thm 5.5 | Shared gain cancels | Algebra of stamp and calibrate |
| Def 5.6 to Prop 5.20 | Invariants (Subsection 5.3): every strict recovery reads one (Thm 5.8); lasting information only in conservation laws (Thm 5.14); invariant escapes horizon, not calibration (Thm 5.15); clocked elements break the flat path (Thm 5.16); closure plus shared gain (Cor 5.18) | v8 stamp and calibrate = Cor 5.18; v7 red-cell isochron = Thm 5.16 (the v7 corollary itself belongs in Paper 2) |
| Thm 6.1–6.2 | Cohort-centred estimate; shrinkage, mean-shift limit (old R2) | Route 2 |
| Lemma 6.3 | Route 2 limit for any estimator; MSE gain = tr Cov E[m0∣θ′] | Why cohort gains are small |
| Prop 6.4 | van Trees; gain (1 + τ²I)^(-1/2), Gaussian case only | Claim B, computable before data |
| Prop 6.5 | Conformal cohort channel (members' Δ, b known; joint score) | Coverage |
| Prop 7.1 | Counting rule (old R3) | Records and preserved laws |
| Prop 7.2 | Combining channels, coverage 1 − Σα | Reporting |
| Prop 7.3 | Learned preserved law (Wedin bound; needs A0 and a shared preserved space) | Records learned from a cohort |
| Lemma 8.1 | Pooled identification: routes leave free only directions every one of them leaves free; (d) local identification iff efficient information > 0 under constant rank of J and J_ν | Which data combinations to collect |
| Thm 8.2 | Complementary routes; pooled info superadditive; shared nuisance can make two uninformative routes jointly exact | Calibration transfer between patients and the person (assay batch, kernel) |
| Thm 8.3 | Concurrent validation: precision-weighted pooling, agreement statistic chi2 with (K-1)q df, blind to a bias common to all routes; (d) separate specification test with n−d df catches some common biases | Cross-route agreement as the validation claim |
| Thm 8.4 | Two-route mechanisms: 1+2 calibration transfer, 1+3 records plus own data, 2+3 records plus cohort prior | Design of each pair in practice |
| Thm 8.5 | Route 1 alone (rare case, no records, no cohort): works only on a rule fixed in advance; in-span faults undetectable | Rare diseases with no prior record |
| Table 2 | Regime table by which routes identify alone | Paper 2 method section |
| Thm 9.1 | Central thesis assembled (item vii: working together) | Section 2 summary |
| Remark 9.2 | How information is sorted: by unit and by the last time the dynamics could act on it; a convention, not a theorem (Prop 9.3 removed in draft 5) | Why three routes |

Check these numbers against the current Paper 1 before citing, because they move if Paper 1 changes.

## 4. Paper 2 outline

1. The clinical question: adapted, counterfactual and constitutional baselines.
2. The theory in one page. Statements only, each citing Paper 1.
3. Comparators and the win rule. The comparators are K0 (adapted), K1 (population average), K2 (mean shift) and Kreg (healthy-cohort regression on age, sex and weight). A result wins when the median error ratio is below 1, the Holm-corrected signed-rank test passes, and the lower bound of "share closer" is above 50%. The old value plus a level trend is the baseline any claim has to beat.
4. Why the glucose-insulin benchmark failed. Assumption A0 (rates only, b = 0) is false in both published models (forcing offset median 71% of ‖g‖). State this once. G2 gives negative insulin in 18 to 30% of people, so rerun it or add a caveat.
5. Route 1 in people. Cover drift with anchor; HbA1c as kernel memory, with CRLB tables and CV* from THEOREMS_v6_fix.md; and strict recovery ruled out by information bounds for steroid hyperglycaemia, AKI and prostate. For SAF two-visit, the design needs a device CV of about 1% and visits 5 to 10 years apart; today's device is about 5.2%.
6. Designs that make loadings orthogonal.
   - Stamp and calibrate: frozen presentation sample, oral D2O, CGM, and a second sample at day 21 to 42, all in one LC-MS batch. Simulated error is 0.031 to 0.036 against about 0.065 for Kreg. It fails without an onset date (0.074).
   - Isochron: density-fractionated red cells, HbA1c against band 4.1a/4.1b deamidation. Simulated 0.038 at day 42 against 0.066 for Kreg. This is the only result rated High novelty.
   - PSA pulse-chase: needs benign transit of at least 5 days.
7. Route 2 in people (v6 frozen): H2 prostate R2 held narrowly (0.83); H5 steroid R2 held (0.64).
8. Prior-assisted recovery. Exploratory results: steroid 0.54, prostate 0.55 to 0.74, AKI ceiling 0.955. Freeze specs P1 to P5 before running.
9. Route 3 in people: H6 steroid R3 held (0.62). AKI R3 at 0.43 is the strongest result. Acute creatinine kinetics is Route 1 data, not Route 3.
10. What a pilot must measure. H1: one glycation rate for young and old cells. H2: LC-MS label precision of about 5% and 3%. H3: PSA transit times. H4: whether hair holds creatinine. Validate with people who wore a sensor for three months before a planned treatment change, treating the change as a synthetic onset.
11. Limits, stated once. Everything is simulation, and no real-data test has run (PhysioNet, NHANES and CDC were blocked by the proxy).

v6 overall: 24 of 26 predictions held. H1, H3 and H4 of v6 failed.

## 5. Known corrections to carry

- The SAF device CV is about 5.2%, not 3.7%.
- Acute creatinine kinetics is Route 1 with a known-onset anchor. Never call it Route 3.
- The G2 negative-insulin flaw: rerun, or caveat it.
- In the main manuscript the v8 hypotheses H1 to H4 are renamed H10 to H13.
- Prior art conceded: the norm-class ellipsoid and the ξ < 1 threshold are Calafiore and El Ghaoui (2004).
- "Fold-change trap": target-relative effect laws smuggle in a population prior.

## 6. Files to upload into the new project

All of these are in the old project at /mnt/project-files/.

Essential:
- rsr_split/paper1_pure/RSR_pure_theory.pdf (and main.tex), the source to cite; also GitHub medtechNelson/rsr-domain-free-theory (private)
- rsr_split/paper2_human/PAPER2_OUTLINE.md
- rsr_final/latex_source/main.tex, plus the rsr_final/latex_source/figs/ folder (the latest full manuscript, 12 Dec), or rsr_final/RSR.md as a lighter copy
- rsr_final/notes/MODEL_v8.md and rsr_final/notes/ROUTE1_NEW_v8.md (stamp and calibrate, angle law, PSA)
- THEOREMS_v6_fix.md (HbA1c CRLB, assay CV*, horizon tables, prostate bound)
- rsr-briefing/RSR_BRIEFING.md (state as of 12 Dec)

Useful:
- REPORT.md, REVIEW_v3/v4/v5.md, RSR_NOVELTY.md, RSR_applications_summary.md
- The original uploads, if you still have them: PREREG_v3 to PREREG_v6_fix, REPORT_v4 to REPORT_v6, CLAIM_A_EXACT (1).md (the newer one), IDEAS_v6.md, cross_disease_routes.png

## 7. Nelson's style rules

- Write in the "I" voice. Never use "we". No em dashes.
- State limits once, without over-emphasis.
- The abstract must not say strict recovery succeeded, must not say the baseline can't be recovered, and must not carry conflicting benchmark verdicts.
- No Scrinar or MedTech Africa in the competing interests. No "not checked by a human mathematician" line.
- The AI-use line has no drafting clause. Assistant has flagged this as a disclosure risk with most journals.
- Every delivery comes in all formats: LaTeX PDF, docx (LaTeX conversion plus Word layout), md, main.tex, zip, and tracked changes (latexdiff PDF plus a Word redline).
- XeLaTeX installs in the container with `apt-get update && apt-get install texlive-xetex texlive-latex-extra`.
- The author line is "Nelson Dorbo IGBIRIKI".

## 8. Open items

1. Patent search on the isochron and stamp and calibrate, before either paper goes public. Publishing first would block a patent.
2. Papers to obtain: Nakashima 1989, Rácz 1989, Paisey 1984, Rakhimova 1992; read Kontro 2025 in full.
3. Freeze the Claim B specs P1 to P5, then run them.
4. Rerun or caveat G2.
5. Find a wet-lab partner for H1 to H4.
6. Find a real-data test. The Z24 bridge is a domain-free test, so it may suit Paper 1 better.
7. Code: the private repo medtechNelson/Krisps (rsr.py, monitoring.py) has no tests on rsr.py. Its real-data evidence sits in a temp folder (migration step 0, urgent). The public repo is Reference-State-Recovery. The Zenodo DOI is still a placeholder.
8. The PPDTT DPhil is separate and still intended in full.
