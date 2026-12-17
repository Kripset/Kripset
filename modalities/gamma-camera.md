# Gamma Camera — SPECT / Planar Scintigraphy

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| Collimator | Lead septa deformation, corrosion | Resolution (FWHM) degradation, sensitivity change |
| Crystal (NaI) | Radiation damage, moisture ingress, yellowing | Energy resolution (FWHM) degradation, sensitivity drop, non-uniformity |
| PMT array | Gain decay, dynode fatigue, tube death | Uniformity flood decay, centroid shift, dead zones |
| Electronics | Preamp gain drift, ADC nonlinearity | Energy peak shift, linearity loss, spatial distortion |
| Calibration | Daily/weekly flood (Co-57/Tc-99m), center-of-rotation (COR), intrinsic/extrinsic uniformity absorbs drift | M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** source → collimator → crystal → PMT array → Anger logic → ADC → image
- **Physics constraint:** collimator geometry fixed (resolution ∝ hole diameter/length, sensitivity ∝ hole area); Poisson counting statistics; intrinsic vs. extrinsic uniformity separation; COR geometry fixed
- **Physical clock:** scan-count, accumulated counts, PMT hours, crystal dose

## The Three Routes

- **Route 1:** Daily flood (Co-57/Tc-99m) — intrinsic/extrinsic uniformity, energy resolution, peak position + weekly COR + monthly NEMA NU-1 phantom (spatial resolution, sensitivity, count-rate, uniformity) + PMT gain map from service mode
- **Route 2:** Fleet of identical models across sites, keyed by PMT serial/lot, crystal serial, collimator serial
- **Route 3:** Acceptance/commissioning test report (NEMA NU-1 full) + component factory data + COR calibration at install

## Target Verdicts

- **Certified constancy:** true resolution/sensitivity/uniformity within δ of commissioning despite daily flood/baseline resets
- **Longitudinal trial QA:** measured count change (therapy response, dosimetry) — true biology or equipment drift?
- **Replacement timing:** set-valued prediction band for PMT/crystal/collimator failure under calibration masking
- **Multi-site harmonization:** Site A's NEMA metrics vs. Site B's commissioning — within δ?

## Drift Induction (Staged-Drift Testbed)

- Added attenuators at collimator face (resolution/sensitivity surrogate)
- PMT gain offsets via high-voltage adjustment
- Crystal light-yield surrogate (neutral density filters)
- COR offset injection
- Between stages: let daily flood + COR recalibration absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: PMT swaps, crystal replacements, collimator swaps, calibrations, software versions
- Per-study DICOM: energy window, zoom, matrix size, acquisition time, isotope/activity
- Daily/weekly QA: flood uniformity, energy resolution, peak position, COR
- Monthly/quarterly NEMA NU-1 phantom
- Fleet records: same-model units at other sites

## Caveats

- Daily flood is high-frequency — surviving signal lives in compensation channel (PMT gain factors, energy peak tracking), not the flood image output
- PMT lot variation is real — Route 2 must model between-PMT variance
- Source decay (Co-57 272d, Tc-99m 6h) is known — phantom counts must be decay-corrected
- Collimator swap changes resolution/sensitivity — segment by collimator type/serial
