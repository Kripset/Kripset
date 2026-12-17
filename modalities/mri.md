# MRI — Magnetic Resonance Imaging

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| Gradient coils | Nonlinearity drift, thermal expansion | Geometric distortion, slice profile change |
| RF coils | Element sensitivity decay, preamp gain drift | SNR maps change, uniformity shift |
| Shim system | Drift in shim currents, B0 inhomogeneity | Off-resonance, fat-water swap, ghosting |
| Helium level | Boil-off, cryostat vacuum loss | B0 drift rate increases, cold-shield warm-up |
| Calibration | Daily/weekly shield cal, prescan normalize, coil cal absorbs drift | M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** B0 → RF transmit → gradient encoding → RF receive → k-space → reconstruction
- **Physics constraint:** Larmor equation ($\omega = \gamma B_0$); gradient linearity (harmonic
  balls); RF reciprocity principle; relaxation physics (T1/T2 bounded by tissue)
- **Physical clock:** scanner hours, helium level, cumulative gradient duty cycle

## The Three Routes

- **Route 1:** ACR/NEMA QA phantom (uniformity, geometric accuracy, low-contrast detectability, T1/T2 standards) + prescan values (center frequency, transmit gain) logged per scan
- **Route 2:** Fleet of identical models across sites, keyed by coil serial number and gradient
  serial
- **Route 3:** Site acceptance/commissioning test report + shim cal report + coil factory data

## Target Verdicts

- **Certified constancy:** true gradient/RF state within δ of commissioning despite baseline resets
- **Longitudinal trial QA:** measured ADC/volume/B1+ change — true biology or equipment drift?
- **Replacement timing:** set-valued prediction band for coil element failure, gradient
  degradation, or cold-head service

## Drift Induction (Staged-Drift Testbed)

- Deliberate shim offsets (B0 drift surrogate)
- Attenuator changes in RF chain (coil gain surrogate)
- Gradient delay injection (eddy-current surrogate)
- Between stages: let prescan normalization absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: coil swaps, shim calibrations, cryogen fills, software versions
- Prescan values in DICOM headers: center frequency, transmit gain, receiver gain
- ACR/NEMA phantom records: weekly/monthly
- Fleet records: same-model units at other sites

## Caveats

- Prescan normalization is high-frequency (per-scan) — most surviving signal is in the
  compensation channel, same as CT's mAs
- Coil element failure can be lot-specific — Route 2 must model between-coil variance
- Phantom decay is slow but real — T1/T2 standards age
