# Research deliverables and completion status

| Deliverable | Current artifact | Status / what remains |
|---|---|---|
| Formal mathematical model | Original equations audited in [RSR_SOURCE_AUDIT.md](RSR_SOURCE_AUDIT.md); implemented subset in [CANDIDATE_FORMALIZATION.md](CANDIDATE_FORMALIZATION.md) | Source model is substantially defined in the paper. This workspace implements only norm-bounded and Route-2 subsets; Route 1, complete Route 3, and full uncertainty/error assumptions are not integrated here. |
| Computational algorithms | [rsr.py](../src/krisps/rsr.py); original route demos in [Reference-State-Recovery](../../Reference-State-Recovery/) | This workspace now has known-basis Route-1 extrapolation, Route-2 centered points/sets with bounded offset, and partial Route-3 evidence channels. Raw telemetry-to-`A'`, `g'`, `Delta`, `b` estimation is missing. |
| Working Python implementation | `rsr.py`, `rsr_benchmark.py`; original Python/Lean work in [Reference-State-Recovery](../../Reference-State-Recovery/) | Not yet a unified implementation of all route assumptions; generic monitor code is separate and clearly labeled. |
| Experimental benchmark | [Route-2 benchmark](../src/krisps/rsr_benchmark.py), [configuration](../configs/rsr_route2.yaml) | Linear synthetic mechanism only. The pilot is 18 replicates; no confirmatory analysis, nonlinear benchmark, workload/state-space semantics, or trace replay. |
| Evidence | [Pilot data and report](../results/route2_pilot/REPORT.md); source-paper preregistered results summarized in [audit](RSR_SOURCE_AUDIT.md) | Pilot is descriptive and tiny. Source results are synthetic and include negative comparisons. No evidence of benefit on cloud infrastructure or agents. |
| Research publication | [Working manuscript](RESEARCH_MANUSCRIPT.md) | Proposal/draft only; requires systematic novelty review, full transfer model, complete experiments, uncertainty/statistics, and real trace or canary validation. |

## Stop/go criteria for the cloud/agent direction

Do not implement RSR telemetry ingestion or claim a Big Tech use case until a
specific service/agent state-space is supplied with interpretable state variables,
controlled input perturbations, a no-change counterfactual, stability/time-scale
evidence, and methods to estimate both structural change and forcing offset. If
these cannot be identified, stop the transfer claim and treat RSR as inapplicable
to that system rather than fitting a plausible-looking matrix.
