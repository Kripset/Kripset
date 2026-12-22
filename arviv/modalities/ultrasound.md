# Ultrasound

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| Transducer array | Element dropout, sensitivity decay, impedance drift | Dropout maps, SNR loss, beam profile degradation |
| Beamformer | Delay drift, apodization errors | Lateral resolution (FWHM) growth, sidelobe increase |
| TGC (Time-Gain Comp) | Curve shift, non-linearity | Depth-dependent gain error, near/far field mismatch |
| Calibration | Daily/weekly phantom scans, service-mode element cal absorbs drift | M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** pulser → transducer elements → beamformer → TGC → envelope detection → scan conversion
- **Physics constraint:** speed of sound in soft tissue ≈ 1540 m/s (range 1450–1580); pulse-echo time-of-flight = 2 × depth / c; array geometry fixed; beamforming delay law = depth / c
- **Physical clock:** transducer hours, scan count, thermal cycles

## The Three Routes

- **Route 1:** AIUM/NEMA tissue-mimicking phantom (uniformity, dead zone, axial/lateral resolution, penetration, geometric accuracy) + service-mode element sensitivity maps + TGC curve verification
- **Route 2:** Fleet of identical transducers across sites, keyed by transducer serial number and lot
- **Route 3:** Acceptance/commissioning test report + transducer factory test data (element response, beam profile) + site installation qualification

## Target Verdicts

- **Certified constancy:** true sensitivity/uniformity/resolution within δ of commissioning despite TGC/element cal resets
- **Longitudinal trial QA:** measured volume/flow/elasticity change — true physiology or equipment drift?
- **Replacement timing:** set-valued prediction band for transducer element failure, beamformer degradation under calibration masking
- **Multi-site harmonization:** Site A's image quality metrics vs. Site B's commissioning — within δ?

## Drift Induction (Staged-Drift Testbed)

- Element sensitivity attenuators (element dropout/sensitivity surrogate)
- Beamformer delay injection (delay drift surrogate)
- TGC curve offset injection
- Between stages: let daily phantom scan + element cal absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: transducer swaps, element calibrations, beamformer recalibrations, software versions
- Per-scan DICOM: transmit voltage, TGC curve, dynamic range, focus depths, processing parameters
- Daily/weekly QA: phantom images, element sensitivity maps, beam profile measurements
- Fleet records: same-model transducers at other sites

## Caveats

- Element calibration is high-frequency (per-session or daily) — surviving signal lives in compensation channel (element gain factors), not the phantom image
- Transducer lot variation is real — Route 2 must model between-transducer variance
- Phantom aging: tissue-mimicking material properties change over time — use standardized phantoms with known aging curves
- Software/processing changes are nuisance change points — segment by version
