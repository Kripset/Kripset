# CT — Computed Tomography

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| X-ray tube | Anode pitting, filament wear, bearing wear | Output fall, HVL creep, mAs-to-target-noise growth |
| Detector | Gain decay, channel death, afterglow | Ring artifacts, noise increase, uniformity shift |
| Filtration | Tube port beryllium window deposits | HVL change, spectral shift |
| Calibration | Daily air cal, gain recal, baseline resets after service | Absorbs drift — M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** tube → filtration → detector → calibration → reconstruction → protocol
- **Physics constraint:** quantum noise $\propto 1/\sqrt{\text{dose}}$ — links mAs growth to tube/detector degradation
- **Physical clock:** tube life in scan-seconds/mAs; DICOM headers record mAs, CTDIvol, kVp per scan

## The Three Routes

- **Route 1:** Daily/weekly QA phantom scans (water HU, air HU, noise, uniformity) + mAs compensation log at fixed protocols (the tube aging curve, written by the machine on every scan)
- **Route 2:** Fleet of identical models across sites, keyed by tube serial number
- **Route 3:** Acceptance/commissioning test report + component factory acceptance test (FAT) data

## Target Verdicts

- **Certified constancy:** true state within δ of commissioning despite baseline resets
- **Longitudinal trial QA:** measured HU change (emphysema, bone density) — true physiology or equipment drift?
- **Replacement timing:** set-valued prediction band for tube/detector failure under calibration masking

## Drift Induction (Staged-Drift Testbed)

- Added filtration (anode-wear surrogate)
- mA offsets (tube output surrogate)
- Detector gain changes via service access
- Between stages: let auto-calibration + baseline reset absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: tube replacements, calibration events, baseline resets, software versions
- Per-scan DICOM headers: mAs, CTDIvol, kVp, protocol, timestamp
- QA records: daily/weekly/monthly phantom scans
- Fleet records: same-model units at other sites

## Caveats

- Adaptation mechanism (calibration internals) is proprietary — RSR only needs observables, but state that A→A′ must be inferred
- Software upgrades are nuisance change points — segment by version
- Phantom aging (PMMA yellows under accumulated dose) — use water-equivalent phantoms or model it
- Adaptation is high-frequency (daily air cal) — most surviving signal lives in the compensation channel (mAs history), not the QA output channel
