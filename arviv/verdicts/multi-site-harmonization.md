# Verdict: Multi-Site Harmonization

## What It Claims

"Across this network of N machines, the **residual performance differences after drift correction** are quantified. Sites that differ beyond machine-to-machine variation are identified. A *harmonized* dataset is produced where each measurement is corrected to a common reference state."

## Why This Matters

Multi-site imaging (network QA, clinical trials, AI training data, radiomics) assumes that "same protocol = same image." Reality:

1. **Between-site variation** at commissioning: 2–5% for CT HU, 5–10% for MRI SNR, 3–8% for PET SUV
2. **Within-site drift** over time: adds 1–3%/year on top
3. **Auto-calibration diverges** — each site's compensation channel adapts differently
4. **Protocol "same" ≠ physics same** — kVp/mA differ, reconstruction differs, software differs

Current "harmonization" = phantom scan at enrollment + annual check. It **does not** correct for:
- Site-specific drift trajectories
- Component-level aging differences
- Software version effects
- Environmental confounders (temp, humidity)

RSR harmonizes by recovering each site's *trajectory from its own anchor* and projecting to a common clock.

## RSR Mechanism

```
For each site i in network:
  1. Route 3: site-specific M₀ (commissioning / accreditation)
  2. Route 1: site-specific drift trajectory M_i(t) from QA + comp channel
  3. Route 2: fleet cross-check at site's clock → flags anomalous sites

Harmonization target:
  M_ref(t) = fleet mean trajectory at clock t  (or protocol spec target)

Correction factor per site-timepoint:
  C_i(t) = M_ref(t) / M_i(t)   (per metric)

Harmonized measurement:
  Y_harmonized = Y_measured × C_i(t)
```

## Output Format

```yaml
network: National Oncology Network (47 CT scanners, 5 models)
reference: Fleet mean trajectory (Model X, software 3.2)

site_reports:
  - site: 001 (Model X, s/n 12345, tube 2023-01)
    clock: 5,200 scan-sec
    metrics:
      water_HU:  0.3 (ref: 0.0)   →  C = 1.000
      noise:     6.8 (ref: 6.5)   →  C = 0.956
      uniformity: 3.1 (ref: 2.8)  →  C = 0.903
    flag: noise elevated; uniformity drift accelerating
    
  - site: 042 (Model X, s/n 12358, tube 2024-06)
    clock: 1,100 scan-sec
    metrics:
      water_HU:  −0.2 (ref: 0.0)  →  C = 1.000
      noise:     6.4 (ref: 6.5)   →  C = 1.016
      uniformity: 2.7 (ref: 2.8)  →  C = 1.037
    flag: PASS (within machine variation)

  - site: 017 (Model Y, s/n 98765, tube 2022-11)
    clock: 8,900 scan-sec
    metrics:
      water_HU:  1.8 (ref: 0.0)   →  C = 0.998 (diff model offset)
      noise:     8.2 (ref: 6.5)   →  C = 0.793
      uniformity: 4.5 (ref: 2.8)  →  C = 0.622
    flag: CRITICAL — detector aging, replacement needed

harmonized_dataset:
  correction_applied: per-site, per-timepoint, per-metric
  residual_intersite_variation:
    water_HU:  0.15 HU (target: < 0.5 HU)
    noise:     0.12 SD (target: < 0.3 SD)
    uniformity: 0.15% (target: < 0.5%)
```

## What This Enables

| Use Case | Without Harmonization | With RSR Harmonization |
|----------|----------------------|------------------------|
| **AI training** | Model learns site artifacts + anatomy | Model learns anatomy only |
| **Radiomics** | Features confounded by site | Features comparable across sites |
| **Trial imaging** | Site as random effect (loss of power) | Site drift corrected (recovered power) |
| **Network QA** | "All sites pass annual" (binary) | Quantified residual differences + trajectories |
| **Fleet management** | Reactive (site calls with problem) | Proactive (site 017 needs detector in 3 months) |

## Per-Modality Harmonization Targets

| Modality | Primary Harmonization Metric | Target Residual |
|----------|------------------------------|-----------------|
| **CT** | Water HU, noise, uniformity | < 0.5 HU, < 0.3 SD, < 0.5% |
| **MRI** | SNR, geometric distortion | < 2%, < 0.5 mm |
| **PET/SPECT** | SUV (standardized uptake value) | < 3% (EANM/ACR target) |
| **X-ray/Fluoro** | DQE-proxy (SNR²/dose) | < 5% |
| **Ultrasound** | Resolution, penetration | < 5% |
| **Linac** | Output (cGy/MU), profile | < 0.5%, < 1% |
| **Gamma Camera** | Flood uniformity | < 1% integral |

## The Model-Generation Problem

Sites rarely have identical models. Harmonization across models/generations:

```
For different models A, B:
  1. Route 2: learn mapping at overlap clock values (if any)
  2. Route 3: use phantom cross-calibration (same phantom on A and B)
  3. If no overlap: physics-based model (e.g., DQE × geometry)
  4. Uncertainty: wider CI for cross-model harmonization
```

## Implementation Architecture

```
Network Harmonization Service
├── Ingest: QA databases, service logs, commissioning records (per site)
├── Segment: by component serial, software version, phantom
├── Route 1: per-site trajectory estimation
├── Route 2: fleet cross-check + population aging curves
├── Route 3: commissioning anchor per site
├── Harmonize: compute C_i(t) per site-timepoint
├── Validate: residual intersite variation < target?
├── Flag: sites exceeding residual threshold + trajectory alerts
└── Export: harmonization factors for image pipeline / AI training
```

## Validation

| Check | Method |
|-------|--------|
| **Residual intersite variation** | Compute MAD of harmonized phantom metrics across sites at same clock |
| **Drift correction accuracy** | Staged-drift testbed: induce known drift, verify C_i(t) recovers true state |
| **Trial endpoint impact** | Re-analyze trial with/without harmonization → compare power, bias |
| **AI generalization** | Train on harmonized vs. raw → test on held-out site |
| **Radiomics stability** | ICC of features across sites pre/post harmonization |

## Caveats

- **Harmonization ≠ standardization** — it corrects for *measured* drift; it cannot correct for *unmeasured* physics differences (e.g., different detector material)
- **Software upgrades** are the largest nuisance confound — segment by version; cross-version harmonization needs explicit mapping
- **Phantom differences** — if sites use different phantoms, cross-calibration is mandatory; otherwise, phantom drift is confounded with scanner drift
- **Correction confidence varies** — Route 3 exact anchor = high; Route 2 fleet-only = lower; propagate confidence
- **Not a substitute for protocol standardization** — same reconstruction, same kVp/mA, same phantom = best input to harmonization

## Bottom Line

Multi-site harmonization takes RSR from single-machine to **network scale**. It turns a fleet of drifting machines into a *calibrated measurement array* where each site's output is traceable to a common reference trajectory. The output isn't a certificate — it's a **correction tensor** (site × time × metric) that plugs into image pipelines, AI training, and trial analysis.
