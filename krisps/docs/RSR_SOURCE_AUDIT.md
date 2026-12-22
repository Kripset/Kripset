# RSR source audit and transfer assessment

**Sources read:** `PROTOCOL.md` (the frozen Routes benchmark protocol) and
`RSR_2_Native_Word_Equations (1).docx`. This is an audit of their mathematical
content and stated results, not an independent verification of every proof or
benchmark artifact in the original repository.

## 1. What RSR actually estimates

RSR is **set-valued estimation of an unobserved counterfactual equilibrium**. In
the paper's motivating application, the target is an individual's disease-free
regulatory state that was never observed. It is not a method for classifying
monitoring anomalies, nor a generic definition of whether an operational
reference remains valid.

Let the pre-alteration linearized equilibrium system be

```text
dm/dt = A m + g,          m0 = -A^{-1} g
```

and the observed altered system be

```text
dm/dt = A' m + g',         ma = -A'^{-1} g'
A' = A + Delta,            g' = g + b.
```

The target `m0` is counterfactual; `ma`, `A'`, and `g'` are post-alteration
quantities. The unknown is not merely a baseline mean. It is the equilibrium
under the *unobserved pre-alteration dynamics and forcing*.

The master identity (using `g'` for the observed post-alteration forcing) is

```text
A' m0 + g' = Delta m0 + b
m0 - ma = A'^{-1}(Delta m0 + b).
```

Thus the adapted equilibrium is generally not the counterfactual. Setting `b=0`
(unchanged forcing) is assumption A3, not a harmless simplification. The paper
reports that in its two nonlinear glucose-insulin generators the forcing offset
was a median 71% of `||g||`; the benchmark therefore tests route variants that
address the offset rather than assuming it away.

The reconstruction is set-valued. For a declared class `Gamma` of allowable
alterations, the compatible set is

```text
S_Gamma = {m != 0 : A' m + g' - b is in Gamma m}.
```

For the unstructured norm class `||Delta|| <= rho` and known/zero offset, define
`r(m)=A'm+g'`. The backward error is `eta(m)=||r(m)||/||m||`, and the compatible
set is `{m : eta(m) <= rho}`. It is an ellipsoid when `rho < sigma_min(A')`;
otherwise it can be unbounded. Preserved left structure adds constraints such as
`L^T r(m)=0` (or a stated tolerance). A set's width, boundedness, assumptions,
and evidence ledger matter: its centre is not automatically a valid point
estimate.

## 2. Three routes in the source

1. **Route 1 — same-system longitudinal dynamics.** Repeated post-onset estimates
   of dynamics and forcing are linked by a stated low-rank time-drift model.
   Known onset/growth basis can identify the pre-onset intercept; alternate
   anchors (such as an old component value) give finite candidate sets. This is
   exact only under its drift and identifiability premises.
2. **Route 2 — one target observation plus paired cohort.** Cohort members are
   observed on both sides of the alteration. Their estimated changes inform a
   typical alteration and its spread. Alteration-centred and residual-centred
   estimators/set bounds are considered; held-out cohort members select the
   form. Exchangeability/selection and measurement comparability are essential.
3. **Route 3 — target-specific records/laws.** Intersect the baseline candidate
   set with evidence constraints (levels, preserved relations, known rows, or
   bounded parameter paths). Each channel has a premise, tolerance and miss
   probability; set intersection does not make a false premise true.

## 3. What the frozen protocol says the evidence shows

The protocol is unusually candid and must govern positioning. Its primary claims
compare Route 1 with healthy-population reference K1, Route 2 with mean-shift K2,
Route 2 with K1, and each route with adapted state K0 at the specified spread.
A claim requires all of: median replicate error ratio below one; one-sided exact
signed-rank significance after Holm correction across 11 within-generator tests;
and a replicate-bootstrap lower confidence bound above 0.5 for the share of
individuals improved. It evaluates two published nonlinear glucose-insulin
generators, healthy-spread factors, pairing correlations, and alternative
Route-1 progressions.

The source abstract reports that the dynamics routes **did not beat the healthy
population average at any tested spread** in the preregistered comparison. The
Route-1 fitted-dynamics estimate and Route 2 also did not beat that comparator;
the person's own fasting-level trends or old-value combinations did better in
some settings. Earlier exploratory results similarly found that the
unchanged-forcing Route-2 centered estimate performed poorly when the forcing
offset was large. These are meaningful negative results, not a reason to claim
general superiority. The evidence is synthetic; there is no patient validation.

The source protocol itself names important limitations: model-specific
generators, finite scenario grids, exchangeability assumptions, unstable or
physiologically extreme stress regimes, and no OSF registration before the run
(logged as a deviation). Its claim rules are stronger than generic average F1 or
task-level anomaly metrics and should inform any follow-on benchmark.

## 4. Relevance to cloud infrastructure and always-on agents

There is a plausible *analogy*, not an established application. A service or
agent version change may leave an unobserved counterfactual: what equilibrium
state would the same service/agent have reached at the evaluation time if the
intervention had not occurred? A candidate state vector might contain steady
success/quality, latency, cost, queue depth, or tool-use rates under a fixed,
declared workload and environment. Those metrics are not automatically a
well-defined equilibrium state; the system's local dynamics, input/forcing, and
time scale must be operationally identified first.

| RSR object | Possible cloud/agent analogue | Transfer question |
|---|---|---|
| `m0` counterfactual equilibrium | same service/agent at time `t` absent a named change | Is a stable counterfactual equilibrium meaningful under fixed workload and environment? |
| `ma` altered equilibrium | current post-deployment/post-policy operating state | Has the system settled, or is it still adapting/learning? |
| `A', g'` | locally identified state-transition dynamics and forcing | Are there enough controlled inputs/perturbations to identify these separately? |
| `Delta, b` | change to transition structure and operating input/configuration | Can a deployment change both be bounded? What is the forcing-offset analogue? |
| Route 1 | same service across several staged versions/rollouts | Is the change trajectory low-rank and is onset/growth history known? |
| Route 2 | comparable services/agents observed before/after the same intervention | Are workload, task mix, policy and selection exchangeable? |
| Route 3 | canary replay, immutable version artifacts, invariants, audit logs | Which evidence truly constrains the *counterfactual*, with calibrated error? |

The most credible first non-health application is **counterfactual performance
reconstruction for staged changes to autonomous software agents or services**,
not generic fleet monitoring. The essential test is whether the method can
produce a valid, calibrated set for an unobserved no-change operating state and
whether that set is more useful than simple version replay, cohort controls,
or current-state baselines. The source benchmark's negative comparisons make
this an open question, not a presumed advantage.

## 5. Transfer assumptions that must be tested (not silently imported)

- A fixed workload/environment distribution defines the target. Otherwise
  workload shift changes the target being estimated.
- The service has a stable operating regime and a meaningful local linear model
  (or a validated nonlinear extension); agent learning, tool changes and feedback
  may violate both.
- The release/intervention time and the counterfactual intervention are defined.
  “No change” must specify what happens to traffic, users, upstream dependencies,
  autoscaling and policy.
- Observability is sufficient to identify both state dynamics and forcing. Logs
  of outcomes alone generally do not identify a Jacobian or counterfactual.
- `b` is modeled. A change in prompts, task mix, model weights, tools, routing,
  pricing, or upstream dependencies can alter forcing; the source results warn
  that setting it to zero can dominate error.
- Cohort exchangeability is plausible and audited. Services selected because
  they survived or were eligible for rollout are not automatically comparable.
- Performance components have defensible units/scaling and a prespecified target
  utility; arbitrary weighted composites can hide tradeoffs.
- Any set coverage guarantee must state its finite-sample assumptions and test
  calibration on held-out service/version families.

## 6. Audit of the current `Krisps` scaffold

The initial scaffold models independent synthetic task outcomes and compares
static vs workload-conditioned residual flags. Its latent `capability` and
`structure` are not the paper's `m0`, `A`, `g`, `Delta`, or `b`. A temporary
conditional-residual assessment prototype was removed from the RSR path for the
same reason. The generic components are useful only as named comparators or
exploratory cloud telemetry prototypes; they must not be presented as an
implementation of RSR. The scenario generator also does not yet identify
controlled system dynamics, paired service cohorts, calibrated alteration sets,
or the source protocol's comparative tests.

**Disposition:** retain the actual equations and three routes as the intellectual
core. Rebuild the experimental design around a cloud/agent translation layer;
keep generic monitoring baselines only as named comparators. The candidate
workload-residual formulation should be removed from the main RSR path unless a
separate research question justifies it.

## 7. Required next experiments

1. Define a minimal cloud/agent state-space example with known `A`, `g`, `Delta`,
   and `b`, fixed workload distribution, and a directly computable ground-truth
   no-change equilibrium.
2. Verify the master identity, exact set membership/coverage, boundedness
   threshold, and preserved-subspace constraints numerically before adding noise.
3. Stress forcing offsets, misidentified onset, nonlinear dynamics, workload
   shift, transient/non-equilibrium windows, intervention combinations, and
   system instability.
4. Compare RSR routes to adapted/current state, version replay or digital-twin
   oracle, matched-service cohort, synthetic control, simple mean-shift,
   workload-conditioned regression, and an oracle counterfactual.
5. Use held-out seeds/service families and predeclared effect sizes, error ratios,
   exact paired tests/multiplicity control, interval coverage and per-case win
   share. Report failures and abstentions.
6. Only after synthetic identification passes, assess de-identified replay
   traces or a controlled canary. Do not claim real-world transfer beforehand.

## 8. Preliminary novelty landscape (not a systematic review)

A first-pass primary-source scan rules out several overly broad gap claims:

- **Counterfactual microservice diagnosis is established.** Sage uses historical
  traces and generative counterfactual latencies for “but-for” root-cause tests
  ([Sage, ASPLOS 2021](https://people.csail.mit.edu/delimitrou/papers/2021.asplos.sage.pdf)).
- **Trace-driven counterfactual simulation is established.** CausalSim addresses
  trace bias using a causal model and randomized-control-trial data, evaluated on
  real Puffer video-streaming traces ([NSDI 2023 paper](https://www.usenix.org/conference/nsdi23/presentation/alomar)).
- **Longitudinal agent aging and mechanism diagnosis are active.** AgingBench
  studies agent reliability over sessions with paired counterfactual probes of
  memory stages ([Your Agents Are Aging Too, arXiv 2605.26302](https://arxiv.org/abs/2605.26302)).
- **Production longitudinal agent reliability is already being measured.** A
  preliminary October 2026 working paper models reviewer effects, drift, and
  reliability currency in production interviews ([Reliability of AI Agents, arXiv 2610.07003](https://arxiv.org/abs/2610.07003)).
- **Digital-twin validation of counterfactuals is also proposed.** The Digital
  Twin Counterfactual Framework makes fidelity assumptions and limits on
  individual counterfactual claims explicit ([DTCF, arXiv 2604.01325](https://arxiv.org/abs/2604.01325)).

Therefore, “counterfactuals for cloud operations,” “longitudinal agent
reliability,” or “agent drift monitoring” alone are not defensible novelty claims.
A narrower *candidate distinction* to investigate is a calibrated
**set-membership estimate of an individual service/agent's no-intervention
equilibrium**, derived from bounded changes to its identified dynamics/forcing
and preserved structural relations, with explicit boundedness/abstention when
the counterfactual is not identifiable. The cited systems appear to target
counterfactual outcomes, diagnosis, lifespan degradation mechanisms, or
longitudinal scores rather than that exact mathematical object. This is only a
gap hypothesis: a systematic search, implementation-level comparison, and
strongest-baseline experiment are still required.
