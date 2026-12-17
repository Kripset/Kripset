# Arviv — RSR Baseline Recovery for Medical Equipment

Evaluation framework for applying **RSR (Recovering a Forgotten Baseline)** to medical imaging and therapy equipment degradation.

## Core Thesis

The machine, not the patient, is the target. In medical equipment drift:
- **Physics rules**: component aging, output decay, calibration drift
- **Adaptation is documented**: auto-calibration, service-mode recalibrations, QA baseline resets absorb drift (Theorem M* in practice)
- **Preserved structure (L, t) is physical law**: topology fixed by design; constraints from conservation laws, quantum limits, reciprocity; aging monotone with physical counters

This passes all five RSR fit-tests where patient-level medicine fails Test 3 (HC1–HC4 are hypotheses there; here they're physics).

---

## Modality Coverage

| Modality | Drift Sources (A→A′) | Preserved Physics (L, t) | Route 1: Controlled Excitation |
|----------|---------------------|-------------------------|--------------------------------|
| **CT** | Tube output↓, HVL↑, detector gain decay, channel death | Imaging chain topology; $1/\sqrt{\text{dose}}$ noise; tube life in mAs/CTDIvol | Daily air cal + QA phantom (water/air), mAs compensation log |
| **MRI** | Gradient nonlinearity, RF coil sensitivity decay, shim drift, B0 drift | Gradient linearity physics; RF reciprocity; k-space topology | QA phantom (uniformity, geometric distortion), helium boil-off log |
| **PET/SPECT** | PMT gain decay, crystal light yield, attenuation cal drift | Detector geometry fixed; Poisson counting; SUV normalization | Uniform cylinder (NEMA NU-2), daily QC normalization factors |
| **X-ray/Fluoro** | Tube output↓, detector lag/ghosting, AEC chamber drift | Beam quality (HVL); quantum noise floor; AEC feedback loop | QC phantom (PMMA/Al), mAs/kVp compensation at fixed signal |
| **Ultrasound** | Transducer element dropout, beamformer delay drift, TGC shift | Array geometry fixed; $c \approx 1540$ m/s; pulse-echo physics | Tissue-mimicking phantom (AIUM), element sensitivity maps |
| **Linac (RT)** | Output, energy, MLC position, kV/MV imaging chain | Monitor chamber cal; MLC mechanics; beam profile physics | Daily QA (output, profile, MLC, imaging), log-file analysis |
| **Gamma Camera** | Uniformity flood decay, FWHM resolution, sensitivity | Collimator geometry; Poisson counts; intrinsic/extrinsic sep. | Daily flood (Co-57/Tc-99m), center-of-rotation, intrinsic uniformity |

---

## The Three Routes — Universal Pattern

**Route 1 (Post-change excitation):** Daily/weekly QA phantom scans — the phantom *is* the controlled excitation. Plus the compensation channel: auto-calibration factors logged by the system at every session.

**Route 2 (Matched cohort):** Fleet of same-model units across sites, keyed by serial-numbered components (tubes, detectors, coils, PMTs). Tighter than any clinical cohort.

**Route 3 (Archived baseline):** Acceptance/commissioning test report (mandatory per modality), factory acceptance test (FAT) data, and installation qualification (IQ/OQ) records.

---

## Evaluation Designs

1. **Staged-drift testbed (Z24 analog per modality):** Test/decommissioned unit, staged drift induction (filtration, attenuators, gain offsets, shim coils), auto-calibration absorbs it, baseline hidden, RSR recovers set, validated against known ground truth.

2. **Retrospective component-life study:** Service logs (component swaps, cal events, baseline resets, software versions) + per-session DICOM/log headers + QA records across component lifetime. Change points are *documented events* — unlike patient physiology.

3. **Fleet cross-section:** Same model, many sites, different component ages, same phantom. Calibrates Route 2 identification limits and finds unidentifiable lot-specific quirks.

---

## Target Verdicts (What Regulators/Users Pay For)

- **Certified constancy:** Is the true state within tolerance $\delta$ of commissioning, despite baseline resets? (IEC/IAEA/AAPM constancy requirements)
- **Longitudinal trial QA:** Certify whether a measured clinical change (SUV, ADC, HU, dose, volume) is true physiology vs. equipment drift. The confound certification every multi-year imaging trial lacks.
- **Replacement timing:** Set-valued prediction bands for component failure under calibration masking.
- **Multi-site harmonization:** Given Route 2 fleet data, is Site A's "in tolerance" actually within $\delta$ of Site B's commissioning?

---

## Project Structure

```
Arviv/
├── README.md                 # This file
├── modalities/
│   ├── ct.md
│   ├── mri.md
│   ├── pet-spect.md
│   ├── xray-fluoro.md
│   ├── ultrasound.md
│   ├── linac.md
│   └── gamma-camera.md
├── routes/
│   ├── route1-excitation.md
│   ├── route2-fleet.md
│   └── route3-archive.md
├── evaluations/
│   ├── staged-drift-testbed.md
│   ├── retrospective-component-life.md
│   └── fleet-cross-section.md
├── verdicts/
│   ├── certified-constancy.md
│   ├── longitudinal-trial-qa.md
│   ├── replacement-timing.md
│   └── multi-site-harmonization.md
└── theory/
    ├── rsr-fit-test.md
    ├── preserved-structure.md
    └── theorem-m-star.md
```

---

## Quick Start

```bash
# View modality details
cat modalities/ct.md

# View evaluation designs
cat evaluations/staged-drift-testbed.md

# View target verdicts
cat verdicts/certified-constancy.md
```

---

## Related

- **RSR Baseline-Recovery Project** — parent theory
- **Z24 Bridge Dataset** — structural health monitoring analog (ground truth via staged damage)
- **Theorem M*** — forgetting baselines normalise slow change; formal result practitioners would care about

---

*Codenamed **Arviv** — the evaluation framework that cuts across all medical hardware modalities.*