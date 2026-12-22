# Verdict: Replacement Timing

## What It Claims

"This machine's drift trajectory predicts **when it will cross a performance, safety, or economic threshold** — with quantified uncertainty — enabling planned replacement instead of reactive failure."

## Why This Is the Commercial Verdict

The previous verdicts prove performance. This one **monetizes** the prediction:

1. **Planned downtime << unplanned downtime** — scheduling a swap in a quiet week beats a scanner down during clinic hours
2. **Component cost varies** — preventive swap during annual PM = labor covered; emergency swap = premium + expedited shipping
3. **Failure modes are drift-driven** — a tube that has drifted to +30% mAs compensation is near the end of its compensation range; it will fail soon
4. **Fleet leverage** — one prediction serves all machines in a network, prioritizing capital spend

RSR's contribution: the **drift trajectory with a known anchor** turns "the tube seems tired" into "this tube crosses its compensation limit in ~4 months, 90% CI [3, 6]."

## RSR Mechanism

```
1. Route 1: drift trajectory from QA + compensation channel (primary)
2. Route 3: commissioning baseline = starting point of trajectory
3. Route 2: fleet at same clock = prior on trajectory shape (population aging curve)
4. Extrapolate: trajectory → threshold crossing time
5. Uncertainty: bootstrap or Bayesian posterior on crossing time
```

```
t_cross = solve( trajectory(t) = threshold )
CI(t_cross) = from posterior over growth-law parameters + baseline set
```

## Threshold Types

| Threshold Type | Example | Consequence of Crossing |
|----------------|---------|------------------------|
| **Compensation limit** | Tube mAs compensation reaches +30% | Max mAs insufficient for protocols; long exposures; quality loss |
| **Performance threshold** | Noise SD exceeds ACR limit | Accreditation failure; protocol restrictions |
| **Safety threshold** | HVL below limit (filtration aging) | Regulatory non-compliance; patient dose |
| **Economic threshold** | Cost of continued operation > replacement amortization | Financial decision point |
| **Reliability threshold** | Drift rate accelerates (physical wear-out signature) | Imminent failure risk |

## Output Format

```yaml
machine: LINAC-017 (Model Y, s/n 54321)
component: Magnetron / gun (installed 2022-11)
physical_clock: 28.4M MU
drift_law: output_droop = a + b·MU^0.5  (fit Route 1, R² = 0.97)

current_state:
  output_droop: −1.8%  (action limit: −2.0%)
  drift_rate:  −0.011%/week, accelerating

prediction:
  crosses_action_limit: 2027-04-15  (90% CI: 2027-03-01 – 2027-06-20)
  crosses_firm_limit:   2027-08-30  (90% CI: 2027-06-15 – 2027-11-01)

recommendation:
  action: schedule gun/magnetron replacement
  window: 2027-03-15 – 2027-04-01  (align with PM visit)
  rationale: avoid unplanned downtime (~3 days), premium part shipping
  fleet_context: 3 of 12 LINAC-017-class machines cross limit in 2027-Q2
```

## Per-Modality Predictable Wear-Outs

| Modality | Component | Physical Clock | Drift Signature | Failure Mode After Limit |
|----------|-----------|----------------|-----------------|--------------------------|
| **CT** | X-ray tube | scan-sec × mA | mAs compensation ↑ | Arcing, vac loss (sudden) |
| **CT** | Detector | accumulated dose | Gain cal factors drift | Streaks, ring artifacts |
| **MRI** | Gradient coil | duty-cycle hours | Eddy current compensation ↑ | Gradient instability |
| **MRI** | RF amp | transmit hours | B1 compensation ↑ | Reduced B1, SAR limits |
| **PET** | PMT/SiPM | coincidence counts | Normalization spread ↑ | Uniformity loss |
| **X-ray/Fluoro** | Tube | mAs total | AEC mAs ↑ | Filament burnout |
| **X-ray/Fluoro** | Detector | exposure dose | Gain/offset drift ↑ | Flat-field artifacts |
| **US** | Probe elements | transmit hours | Sensitivity map spread ↑ | Dropouts, artifacts |
| **Linac** | Gun/magnetron | MU | Output droop ↑ | Arcing, trip (sudden) |
| **Linac** | MLC | leaf distance | Leaf position offset ↑ | IMRT delivery error |
| **Gamma camera** | PMT block | counts | Uniformity correction ↑ | Flood artifacts |

## The Acceleration Signature

The most valuable single output: **drift rate acceleration**.

```
drift_rate(t) = d(trajectory)/dt

Physical wear-out:  drift_rate accelerates as component approaches failure
Compensation-driven: drift_rate constant until compensation range exhausted
Rejuvenation event:  drift_rate resets (component swap, PM, recalibration)
```

- **Constant rate** → threshold crossing predictable by linear extrapolation
- **Accelerating rate** → wear-out signature → near-term replacement
- **Reset rate** → component swapped; start new segment

## Fleet-Level Prioritization

```yaml
network: North Region (12 sites, 47 imaging systems)
capital_plan_2027:
  priority_1:  CT-0042 tube  → 2027-02 (crossing 2027-03)
  priority_2:  LINAC-017 gun → 2027-04 (crossing 2027-04)  
  priority_3:  MRI-009 RF amp → 2027-07 (crossing 2027-08)
  watchlist:   PET-003 detector (rate constant, crossing 2028-Q1)
  
  budget_impact: stagger replacements across quarters; bundle with PM visits
  avoided_cost:  est. 14 unplanned down-days ≈ $180K + 6 emergency premiums
```

## Validation

Retrospective study (see `evaluations/retrospective-component-life.md`):
1. Fit trajectory on QA data up to time T
2. Predict crossing time
3. Compare against actual event (swap date, failure, threshold pass in service log)
4. Report: prediction error, calibration of CI, coverage

Target performance:
- **Point prediction:** within ±30% of actual interval
- **CI coverage:** ≥ 85% of true crossing times within 90% CI
- **No false alarms:** < 10% of predictions followed by no event within 2× horizon

## Caveats

- **Sudden failure modes are not drift** — a dropped probe, a coolant leak, a power surge cause step changes. RSR predicts *drift-driven* wear-out, not accidents.
- **Compensation exhaustion vs. failure are different events** — the tube may cross its compensation limit but keep working for months. Predict the limit crossing (quality/economics), and treat failure separately.
- **Growth-law extrapolation beyond observed range** is uncertain — CI widens; the acceleration signature is the honest early warning.
- **PM resets trajectories** — preventive maintenance partially rejuvenates; segment by PM events too.

## Bottom Line

Replacement timing converts RSR's recovered trajectory into a **calendar date with a confidence interval**. It is the verdict that makes the framework commercially self-sustaining: physicists buy certified constancy, trial sponsors buy drift-corrected endpoints, and service organizations/networks buy the prediction that lets them schedule the swap instead of reacting to the failure.
