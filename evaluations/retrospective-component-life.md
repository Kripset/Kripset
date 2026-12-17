# Evaluation: Retrospective Component Life Study

## Purpose

Use **existing field data** — service logs, QA records, component swap histories — to validate RSR on real-world degradation without controlled experiments. This is the "observational study" counterpart to the staged-drift testbed.

## Data Sources (Per Modality)

| Modality | Primary Sources |
|----------|-----------------|
| **CT** | Tube service logs (install/remove dates, hours), QA database (daily water phantom), mAs compensation logs |
| **MRI** | Gradient/RF cabinet service logs, ACR phantom history, prescan calibration logs |
| **PET/SPECT** | Detector module swap logs, normalization factor history, well counter cross-cal records |
| **X-ray/Fluoro** | Detector panel replacement logs, AEC calibration history, annual QC records |
| **Ultrasound** | Probe repair/replacement logs, annual QA phantom scans (if any) |
| **Linac** | TG-142 daily QA database, log-file archive (MU, leaf positions, dose rate), component swap records |
| **Gamma Camera** | PMT block replacement logs, daily flood uniformity history, energy peak tracking |

## Study Design

### Cohort Definition
```
For each modality × model × config × software generation:
  Machines = all units with ≥ 3 years continuous QA + service logs
  Components = track by serial number (tube, detector, coil, PMT block, etc.)
  Segments = intervals between component swaps (reset points)
```

### Physical Clock Reconstruction
```
For each component segment:
  clock(t) = ∫ rate(τ) dτ  from segment_start to t
  
  CT tube:      clock = Σ (mA × scan_seconds)
  CT detector:  clock = Σ (frame_count)  or  accumulated_dose
  MRI gradient: clock = Σ (gradient_duty_cycle × seconds)
  MRI RF:       clock = Σ (RF_transmit_seconds)
  PET detector: clock = Σ (coincidence_counts)
  Linac gun:    clock = Σ (MU)
  Linac MLC:    clock = Σ (leaf_distance)
  Gamma PMT:    clock = Σ (counts_per_PMT_block)
```

### Target Metrics
| Modality | Drift-Sensitive Metrics (Tracked in QA) |
|----------|----------------------------------------|
| **CT** | Water HU, noise (SD), uniformity (max-min), mAs at fixed protocol |
| **MRI** | SNR, uniformity, geometric distortion, ghosting, prescan freq/gain |
| **PET/SPECT** | Flood uniformity, normalization factor stats, sensitivity (cps/kBq) |
| **X-ray/Fluoro** | HVL, SNR, uniformity, AEC mAs at fixed PMMA |
| **Ultrasound** | Axial/lateral resolution, penetration depth, geometric accuracy |
| **Linac** | Output (cGy/MU), profile flatness/symmetry, MLC leaf position, imaging panel |
| **Gamma Camera** | Flood uniformity (integral/differential), energy resolution, COR |

## RSR Validation on Retrospective Data

### Route 1 Validation (Self)
```
For each component segment with known onset (install date):
  1. Learn drift directions from early segment (first 20% of clock)
  2. Fix growth law from physics (or fit early segment)
  3. Run RSR Route 1 at increasing clock values
  4. Check: does recovered set contain true segment-start metrics?
  5. Measure: set diameter vs. clock (horizon = Ψ where diameter > threshold)
```

### Route 2 Validation (Fleet)
```
For each age bin (physical clock):
  1. Fleet machines in bin
  2. Compute fleet average = reference state
  3. For each machine: project to preserved space → route2 baseline
  4. Check: does route2 baseline match machine's own early segment?
  5. Self-check: inter-machine residual at fixed clock < threshold?
```

### Route 3 Validation (Archive)
```
For machines with digitized commissioning:
  1. Map commissioning protocol → QA protocol
  2. Propagate commissioning values to first QA session via growth law
  3. Check: does propagated M0 match first QA measurement?
  4. If partial match: use preserved L to infer unmatched metrics
```

## Key Analysis Outputs

| Output | Description |
|--------|-------------|
| `horizon_by_modality.csv` | Ψ (alteration number) where Route 1 set becomes uninformative |
| `route_agreement.csv` | Pairwise overlap of Route 1/2/3 sets per machine-segment |
| `self_check_correlation.csv` | Low-rank residual vs. set validity (does self-check predict?) |
| `drift_rank_estimates.csv` | Estimated drift dimension per modality/component |
| `growth_law_fits.csv` | Physics law (power/exp/linear) vs. empirical fit per component |

## Practical Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| **Inconsistent QA protocols** across sites/years | Segment by protocol version; only compare within protocol |
| **Phantom differences** (different water phantoms) | Use compensation channel (mAs) as primary; phantom metrics secondary |
| **Missing compensation logs** (older software) | Infer from physics: mAs = f(HU_target, tube_output_estimate) |
| **Component swap dates uncertain** | Use service log + QA discontinuity detection (change-point) |
| **Software upgrades** (nuisance change points) | Segment by SW version; treat as change point with known date |
| **Survivorship bias** (old machines retired) | Weight by inverse survival probability; flag oldest bins |

## Minimum Data Requirements (Per Machine-Segment)

| Requirement | Minimum |
|-------------|---------|
| QA sessions | ≥ 20 (for drift direction learning) |
| Physical clock range | ≥ 3× expected horizon Ψ |
| Known onset date | Component install date from service log |
| Compensation channel | ≥ 80% coverage of QA sessions |
| Protocol stability | No protocol change within segment |

## Modality-Specific Notes

### CT — Richest Data
- Tube: mAs compensation channel = direct readout of anode wear
- Detector: gain calibration factors logged per calibration
- Large installed base → fleet cohorts easy
- **Best modality for retrospective validation**

### Linac — Mandatory QA = Rich Data
- TG-142 daily QA = standardized, frequent, multi-metric
- Log files = high-resolution compensation channel (per fraction)
- Component swaps well-documented (regulatory requirement)
- **Strongest for Route 2 (fleet) validation**

### MRI — Moderate
- ACR phantom = standardized but weekly/monthly (sparse)
- Prescan calibration = good compensation channel
- Gradient/RF degradation slow → need long segments
- **Good for Route 3 (commissioning = ACR baseline)**

### PET/SPECT — Good
- Daily normalization = built-in compensation channel
- Well counter cross-cal = absolute anchor
- NEMA cylinder = standardized phantom
- **Moderate installed base per model**

### X-ray/Fluoro / Ultrasound / Gamma Camera — Harder
- Less standardized daily QA
- Compensation channels not routinely logged
- Smaller installed bases per model
- **May need staged-drift testbed instead**

## Sample Size Estimates

| Modality | Machines per Cohort | Segments per Machine | Total Segments |
|----------|---------------------|----------------------|----------------|
| CT (popular model) | 50–200 | 2–3 (tube changes) | 100–600 |
| Linac (popular model) | 30–100 | 2–3 (gun/MLC) | 60–300 |
| MRI (popular model) | 20–50 | 1–2 (grad/RF) | 20–100 |
| PET/SPECT | 10–30 | 1–2 (detector) | 10–60 |

## Z24 Mapping

| Z24 | Retrospective Study |
|-----|---------------------|
| Intact spans (reference) | Young machines in fleet (low clock) |
| Damaged span (target) | Old machine-segment (high clock) |
| Pre-damage measurement | Early QA in segment (low clock) |
| Post-damage measurement | Late QA in segment (high clock) |
| Known damage (ground truth) | Known component age (physical clock) |
| Modal analysis | Drift direction learning from early segment |