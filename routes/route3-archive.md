# Route 3 — Archived Records / Commissioning Baseline (The Birth Certificate)

## Universal Principle

Commissioning data, factory acceptance test (FAT) records, and site acceptance test (SAT) reports are the "birth certificate" — the only record of the machine *before* drift began. Route 3 is the only route that can recover the *exact* initial state M₀, not a set, when the commissioning protocol matches the QA protocol.

## Per-Modality Archival Records

| Modality | Primary Archive | Secondary Archives |
|----------|-----------------|-------------------|
| **CT** | Factory FAT report (water phantom HU, noise, uniformity, resolution) | Site SAT, annual physicist survey, ACR accreditation phantom |
| **MRI** | Vendor site sign-off (SNR, uniformity, geometry, T1/T2, B1 map) | ACR phantom series, NEMA MS-1/2/3/4 records |
| **PET/SPECT** | NEMA NU-2/4 commissioning scan (sensitivity, resolution, scatter, uniformity) | Well counter cross-cal, dose calibrator linearity |
| **X-ray/Fluoro** | IEC 62220-1 DQE commissioning, HVL, AEC calibration curves | PMMA thickness series, annual QC |
| **Ultrasound** | AIUM/NEMA UD-2/3 commissioning (resolution, penetration, geometry) | Annual QA phantom scans |
| **Linac** | TG-142 commissioning baseline (output, profiles, PDD, MLC, imaging) | Monthly/annual TG-142 QA, log-file baselines |
| **Gamma Camera** | NEMA NU-1 commissioning (uniformity, resolution, energy res, COR) | Daily flood baseline, annual physicist survey |

## What Route 3 Recovers

From RSR Theorem R3:
- **Exact M₀ recovery** when commissioning protocol = QA protocol (same phantom, same geometry, same metrics)
- **Set-valued M₀** when protocols differ but preserved structure L is known (theoretical mapping)
- **No recovery** when commissioning metrics are disjoint from drift-sensitive metrics

## The Protocol Match Problem

| Scenario | Recovery |
|----------|----------|
| Commissioning used *same* water phantom, *same* ROI, *same* kVp/mA as daily QA | **Exact M₀** — direct anchor |
| Commissioning used NEMA phantom; daily QA uses vendor phantom | **Set M₀** — need cross-calibration (preserved L) |
| Commissioning measured DQE; daily QA measures HVL + SNR | **Partial** — only metrics in intersection recover |
| Commissioning lost / never done / different site | **Route 3 unavailable** — fall back to Routes 1+2 |

## Data Requirements

1. **Digitized commissioning report** — PDF → structured data (metrics, values, uncertainties)
2. **Protocol mapping table** — commissioning protocol ↔ daily QA protocol
3. **Phantom pedigree** — same phantom instance? Same model? Cross-cal data?
4. **Environmental conditions** at commissioning (temp, humidity, power) — for physics correction

## Practical Workflow

```python
# Pseudocode
def route3_recovery(machine, qa_series):
    commissioning = load_commissioning_record(machine.serial)
    if not commissioning:
        return None  # Route 3 unavailable
    
    # Check protocol match
    match = protocol_mapping(commissioning.protocol, qa_series.protocol)
    
    if match == "exact":
        # Theorem R3: exact M₀ recovery
        m0 = commissioning.metrics
        # Propagate forward with growth law to QA time
        m0_at_qa = propagate(m0, machine.physical_clock_at_qa, growth_law)
        return m0_at_qa
    
    elif match == "partial":
        # Theorem R3: set-valued via preserved structure
        L = load_preserved_structure(machine.modality)
        m0_set = rsr_route3(commissioning.metrics, L, match.intersection)
        return m0_set
    
    else:
        return None  # No recovery
```

## Commissioning → QA Protocol Mapping (Per Modality)

### CT
| Commissioning (FAT/SAT) | Daily QA | Mapping |
|------------------------|----------|---------|
| Water phantom: HU, noise, uniformity, resolution | Water phantom: HU, noise, uniformity | **Exact** for HU/noise/uniformity |
| Air scan: offset, noise | Not routine | Offset drift → separate channel |
| MTF (wire/edge) | Not routine | Resolution drift → not tracked daily |

### MRI
| Commissioning (SAT) | ACR Phantom QA | Mapping |
|---------------------|----------------|---------|
| SNR, uniformity, geometry, ghosting | SNR, uniformity, geometry, ghosting | **Exact** (ACR = NEMA MS subset) |
| T1/T2 accuracy | Not routine | T1/T2 drift → not tracked daily |
| B1 map | Not routine | B1 drift → prescan freq/ gain channel |

### PET/SPECT
| Commissioning (NEMA NU-2) | Daily QA (Cylinder) | Mapping |
|--------------------------|---------------------|---------|
| Sensitivity, resolution, scatter, uniformity | Uniformity, sensitivity (normalization) | **Exact** for uniformity/sensitivity |
| Resolution (line source) | Not routine | Resolution drift → not tracked daily |
| Scatter fraction | Not routine | Scatter drift → not tracked daily |

### X-ray/Fluoro
| Commissioning (IEC 62220-1) | Daily QA | Mapping |
|----------------------------|----------|---------|
| DQE, MTF, NPS | HVL, SNR, uniformity | **Partial** — DQE components vs. HVL/SNR |
| AEC calibration curve | AEC mAs at fixed PMMA | **Exact** for AEC channel |

### Ultrasound
| Commissioning (NEMA UD) | Daily QA | Mapping |
|------------------------|----------|---------|
| Resolution, penetration, geometry, contrast | Resolution, penetration, geometry | **Exact** for core metrics |
| Doppler accuracy | Not routine | Doppler drift → not tracked daily |

### Linac
| Commissioning (TG-142) | Daily QA (TG-142) | Mapping |
|----------------------|-------------------|---------|
| Output, profiles, PDD, MLC, imaging | Output, profiles, MLC, imaging | **Exact** for daily subset |
| Beam modeling data | Not routine | Modeling drift → log-file channel |

### Gamma Camera
| Commissioning (NEMA NU-1) | Daily Flood QA | Mapping |
|--------------------------|----------------|---------|
| Uniformity, resolution, energy res, COR | Uniformity, energy peak, COR | **Exact** for flood metrics |
| Resolution (bar phantom) | Not routine | Resolution drift → not tracked daily |

## Z24 Analog

Z24 bridge: Original construction drawings + as-built survey = "commissioning." Pre-damage dynamic testing = "first QA."
**Critical difference:** Bridge commissioning measured *modal parameters* (frequencies, mode shapes). Daily QA (ambient vibration) measured *different things*. The preserved structure L connected them.

Equipment: Commissioning often measures *comprehensive* metrics (DQE, MTF, resolution). Daily QA measures *subset* (HU, noise, uniformity). The preserved structure L (physics of component aging) connects them — if known.

## Practical Reality Check

| Modality | Commissioning Digitized? | Protocol Match? | Route 3 Viability |
|----------|-------------------------|-----------------|-------------------|
| **CT** | Often (vendor PDF) | High (water phantom standard) | **High** |
| **MRI** | Often (vendor + ACR) | High (ACR = standard) | **High** |
| **PET/SPECT** | Sometimes (NEMA NU reports) | Medium (cylinder vs. line source) | **Medium** |
| **X-ray/Fluoro** | Rarely (paper records) | Low (DQE vs. HVL) | **Low** |
| **Ultrasound** | Rarely | Low (no standard daily QA) | **Low** |
| **Linac** | Always (TG-142 mandatory) | High (daily = subset) | **Very High** |
| **Gamma Camera** | Sometimes | Medium (flood = subset) | **Medium** |

## Route 3 + Route 1 Hybrid (The Realistic Path)

When Route 3 is partial:
1. Use Route 3 for metrics with exact protocol match (anchor points)
2. Use Route 1 compensation channel for same metrics (drift trajectory)
3. Use preserved structure L to propagate to unmatched metrics
4. Result: **Set-valued M₀ with quantified uncertainty per metric**

This is the operational mode for most modalities — not pure Route 3, but Route 3 anchoring Route 1.