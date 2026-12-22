# Evaluation: Fleet Cross-Section (Same Physical Age, Different Machines)

## Purpose

Test RSR **without any controlled degradation or longitudinal tracking**: at a fixed physical age (clock), does the fleet act as the reference state? This is the fastest possible evaluation — a cross-sectional snapshot, no time dimension needed.

## Core Idea

If all machines of the same model/config drift along the same directions at the same rate (per physical clock), then at any fixed clock value:
- The **fleet mean** ≈ the true (drifted) state at that clock
- The **fleet spread** ≈ machine-to-machine variation (nuisance)
- A machine far from fleet mean at its clock = **degrading abnormally** (or has drifted along a different direction)

## Study Design

### 1. Cohort Assembly
```
Cohort = all machines of model × config × software generation
Synchronize on physical clock (modality-specific):
  CT tube:      scan-seconds × mA
  CT detector:  accumulated dose / frame count
  MRI gradient: duty-cycle hours
  MRI RF:       transmit hours
  PET:          coincidence counts
  X-ray:        dose-area product / frame count
  US probe:     transmit hours
  Linac gun:    MU
  Linac MLC:    leaf distance
  Gamma PMT:    counts per block
```

### 2. Age Binning
```
Bins = quantiles of physical clock across cohort (e.g., deciles)
Within each bin:
  N_bin = machines in bin
  Fleet mean per QA metric
  Fleet spread (MAD) per QA metric
  Per-machine deviation: (machine − fleet_mean) / spread
```

### 3. Anomaly Detection (The Payoff)
```
For each machine at its clock:
  z(machine) = (machine.qa − fleet_mean(clock)) / fleet_spread(clock)
  
  |z| < 2:  normal (within machine-to-machine variation)
  2 ≤ |z| < 4:  abnormal drift direction (or environment/protocol nuisance)
  |z| ≥ 4:  degrading off-path (candidate for intervention)
```

### 4. RSR Specifics

```
# Fleet as reference state at fixed clock
ref_state(clock) = fleet_mean(qa_metrics | clock_bin)

# Preserved structure: directions of common fleet drift vs. machine-specific
L_fleet = PCA(fleet_deviations, rank = drift_dim)
# Directions of LARGE fleet-wide drift = expected (physics)
# Directions of LARGE machine-specific deviation = abnormal (candidate)
```

### 5. Cross-Route Validation
```
Route 1 (self):    does this machine's own history show same drift?
Route 2 (fleet):   does this machine sit on the fleet drift path?
Route 3 (archive): does this machine's commissioning value match fleet at clock=0?
Agreement across routes = strong evidence
Disagreement = interesting (nuisance change point? different component?)
```

## Data Requirements

| Requirement | Minimum |
|-------------|---------|
| Machines per cohort | ≥ 20 (for fleet mean stability) |
| QA sessions per machine | ≥ 3 (for within-machine noise estimate) |
| Physical clock per machine | Required (hours, counts, MU) — not just age |
| Component swap history | Required (to segment by component) |
| Software version | Required (nuisance change point) |

## Validation Metrics

| Metric | Description |
|--------|-------------|
| **Fleet drift path** | Fleet mean as function of clock — should be smooth, physics-consistent |
| **Spread by clock** | MAD of QA metrics per bin — should be roughly constant (stationary variation) |
| **Deviation distribution** | z-scores across cohort — should be Gaussian-ish (no fat tails) |
| **Outlier fraction** | Fraction with \|z\| ≥ 4 — should be small (< 5%) |
| **Physics consistency** | Fleet drift path should match known aging laws (e.g., mAs ∝ √hours) |
| **Cross-route agreement** | Route 2 vs. Route 1 agreement per machine |

## Modality-Specific Notes

### CT
- **Cohort size:** 50–200 machines per model — easy
- **Clock:** tube scan-seconds × mA (from service logs / mAs channel)
- **Expected drift path:** mAs ∝ √hours (anode wear), HU offset drift (detector)
- **Known failure mode:** tube arcs (sudden, not slow) — change point, not drift
- **Best modality for this evaluation**

### Linac
- **Cohort size:** 30–100 machines per model
- **Clock:** MU (mandatory per-fraction logging)
- **Expected drift path:** output drift (gun aging), MLC position drift
- **Known failure mode:** waveguide faults (sudden) — change point
- **Regulatory pull makes data accessible**

### MRI
- **Cohort size:** 20–50 machines per model
- **Clock:** gradient duty hours, RF transmit hours (from logs)
- **Expected drift path:** B1 drift (RF coil), gradient eddy currents
- **Known failure mode:** coil failure (sudden) — change point
- **Good for Route 2 + Route 3 (ACR baseline)**

### PET/SPECT
- **Cohort size:** 10–30 machines per model
- **Clock:** coincidence counts
- **Expected drift path:** detector gain drift, sensitivity loss
- **Known failure mode:** PMT failure (sudden) — change point
- **Moderate cohort size**

### X-ray/Fluoro, Ultrasound, Gamma Camera
- **Cohort size:** varies, often < 20 per model
- **Clock:** harder to reconstruct (no mandatory logs)
- **May need to use calendar age + workload proxy**
- **Lower priority for this evaluation**

## Z24 Mapping

| Z24 | Fleet Cross-Section |
|-----|---------------------|
| 4 intact spans | Young / reference machines in fleet |
| 1 damaged span | Machine deviating from fleet at its clock |
| Modal frequency at fixed temp | QA metric at fixed physical clock |
| Mode shape | Drift direction (fleet-wide vs. machine-specific) |
| Ground truth (cut location) | Known component state (swap history) |
| Temperature confound | Workload/protocol/site confounds (control or segment) |

## Why This Evaluation Is Cheap

1. **No intervention** — no induced degradation, no staged protocol
2. **No longitudinal tracking** — snapshot per machine
3. **Data already exists** — QA databases + service logs + vendor records
4. **Fast validation of core RSR hypothesis:** "fleet at same clock = reference state"
- If fleet-at-clock works, Routes 1/2/3 become operational at a hospital network or vendor scale.

## Limitations

- **Fleet-wide drift ≠ machine-specific drift:** if ALL machines drift the same way at same rate, fleet mean IS the drifted state — but then there's no deviation to detect. The value of fleet cross-section is detecting machines *off the common path*, not recovering absolute baseline.
- **To recover absolute M₀**, need Route 3 (commissioning anchor) or Route 1 (onset + law).
- **Off-path machines** may be nuisance (environment, protocol) — cross-check with service logs before flagging.
- **Survivorship bias:** old machines in service are survivors — weight by survival probability.
