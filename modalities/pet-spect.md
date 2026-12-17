# PET/SPECT — Positron Emission Tomography / Single Photon Emission CT

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| PMT/SiPM | Gain decay, dark count rise, pixel death | Energy resolution (FWHM) degradation, count-rate nonlinearity, uniformity loss |
| Scintillator | Crystal yellowing, light yield decay, radiation damage | SUV bias, sensitivity drop, energy window shift |
| Attenuation CT | CT tube/detector drift (see CT modality) | μ-map bias → SUV bias in corrected images |
| Dead-time correction | Paralyzable/non-paralyzable model parameter drift | Count-rate linearity failure at high activity |
| Calibration | Daily normalization scan, blank scan, well counter cross-cal absorbs drift | M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** source → attenuation → detector geometry → electronics → reconstruction
- **Physics constraint:** Poisson counting statistics (variance = mean); detector geometry fixed; SUV = (activity_concentration × BW) / injected_dose normalization; dead-time model structure fixed
- **Physical clock:** scan-count, accumulated counts, detector hours, PMT/SiPM hours

## The Three Routes

- **Route 1:** NEMA NU-2 phantom scans (uniform cylinder, sensitivity, scatter fraction, count-rate performance, spatial resolution) + daily normalization factors + blank scan factors + well counter cross-calibration logs
- **Route 2:** Fleet of identical models across sites, keyed by detector block serial number, PMT/SiPM lot, crystal lot
- **Route 3:** Acceptance/commissioning test report (NEMA NU-2 full report) + component factory acceptance test (FAT) data + site-specific calibration factors at install

## Target Verdicts

- **Certified constancy:** true sensitivity/uniformity/resolution within δ of commissioning despite normalization resets
- **Longitudinal trial QA:** measured SUV change (response assessment, dosimetry) — true biology or equipment drift?
- **Replacement timing:** set-valued prediction band for detector block/PMT/SiPM failure under normalization masking
- **Multi-site harmonization:** Site A's SUV vs. Site B's commissioning — within δ?

## Drift Induction (Staged-Drift Testbed)

- Added attenuators in detector path (crystal/sensitivity surrogate)
- PMT/SiPM gain offsets via service access (high-voltage adjustment)
- Dead-time model parameter injection
- Blank scan / normalization scan factor manipulation
- Between stages: let daily normalization absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: detector block swaps, PMT/SiPM replacements, calibration events, software versions
- Per-scan DICOM: SUV scale factor, dead-time correction params, acquisition time, injected dose, decay correction
- Daily/weekly QA: normalization factors, blank scan factors, energy peak position, count-rate curves
- NEMA NU-2 phantom records: quarterly/annually
- Fleet records: same-model units at other sites

## Caveats

- Normalization scan is high-frequency (daily) — surviving signal lives in compensation channel (normalization factors), not the phantom output
- Crystal lot variation is real — Route 2 must model between-detector variance
- Phantom decay: Ge-68 rod half-life (271 days) is known, but phantom plastic can yellow
- Attenuation CT drift couples to PET SUV — joint CT+PET RSR needed for full chain
