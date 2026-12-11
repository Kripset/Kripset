# RSR Crisp — Reference Integrity Research Lab

Research software for studying **reference validity under continuous system evolution**. This repository is an experimental vehicle, not a monitoring product and not yet an implementation of the original RSR equations.

## First falsifiable milestone

> Do workload-conditioned references reduce false deterioration alarms without increasing missed detections of genuine capability loss?

The initial simulator separates task/workload generation from system capability and intervention truth. It compares a static baseline with a workload-conditioned baseline on identical synthetic runs. Workload, configuration, and capability changes are independently controllable, so results can be evaluated against hidden ground truth.

## Research boundaries

- The synthetic model is deliberately explicit and simplified; it is not asserted to represent all autonomous agents.
- Monitoring methods cannot access intervention labels or future observations.
- A configuration change is not automatically degradation: it may improve or alter behaviour without reducing capability.
- The first milestone is not causal discovery, operational safety assurance, or proof of RSR novelty.
- RSR will not be coded until its original equations and assumptions have an implementation-readiness audit.

## Project layout

```text
src/reference_integrity/
  domain.py          Typed task, observation, intervention and run records
  workload.py        Independent workload profiles and task generation
  system.py          Explicit synthetic autonomous-service data-generating process
  interventions.py   Reproducible structural/capability changes and event ledger
  baselines.py       Static and workload-conditioned comparison methods
  evaluation.py      Detection metrics and delay calculations
  experiment.py      Paired, seeded scenario runner and CSV/JSON outputs
  cli.py             Command-line entry point
configs/             Initial experiment settings
tests/               Unit and integration test scaffold
docs/                Model notes and research decision log
```

## Setup

Python 3.11 or later is required.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pytest
reference-integrity run --config configs/initial.yaml --output results/initial
```

The CLI writes raw observations and truth labels separately, replicate-level metrics, an aggregate CSV/JSON report, and trajectory/comparison plots. The monitor receives observed metrics and workload covariates only.

## Current status

This is an early research scaffold, not a completed research package. It has a transparent synthetic system, workload scenarios, scheduled interventions, two baseline comparators, and a paired evaluation harness. It does not contain an RSR implementation or validate the candidate formalization. See [the synthetic model](docs/MODEL.md), [candidate formalization](docs/CANDIDATE_FORMALIZATION.md), [experimental plan](docs/EXPERIMENT_PLAN.md), and [research decisions](RESEARCH_DECISIONS.md).

## Explicitly incomplete

- The original protocol and equation document have not yet been audited against
  the candidate definitions. No code here should be described as implementing RSR.
- The current comparators are intentionally basic; there is no calibrated online
  change detector, support/abstention implementation, attribution model, or
  operational trace replay.
- The expanded workload, recovery, gradual-loss, and compound-change scenarios
  are generator coverage only; they have not been run or evaluated in this environment.
- There is no identifiability analysis, formal proof, reproducible paper package,
  or external validity evidence. The candidate formalization makes assumptions
  visible; it does not establish novelty or theoretical guarantees.
