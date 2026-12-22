# Linac — Linear Accelerator (Radiation Therapy)

## Drift Sources (A→A′)

| Component | Drift Mechanism | Observable Signature |
|-----------|----------------|---------------------|
| Electron gun / target | Wear, contamination | Output constancy drop, energy shift, profile change |
| Monitor chamber | Sensitivity drift, gas composition change | Output reading vs. true dose divergence |
| MLC (Multi-Leaf Collimator) | Leaf position drift, motor wear, calibration decay | Leaf position error, tongue-and-groove effect change, interleaf leakage |
| kV/MV imaging chain | Detector gain decay, panel lag, geometry shift | Imaging dose/quality change, CBCT geometry accuracy |
| Bending magnet / waveguide | Field drift, frequency drift | Energy, profile, symmetry change |
| Calibration | Daily QA (output, profile, symmetry, MLC, imaging) absorbs drift | M* in practice |

## Preserved Structure (L, t)

- **Topology fixed by design:** electron gun → waveguide/bending magnet → target → flattening filter/FFF → monitor chamber → MLC → jaws → patient / imaging detector
- **Physics constraint:** monitor chamber calibration traceable to standard; MLC mechanics (leaf width, travel range) fixed; beam profile physics (penumbra, flatness/symmetry bounds); energy-specifies depth dose (TPR20/10)
- **Physical clock:** monitor units (MU), gantry hours, MLC leaf cycles, imaging frames

## The Three Routes

- **Route 1:** Daily QA (output, energy, profile, symmetry, MLC leaf positions, kV/MV imaging QA) + log-file analysis (Trajectory/LogCheck/Machine Log) — MU-per-fraction, leaf speed errors, dose rate constancy + output factors
- **Route 2:** Fleet of identical models across sites, keyed by linac serial number, MLC serial, imaging panel serial
- **Route 3:** Acceptance/commissioning test report (AAPM TG-142, TG-51, TG-179) + component factory data + baseline log files at install

## Target Verdicts

- **Certified constancy:** true output/energy/MLC/imaging within δ of commissioning despite daily QA baseline resets
- **Longitudinal trial QA:** measured dose/volume change in trial QA phantom — true machine drift or patient anatomy change?
- **Replacement timing:** set-valued prediction band for output/MLC/imaging component failure under daily QA masking
- **Multi-site harmonization:** Site A's TG-142 metrics vs. Site B's commissioning — within δ? (crucial for multi-center RT trials)

## Drift Induction (Staged-Drift Testbed)

- Monitor chamber sensitivity offset injection
- MLC leaf position calibration offset
- kV/MV imaging panel gain/geometry offset
- Bending magnet current offset (energy surrogate)
- Between stages: let daily QA + auto-calibration absorb it. Hide baseline. RSR recovers. Unhide. Validate.

## Data Sources

- Service logs: component swaps (gun, target, chamber, MLC, panel), calibrations, baseline resets, software versions
- Daily QA logs: output, energy, profile, symmetry, MLC, imaging
- Machine log files: MU, dose rate, leaf positions, gantry angles, errors (Trajectory, iView, kV/MV logs)
- TG-142/TG-179 records: monthly/annually
- Fleet records: same-model units at other sites

## Caveats

- Daily QA is high-frequency — surviving signal lives in compensation channel (output factors, log-file parameters), not the QA measurement output
- MLC lot variation is real — Route 2 must model between-MLC variance
- Log-file formats are vendor-specific and change with software — segment by version
- Multi-vendor fleets need cross-calibration — Route 2 works best within vendor/model
