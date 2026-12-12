# Krisps decision list

Dec 11, 2026 · @nelson

Seven decisions stand between Krisps and a defensible claim. Five need only your sign-off and can be cleared this week. Two take weeks (real-patient data and an external reviewer), so they should start now. Facts are stated as facts; recommendations are my judgement and marked as such.

## At a glance

Suggested order: 6, 1, 4, 2, 5, 7, 3. Item 6 is mostly uploads and records that take minutes, and the rest depend on it.

| # | Decision | Recommendation | Your action | Effort |
| --- | --- | --- | --- | --- |
| 1 | Is Krisps RSR? | Keep the link, but scope Krisps to models that cannot be re-run | Choose; record Definition B | Minutes |
| 2 | GPT win inflated by abstention | Compare at equal coverage; give the baseline an abstain option | Approve the metric and the baseline's abstain rule | Days |
| 3 | Simulation only | One real dataset for the strongest result (AKI, Route 3) | Approve a validation design; apply for data access | Weeks |
| 4 | 1% / 5% / 10% plan | Fix one level in advance, report all as a curve, add a not-re-runnable arm | Write the level into the pre-registration | Hours |
| 5 | Packaging before maths | Pause public packaging until equations are approved | Say stop; approve an equation register | Minutes |
| 6 | Open gates | Clear them in one sitting; start external review now | Upload, record, approve, find a reviewer | Hours, then weeks |
| 7 | Unasked questions | Write a kill criterion and name a first user before the next run | Write three short answers | An hour |

## 1. Is Krisps RSR, or a verdict test that borrowed the name?

**Problem.** RSR recovers a baseline nobody can observe: a person's disease-free state. Krisps' one real-data win (study 2) observed both GPT versions directly, so nothing counterfactual was recovered and the method reduced to paired tests. Study 1 is the only Krisps study that exercises RSR, and it tied the baselines.

**Options.**

1. Keep the link, narrowed. Krisps claims RSR only where the old version cannot be re-run: a retired model, weights changed in place behind an API, an agent whose tools drifted, a service whose only history is a rolling dashboard. Study 2 is reported as a three-way verdict test, not RSR evidence.
2. Split them. Krisps becomes a standalone three-way verdict test (FAB intervals plus the equivalence test). RSR stays the clinical paper. No shared claim.
3. Keep the current framing, that Krisps demonstrates RSR on LLMs.

**Recommendation: option 1.** Theorems M and M\* give the narrowed claim real content. An EWMA or sliding-window baseline provably forgets the pre-change level, and that is exactly the case where RSR's Routes 2 and 3 have something to add. Option 3 will not survive a reviewer who notices that study 2 needed no recovery. Option 2 is honest, but it throws away the only argument connecting the two projects. If the not-re-runnable arm in item 4 also fails to beat a population comparator, fall back to option 2.

**What you need to do.**

- [ ] Choose option 1 or 2.
- [ ] If option 1: record Definition B, with the δ-tolerance version of C1 you chose on 11 Dec, in `RESEARCH_DECISIONS.md`.
- [ ] Amend the study 2 "gap Krisps fills" claim in `RSR_NOVELTY.md` to say the RSR estimator contributed nothing there.

## 2. The GPT win is inflated by abstention

**Problem.** On GPT-4 and GPT-3.5, March to June 2023, the three-way test was wrong on 0.4% of cases against 12.9% for before-and-after. But it decided only 58% of cases and abstained on 42%. A test that declines the hard cases will look accurate on the cases it keeps. This is also one pair of models.

**Options.**

1. Compare at equal coverage. Give before-and-after the same option to abstain, using a rule fixed in advance, and compare error at the same share decided. Show error against share decided for both methods.
2. Keep the headline and print the 42% abstention beside it.
3. Withdraw the number until more model pairs are tested.

**Recommendation: option 1, and add model pairs before the number appears anywhere public.** Option 2 is technically honest, but readers will take away "thirty times fewer errors" and a reviewer will ask the equal-coverage question first. How the baseline decides when to abstain is a design choice that needs your approval. I am not proposing a formula for it here.

**What you need to do.**

- [ ] Approve error at equal coverage as the primary metric for study 2.
- [ ] Approve the baseline's abstain rule before the comparison is run.
- [ ] List which other public before/after model pairs exist with item-level outputs.

## 3. Almost everything is simulation

**Problem.** Routes 2 and 3 beat the population regression (Kreg) only inside simulators. Several parameters come from abstracts, and person-level spreads are assumptions. Reviews found leaks twice: in v5 the sensor started before the glucose rise, and the treated steroid path returned glucose exactly to the target. No result has been checked on real patients. The network proxy refused physionet.org and wwwn.cdc.gov in every round.

**Options.**

1. Test the strongest result on one real dataset: AKI, Route 3, one old creatinine value (ratio 0.43 in simulation).
2. Publish as a simulation-only methods paper, every result labelled, with a second person rebuilding one simulator from its written spec.
3. Keep adding simulation rounds.

**Recommendation: option 1 for one disease, with option 2 as the interim write-up.** Each new simulation round mostly tests the simulator. Real data has its own catch: the healthy baseline is unobserved in real patients too. The usual workaround is to hold out a measured pre-onset value as the target and ask whether the method recovers it from later data. That validation design must be written and approved before anyone opens the data, or it becomes tuning.

When writing up, use the reviewers' corrections, not the original reports: skin autofluorescence device CV is about 0.052, not 0.037, and the dual-marker AKI identity needs both the volume ratio and the creatinine secretion fraction. `REPORT.md` still drops the second.

**What you need to do.**

- [ ] Choose option 1 or 2.
- [ ] If option 1: approve a held-out-value validation design for AKI Route 3.
- [ ] Apply for credentialed access to a dataset with pre-admission creatinine (for example MIMIC-IV on PhysioNet). The analysis will have to run on your Mac, since this environment cannot reach PhysioNet.

## 4. The 1% / 5% / 10% plan cannot answer its own question

**Problem.** Study 2 has 16 capability units (8 tasks × 2 models). With Bonferroni over 8 tasks, the per-unit limit at 1% is 0.125%, below the label noise of the held-out half, and the 200 resplits reuse the same items. So at 1% an apparent violation is an artefact and apparent compliance tells you nothing. Both proofs already give error at most α at any level, so "which level held best" is a trade-off, not a finding. Picking the winner after seeing results is the post-hoc tuning your own pre-registration rules forbid.

**Options.**

1. Fix one level before looking, report all three as a curve of share decided against α, check error control with the exact check in `verdict_check.py`, and add an arm where the old model is treated as not re-runnable (Route 2 from the Epoch cohort, or Route 3 from an archived aggregate, against a population-average comparator).
2. Keep the pre-registration as written and state that 1% cannot be checked.
3. Drop 1% and run 5% and 10%.

**Recommendation: option 1.** It is the only version that tests an RSR equation at all, and it mirrors the clinical Route 2 / Route 3 / Kreg design where the theorems make predictions. Adopt the PREREG\_v6\_fix discipline too: code hashes, a fixed seed scheme and a deviations log. These runs were in progress on your Mac. If you have already seen any results, the deviations log should say so before a level is chosen.

**What you need to do.**

- [ ] Write the chosen α into the pre-registration, or log that results were seen first.
- [ ] Approve the not-re-runnable arm.

## 5. Packaging is running ahead of the maths

**Problem.** Your plan says maths first, code second. The project meanwhile holds a packaging plan, a PyPI name, a CLI and CI plugins (the revamp templates and the cleanup, structure and migration guides). No equation is recorded as approved in `RESEARCH_DECISIONS.md`. `rsr.py` has no tests and diverges from the paper in two places: the offset set's radius is a ball around the origin instead of around the centred estimate, and it demands A′ − D be Hurwitz where the paper needs only invertibility. It also skips the Proposition 6(f) widening for estimated alterations.

**Options.**

1. Pause public packaging (PyPI release, CLI, CI plugins) until an equation register is approved. Repo cleanup and correctness work continue.
2. Run both, with packaging kept internal.
3. Ship the packaging now.

**Recommendation: option 1.** A published API creates users who depend on equations you may still change. Reserving a package name costs nothing; releasing one does. Work that should go ahead meanwhile:

- the two `rsr.py` divergences and the missing widening;
- tests that assert the paper's own identities;
- the zero-uncertainty bug, where the verdict reports no uncertainty when every item difference is identical;
- stating that "exact" holds only under normal scores with known errors;
- a test of the Krisps assumption that shared items are independent (called A3 in the Krisps work; not the paper's A3).

**What you need to do.**

- [ ] Tell the packaging work to stop at internal.
- [ ] Approve an equation register keyed to paper section numbers, starting with the rows the reevaluation marks as source (equilibria, master identity, norm-class set, ellipsoid, Route 2 set, Route 3 channels).

## 6. Gates only you can clear

**Problem.** Several items are blocked on records or approvals that no agent can supply. The proofs so far were self-audits: `PROOF_AUDIT.md` for the verdict test, and review agents (not a human mathematician) for Theorem M\* and the dual-marker identity.

| Gate | Where it stands | Action |
| --- | --- | --- |
| `PROTOCOL.md` | Missing from the repo and project files | Upload it |
| Source version | Repo audit read `RSR_2_Native_Word_Equations (1).docx`; project has `RSR_1_Existing_Format.docx` | Confirm they are the same paper |
| C1 validity with tolerance δ | Form decided 11 Dec; not written into `RSR_NOVELTY.md` or `RESEARCH_DECISIONS.md`; how δ is set is open | Record it; decide who sets δ |
| Definition B (C2, C3) | Pending | Approve or amend |
| Theorems M / M\* as the basis for "resistance to degradation normalisation" | Derived in the reevaluation, pending | Approve or reject |
| External review | None yet | Ask one human statistician or applied mathematician to check the verdict-test proofs and Definition B |
| Real-data study files | In a temporary folder on your Mac, lost on reboot | Commit them to the repo |

**Options.**

1. Clear the record-keeping gates in one sitting this week and start the external review in parallel.
2. Clear each gate when it blocks something.

**Recommendation: option 1.** Most rows take minutes. External review takes weeks to arrange, so it is the one to start first, not last.

**What you need to do.**

- [ ] Work through the table above.
- [ ] Name one possible external reviewer.

## 7. Questions nobody has asked yet

**Problem.** Krisps has no named first user, no stated result that would make you drop the claim, and no answer to whether a skeptic at a major lab would accept an LLM case built only on public benchmark data.

**Options.**

1. Write a short answer to each before the next experiment.
2. Defer them until the experiments are done.

**Recommendation: option 1.** A kill criterion written after the results is not a kill criterion. My suggested starting points, for you to accept or replace:

- **First user.** If item 1 goes to option 1, the user is a team that cannot re-run the old model, for example one that depends on a hosted API updated in place. Name one real team or person of that kind and ask them what they would need to see.
- **Kill criterion.** If Route 2 or Route 3 in the not-re-runnable arm (item 4) does not meet the frozen v3 win rule against the population comparator, drop the claim that RSR adds value in LLM monitoring and keep the verdict test on its own.
- **The skeptic.** In my judgement, not yet. One model pair from public benchmarks shows the test runs. A lab would want several pairs, the equal-coverage comparison from item 2, and ideally a drift case from their own evaluations.

**What you need to do.**

- [ ] Write the three answers into `RESEARCH_DECISIONS.md`.

## Sources

- [Krisps reevaluated against the full RSR maths](https://assistant.ai/artifact/HkUeMf3vBGnPUvywTLTm1H)
- [RSR maths and model](https://assistant.ai/artifact/YCKqhW6vR6E1ZxQ8avVHoq)
- [Krisps repository](https://github.com/medtechNelson/Krisps)
- Project files: `RSR_1_Existing_Format.docx`, `PROOF_AUDIT.md`, `REPORT.md` to `REPORT_v6.md`, `REVIEW.md` to `REVIEW_v5.md`, `PREREG_v6_fix.md`, `RSR_NOVELTY.md`, the cohort-borrowing spec and study 1 to 3 outputs.

No equation in this list is new. Where an original report and its review disagree, the review's correction is used.
