# Documentation index

## Start here

| Document | What it covers |
|---|---|
| [Why Krisps](WHY_KRISPS.md) | The certified "no change" claim, the three detectors, and tested-vs-targeted model coverage for closed and open-weight models |
| [Source audit](RSR_SOURCE_AUDIT.md) | The RSR equations, Routes 1–3, negative source results, and transfer assumptions |
| [Implemented subset](CANDIDATE_FORMALIZATION.md) | Which equations are in `src/krisps/rsr.py` and what is missing |
| [Experiment plan](EXPERIMENT_PLAN.md) | The validation protocol and gates for any future claim |
| [Gap register](DELIVERABLE_GAP_REGISTER.md) | Current deliverables and what remains before publication |

## Verdicts and detector work

| Document | Status | Notes |
|---|---|---|
| [New verdict maths](NEW_MATHS.md) | Core | Decision p-values, clear-then-share, ceilings, and unseen references |
| [New-maths results](RESULTS_NEWMATHS.md) | Complete for these simulations | Includes the failed Holm hypothesis and caveats |
| [CAFT detector](NEW_DETECTOR.md) | Empirical and partly proven | A guard against scoring artefacts, not a replacement verdict |
| [Detector results](RESULTS_DETECTOR.md) | Complete | CAFT-2 catches induced scoring breaks; it does not reliably catch leaks or swaps |

## Theory and monitoring

| Document | Status | Notes |
|---|---|---|
| [Novelty statement](RSR_NOVELTY.md) | First pass | Not a systematic review |
| [Grounded monitoring](RSR_GROUNDED_MONITORING.md) | Prototype | Provisional under decision D8 |
| [RSR-to-Krisps findings](RSR_TO_KRISPS_FINDINGS.md) | Working analysis | Bridges the source paper and this implementation |
| [Model notes](MODEL.md) | Superseded | Describes the earlier simulator, not RSR |

## Studies

| Document | Contents |
|---|---|
| [Hypotheses](studies/HYPOTHESES.md) | Study hypotheses in one place |
| [Evidence map](studies/EVIDENCE_MAP.md) | Sources, code, result files, run status, and known output gaps |
| [Levels study](studies/RESULTS_LEVELS.md) | False-alarm and decision-rate levels |
| Studies 4–12 | See the pre-registration and result files with matching names in [studies](studies/) |
| [Static Route 2 spec](studies/SPEC_STATIC_ROUTE2.md) | Study 1 protocol |
| [Cohort borrowing spec](studies/SPEC_COHORT_BORROWING.md) | Current cohort-borrowing design |

The corresponding code and small outputs are in [`experiments/real_data`](../experiments/real_data/README.md). That README records which scripts were re-run and which are partial.

## Working manuscript

[The draft manuscript](RESEARCH_MANUSCRIPT.md) consolidates the transfer study, pilot benchmark, and limitations. It is not a publication claim.

## Internal records

The following material is retained for provenance rather than presentation:

- [`revamp`](revamp/) contains the December 2026 repository audit, target layout, migration plan, and reproducibility notes.
- [`rsr_paper_reviews`](rsr_paper_reviews/) contains reviews and reports of the source paper.
- [`artifacts`](artifacts/) contains generated decision ladders, revamp plans, and presentation material.
- [`studies/superseded`](studies/superseded/) contains earlier, rejected designs.

Research decisions live in the top-level [`RESEARCH_DECISIONS.md`](../RESEARCH_DECISIONS.md).
