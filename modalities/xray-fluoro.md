# X-ray / Fluoroscopy

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| X-ray tube | Anode pitting, filament wear, bearing wear | Output fall, HVL creep, mAs-to-SNR growth |
| Detector (flat panel) | Gain decay, lag/ghosting, bad pixel growth | Noise increase (DQE drop), lag artifacts, uniformity shift |
| AEC chamber | Ion chamber sensitivity drift | mAs/kVp compensation at fixed detector signal |
| Filtration | Added filtration (window deposits, added Al/Cu) | HVL change, spectral hardening |
| Calibration | AEC auto-calibration, daily QC absorbs drift | M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** tube → filtration → patient → AEC chamber / detector → processing
- **Physics constraint:** quantum noise floor (SNR ∝ √dose); beam quality (HVL) monotone with filtration; AEC feedback loop: detector signal = f(kVp, mAs, filtration, patient) held constant
- **Physical clock:** tube life in mAs/kVp/heat units; detector hours; AEC chamber cumulative dose

## The Three Routes

- **Route 1:** QC phantom (PMMA/Al step wedge) scans + AEC compensation log (mAs/kVp at fixed phantom thickness = tube aging curve) + detector dark/bad pixel maps
- **Route 2:** Fleet of identical models across sites, keyed by tube serial number and detector serial number
- **Route 3:** Acceptance/commissioning test report + tube/detector factory acceptance test (FAT) data + AEC calibration curves at install

## Target Verdicts

- **Certified constancy:** true output/HVL/DQE within δ of commissioning despite AEC/auto-cal resets
- **Longitudinal trial QA:** measured dose/contrast change — true patient change or equipment drift?
- **Replacement timing:** set-valued prediction band for tube/detector/AEC chamber failure under calibration masking
- **Multi-site harmonization:** Site A's output/DQE vs. Site B's commissioning — within δ?

## Drift Induction (Staged-Drift Testbed)

- Added filtration (Al/Cu step wedges) — anode wear / window deposit surrogate
- mA offsets — tube output surrogate
- Detector gain/offset injection via service access
- AEC chamber sensitivity offset
- Between stages: let AEC auto-calibration + daily QC absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: tube replacements, detector replacements, AEC chamber swaps, calibration events, software versions
- Per-exposure DICOM: kVp, mAs, AEC mode, chamber used, detector gain state, processing parameters
- Daily/weekly QC: PMMA phantom images, mAs/kVp at fixed thickness, DQE/SNR measurements, bad pixel maps
- Fleet records: same-model units at other sites

## Caveats

- AEC auto-calibration is high-frequency (per-study or daily) — surviving signal lives in compensation channel (mAs history at fixed phantom), not the QC image output
- Detector lot variation is real — Route 2 must model between-detector variance
- Phantom aging: PMMA yellows under accumulated dose — use Al/Cu step wedges or model it
- Processing pipeline changes (software) are nuisance change points — segment by version
