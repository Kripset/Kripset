# RSR for evolving autonomous systems: transfer study (working manuscript)

**Status:** proposal and synthetic benchmark scaffold; no cloud/agent data, no
validated transfer claim, and no novelty claim. The source RSR paper's own
clinical simulation results are discussed as prior evidence, including its
negative primary comparisons.

## Abstract

Reference State Recovery (RSR) estimates a set of possible unobserved
counterfactual equilibria from an altered linear system and additional structural
or cohort evidence. We ask whether that mathematical framework can transfer from
simulated physiological regulation to autonomous software systems whose models,
tools, policies, and operating environments change. We first state the original
equilibrium identity and norm-bounded reference set, then identify conditions
that a software application would have to meet: a meaningful stable equilibrium,
identifiable post-change dynamics and forcing, an explicit intervention and
counterfactual, and calibrated bounds on both structural and forcing changes. We
implement the zero-forcing-offset Route-2 ellipsoid and a controlled linear
benchmark that varies the shared alteration fraction and deliberately stresses
nonzero forcing offsets. The benchmark compares against adapted-state and cohort
level references. It is a mechanism study only; its results are not evidence of
transfer to deployed systems. A domain-specific state-space model and replay or
canary evaluation remain necessary before an operational claim is warranted.

## 1. Research question

Does RSR provide a calibrated, usefully narrower set for the same autonomous
service's no-change counterfactual equilibrium than an adapted state, a matched
cohort mean/shift, or a replay-based comparator, under conditions in which system
dynamics and intervention effects can be identified?

This is intentionally narrower and more faithful than treating RSR as a generic
monitor. The primary output is a **set of counterfactual state values**, not an
alarm label. A software version change is only an application hypothesis: it is
not automatically equivalent to a disease-induced change in a regulated system.

## 2. Mathematical object

The source model, assumptions, and three routes are audited in
[RSR_SOURCE_AUDIT.md](RSR_SOURCE_AUDIT.md). The core equations are

```text
dm/dt = A m + g,        m0 = -A^{-1}g
dm/dt = A' m + g',      ma = -A'^{-1}g'
A' = A + Delta,         g' = g + b
```

and the master relation is `A'm0+g'=Delta m0+b`. Under a declared alteration
class, the reference is reported as an identified set. For the unstructured
norm class with zero/known forcing offset, the exact set is an ellipsoid if the
alteration radius is below `sigma_min(A')`. The primary source makes clear that
an unmodeled forcing offset can dominate the error; this study therefore treats
zero offset as a restricted primary case and nonzero offset as an explicit stress
case, not as a nuisance to hide.

## 3. Software systems transfer hypothesis

Potential state vectors include steady service quality, latency, cost, queue
state, or agent tool-success rates under a fixed task distribution. Before any
such vector is used, the study must define a time scale, dynamic transition,
forcing, and operationally meaningful equilibrium. Raw metrics do not themselves
form a state-space model. Workload and upstream conditions must be fixed,
conditioned upon, or incorporated into an augmented state; otherwise the target
counterfactual is ambiguous.

| Route | Candidate operational analogue | Main assumption to validate |
|---|---|---|
| 1 | staged rollout/version trajectory with controlled probes | low-rank drift and identifiable onset/growth law |
| 2 | services/agents observed before and after the same class of change | exchangeable cohort alterations and calibrated spread |
| 3 | canary replay, rollback artifacts, invariants, or immutable evidence | evidence truly constrains the same counterfactual state |

The source benchmark reports that its dynamics-based routes did not outperform a
healthy-population average in the tested nonlinear physiological generators.
That negative result is a central motivation for strong cohort/replay baselines
and prespecified falsification criteria here.

## 4. Proposed benchmark

The first mechanism benchmark generates stable linear systems with known healthy
and altered equilibria. It estimates the cohort's mean alteration on one split,
calibrates alteration spread on a disjoint split, and evaluates held-out targets.
The shared alteration fraction varies from none to fully common. The benchmark
records per-target counterfactual error, conformal set coverage/boundedness, and
set diameter. It includes adapted-state, healthy-cohort median, and mean-shift
comparators. Nonzero forcing-offset scenarios deliberately test violation of the
zero-offset specialization.

This benchmark does **not** yet include estimation error in raw dynamics,
workload-conditioning, service heterogeneity beyond generated matrices, temporal
drift, agent learning, multi-stage deployment, or empirical trace replay. It does
not compute confirmatory paired hypothesis tests or multiplicity-adjusted claims.
Those are future gates, not implied by this manuscript.

## 5. Evaluation protocol to complete

For a confirmatory study, freeze the estimand, system state, perturbation model,
primary comparators, effect thresholds, seeds, and analysis before held-out runs.
Use independent estimation/calibration/test cohorts and report set coverage,
boundedness, diameter, point-error ratios, per-target win share, exact paired
tests, and multiplicity correction. Include instability, unknown forcing offsets,
nonlinear response, workload shift, delayed onset, dependent data, and cohort
selection as stress/falsification scenarios. A simulator-only success is not
external validity; replayed de-identified traces or controlled canaries would be
needed for a software-systems claim.

## 6. Related work and novelty

No novelty claim is made. The original RSR paper positions itself against
counterfactual/partial identification, set-membership estimation, normative and
personalized baselines, synthetic controls, and invariant subspace methods; it
acknowledges substantial prior art in each. A preliminary scan also found direct
adjacent work: Sage uses trace-based counterfactual latency for microservice
diagnosis; CausalSim corrects bias in trace-driven simulations; AgingBench studies
longitudinal agent aging using paired counterfactual probes; and recent work
examines rater-adjusted reliability drift in production agents. See the detailed
[preliminary novelty landscape](RSR_SOURCE_AUDIT.md#8-preliminary-novelty-landscape-not-a-systematic-review).

The only current gap hypothesis is narrower: calibrated, set-valued recovery of
an individual service/agent's no-intervention equilibrium from bounded changes
in identified dynamics/forcing and preserved structure, with explicit
non-identifiability handling. This must be checked through a systematic
primary-source review and implementation-level comparison; “counterfactual
monitoring” or “agent drift” is not by itself novel.

## 7. Results and limitations

An 18-replicate pilot (2 replicates in each of 9 cells) was run to verify the
mechanism. At a shared-alteration fraction of 0.5 and zero offset, Route-2 median
relative error was 0.0467 against 0.0714 for the adapted state in this favorable
linear generator. At the same shared fraction with forcing-offset scale 0.15,
zero-offset set coverage fell to 0.035, while the cohort-offset-aware set
coverage was 0.995. With no shared alteration and zero offset, Route 2 showed no
visible point-estimation advantage over the adapted state. These are descriptive
pilot values with only two replicates per cell, no confidence intervals, and no
inferential tests; see the [pilot report](../results/route2_pilot/REPORT.md).
They demonstrate the intended mechanism/failure mode, not performance or transfer.

The source-paper results remain limited to their specified simulations and do
not establish patient or software deployment validity. Route 1, Route 3,
observed-dynamics estimation error, and cloud/agent transfer remain unimplemented.
