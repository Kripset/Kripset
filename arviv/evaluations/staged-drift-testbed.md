# Evaluation: Staged-Drift Testbed (The Z24 Analog)

## Purpose

Create a controlled degradation experiment with **known ground truth** — the exact equivalent of the Z24 bridge staged damage tests. This validates that RSR routes recover the true baseline when the alteration (drift) is known by design.

## Core Design

| Z24 Bridge | Equipment Testbed |
|------------|-------------------|
| 5 spans, 1 damaged, 4 intact | N machines, 1 degraded, N-1 reference |
| Damage = cut tendons, added mass | Degradation = induced component wear |
| Accelerometers = dynamic response | QA phantoms + compensation channels = response |
| Ground truth = known cut location/size | Ground truth = known induced wear amount |

## Testbed Requirements

### 1. Hardware
- **N ≥ 3 identical machines** (same model, config, software generation)
- **One sacrificial unit** for induced degradation
- **N-1 reference units** maintained per vendor spec (no induced wear)
- **Shared phantom(s)** — same physical phantom scanned on all units

### 2. Induced Degradation Methods (Per Modality)

| Modality | Degradation Target | Induction Method | Ground Truth Metric |
|----------|-------------------|------------------|---------------------|
| **CT** | X-ray tube (anode wear) | Accelerated high-mA runs (e.g., 1000h @ 800mA) | Tube hours × mA (physical clock) |
| **CT** | Detector (gain drift) | Thermal cycling / radiation dose | Accumulated dose (mGy) |
| **MRI** | Gradient coil (eddy current) | High-duty-cycle EPI runs | Gradient duty-cycle hours |
| **MRI** | RF coil (B1 drift) | High SAR sequences | RF transmit hours |
| **PET/SPECT** | Detector (PMT/silicon gain) | Extended high-count acquisition | Accumulated coincidences |
| **X-ray/Fluoro** | Detector (gain/offset) | Continuous fluoroscopy runs | Frame count × dose/frame |
| **Ultrasound** | Probe elements (sensitivity) | High-power continuous transmit | Transmit hours per element |
| **Linac** | MLC (leaf position) | High-speed leaf motion cycles | Leaf distance traveled |
| **Linac** | Gun/flat filter (output) | High-MU delivery | Accumulated MU |
| **Gamma Camera** | PMT gain | High-count flood acquisition | Accumulated counts per PMT |

### 3. Measurement Protocol

```
Phase 0: Baseline (all N machines)
  - Full commissioning protocol on all units
  - Shared phantom: 5 repeated scans per unit
  - Record all compensation channels

Phase 1: Induced degradation (sacrificial unit only)
  - Run degradation protocol for defined dose
  - Intermittent QA: every 10% of total degradation dose
  - Shared phantom: 5 repeated scans at each checkpoint
  - Record compensation channels at each checkpoint

Phase 2: Reference tracking (all N units)
  - Same QA schedule on all units (no induced degradation on refs)
  - Shared phantom: 5 repeated scans per session

Phase 3: Post-degradation full protocol (all N units)
  - Repeat Phase 0 commissioning protocol
  - Compare sacrificial vs. reference fleet
```

## Data Products

| Product | Purpose |
|---------|---------|
| `ground_truth_drift.csv` | True degradation per checkpoint (known by induction) |
| `qa_measurements.parquet` | All QA metrics × time × machine |
| `comp_channels.parquet` | All compensation channels × time × machine |
| `phantom_images/` | Raw phantom data for independent analysis |
| `service_log.txt` | Timestamped log of all interventions |

## RSR Validation Metrics

For each route, compute:

### Route 1 (Self)
```
m0_set_1 = rsr_route1(sacrificial.qa_series, sacrificial.comp_channel, 
                       onset=degradation_start, growth_law=physics_law)

# Validation: does true M0 ∈ m0_set_1?
# Metric: set diameter / true drift magnitude
```

### Route 2 (Fleet)
```
m0_set_2 = rsr_route2(sacrificial, reference_fleet, 
                       physical_clock=sacrificial.clock)

# Validation: does true M0 ∈ m0_set_2?
# Metric: set diameter / true drift magnitude
```

### Route 3 (Archive)
```
m0_set_3 = rsr_route3(sacrificial.commissioning, 
                       sacrificial.qa_protocol_mapping)

# Validation: does true M0 ∈ m0_set_3?
```

### Combined
```
m0_set_combined = intersect(m0_set_1, m0_set_2, m0_set_3)
# Should be smallest set containing true M0
```

## Key Validation Questions

1. **Set containment:** True M₀ ∈ recovered set? (Binary: PASS/FAIL)
2. **Set tightness:** Diameter of set / magnitude of true drift? (Target: < 0.5)
3. **Horizon:** How far into degradation does set remain informative? (Alteration number Ψ)
4. **Self-check correlation:** Does low-rank residual predict set validity?
5. **Route agreement:** Do Routes 1, 2, 3 agree on overlapping metrics?

## Modality-Specific Testbed Notes

### CT — Easiest to Build
- Tube aging is well-characterized (mAs ∝ √hours)
- Water phantom standard, portable
- Compensation channel: mAs at fixed protocol = direct tube wear readout
- **Recommended first testbed**

### MRI — Harder
- Gradient/RF degradation slow; needs months of accelerated runs
- Phantom: ACR phantom large, not portable; need site access
- Compensation: prescan freq/gain = indirect

### PET/SPECT — Good
- NEMA cylinder portable
- Detector aging measurable via normalization factors
- Well counter cross-cal provides absolute anchor

### Linac — Excellent (Clinical Necessity)
- TG-142 daily QA already mandatory
- Log files = rich compensation channel
- MLC/gun degradation inducible via high-MU delivery
- **Strong regulatory pull**

### Ultrasound — Hardest
- No standard daily QA phantom
- Probe degradation non-uniform across elements
- Compensation channel (element sensitivity) not routinely logged

## Budget Estimate (CT Testbed, 4 Scanners)

| Item | Qty | Est. Cost |
|------|-----|-----------|
| Identical CT scanners (refurbished) | 4 | $200K–400K |
| Water phantom (shared) | 1 | $5K |
| Accelerated tube run (power, cooling) | 1 unit | $10K |
| Data infrastructure | — | $20K |
| Physicist time (6 months) | 1 FTE | $100K |
| **Total** | | **$335K–$535K** |

## Alternative: Single-Scanner "Longitudinal" Testbed

If fleet unavailable, use **one scanner with component swap**:
1. Run scanner to degradation point A
2. Swap in new component (tube, detector) → known reset
3. Run to degradation point B
4. Route 1 on each segment with known onset = component install
5. Route 3: commissioning at each swap = anchor
6. **Validates Route 1 + 3, not Route 2**

## Z24 Mapping Table

| Z24 Concept | Testbed Equivalent |
|-------------|-------------------|
| Bridge span | Scanner unit |
| Intact span | Reference scanner |
| Damaged span | Sacrificial scanner |
| Tendon cut | Induced degradation protocol |
| Added mass | Accelerated aging dose |
| Accelerometer | QA phantom + comp channel |
| Modal frequency | QA metric (HU, noise, uniformity) |
| Mode shape | Drift direction in metric space |
| Pre-damage test | Phase 0 baseline |
| Post-damage test | Phase 1 checkpoints + Phase 3 final |
| Ground truth (cut known) | Ground truth (dose known) |