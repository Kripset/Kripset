# Experimental validation plan

This is the evidence plan for a research benchmark, not a claim that the present
prototype has passed it.

## Experimental factors

| Factor | Controlled levels / cases | Required comparison |
|---|---|---|
| Workload | Stable, gradual demand, abrupt complexity, category mix, bursty, seasonal, unseen support | False degradation and abstention rates |
| System change | Capability loss/gain, efficiency, configuration, tool/model version | Correct separation of outcome change and capability estimand |
| Timing | Abrupt, gradual, transient, delayed, repeated | Detection delay and recovery behaviour |
| Interactions | Workload + degradation; configuration + gain/loss; environment + capacity | Attribution confusion and uncertainty calibration |
| Data quality | Missing covariates, noisy labels, metric-definition drift, selection bias | Robustness and explicit failure/abstention |
| Scale | Independent tasks, autocorrelation, queues, concurrent agents, feedback | Calibration and operating characteristics under dependence |

## Baselines

Use at least: fixed unconditional control limits; workload-conditioned regression;
an online change detector (e.g. CUSUM/EWMA calibrated to the same false-alarm
budget); and the proposed reference-validity method. Include an oracle workload
model only as an upper bound, never as a deployable competitor. All methods receive
the same permitted observables and have thresholds tuned on separate calibration
seeds. Report both fixed-threshold and matched-operating-point results.

## Metrics

Report per independent replicate and aggregate uncertainty for: false degradation
rate on no-loss scenarios; recall/power by effect size; time-to-detection; missed
degradation; false improvement; abstention/not-comparable rate; cause-attribution
confusion (only where a cause is identifiable); interval coverage and width;
calibration error; and compute/data overhead. Break out supported vs unsupported
contexts. Do not pool task rows as independent replicates when temporal dependence
exists.

## Protocol safeguards

1. Freeze scenario definitions, metrics, primary endpoints, practical effect size,
   and analysis code before the final evaluation runs.
2. Split random seeds into method-calibration, development, and held-out evaluation
   sets. Never tune thresholds on reported evaluation seeds.
3. Pair methods on identical task streams, noise seeds where scientifically
   appropriate, and intervention schedules.
4. Test negative controls (workload-only, benign configuration shift, improvement)
   and positive controls (known capability loss).
5. Add property-based checks for invariances: workload-only changes do not change
   latent capability; relabeling task order does not change population estimands;
   out-of-support observations trigger abstention rather than confident transfer.
6. Publish generator parameters, environment lockfile, raw synthetic data, seeds,
   and limitations with every report.

## Completion gates

- **G0 — Source audit:** original protocol/equations mapped to an implementation
  specification; unresolved terms are listed.
- **G1 — Formalization:** estimand, assumptions, validity conditions, uncertainty,
  and decision rules specified and reviewed for identifiability.
- **G2 — Implementation:** RSR implementation (only after G0/G1), versioned
  baselines, data schemas, deterministic runner, and tests.
- **G3 — Synthetic benchmark:** all factors above, held-out seeds, uncertainty and
  failure analysis; no claims based only on a favorable scenario.
- **G4 — External validity:** replay on realistic de-identified traces or a
  prospective evaluation with governance and appropriate permissions.
- **G5 — Publication package:** methods, theoretical limits, reproducible results,
  ablations, negative results, artifacts, and calibrated claims.

Current code is a partial G2 harness with a narrow G3 scenario subset. It has not
passed these gates, and its outputs are exploratory only.
