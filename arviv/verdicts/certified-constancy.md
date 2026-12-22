# Verdict: Certified Constancy

## What It Claims

"This machine's imaging performance has remained within a quantified envelope of its commissioning baseline, with the *drift trajectory* itself certified — not just the current snapshot passing thresholds."

## Why Regulators / Physicists Pay for This

Current QA (TG-142, ACR, IEC) is **threshold-based**: pass/fail against fixed action levels. It answers "is today OK?" but not:

1. **How far from baseline are we, really?** (Thresholds are wide; drift accumulates invisibly)
2. **Is the drift accelerating?** (Slow drift toward threshold = no warning)
3. **What is the machine's *actual* state vs. its *documented* state?** (Auto-calibration absorbs drift silently)
4. **When will we hit the threshold?** (Trend prediction needs baseline reference)

Certified constancy answers all four by recovering the baseline set and tracking the drift path.

## RSR Mechanism

```
1. Route 3: commissioning baseline M₀ (exact or set)
2. Route 1: drift trajectory from QA series + compensation channel
3. Route 2: fleet at same clock = cross-check
4. Combined: M₀ set ∩ drift path projection = certified envelope
5. Verdict: current state ∈ certified envelope? Diameter vs. threshold?
```

## Output Format

```yaml
machine: CT-0042 (Model X, s/n 12345)
component: X-ray tube (s/n 67890, installed 2023-03-15)
physical_clock: 4,200 scan-seconds × avg mA
commissioning_anchor: Route 3 (exact match, water phantom HU)
drift_path: Route 1 (onset 2023-03-15, mAs ∝ √hours)
fleet_check: Route 2 (z = 0.8, within machine variation)

certified_baseline_set:
  water_HU: [−2.1, +0.3]  (95% credible)
  noise_SD: [5.8, 6.4]    (95% credible)
  uniformity: [2.1, 3.4]  (95% credible)

current_state:
  water_HU: −0.9  ✓ in envelope
  noise_SD: 6.1   ✓ in envelope
  uniformity: 2.8 ✓ in envelope

certified_envelope_diameter: 2.4 HU  (threshold: 4 HU)
predicted_threshold_crossing: 2027-06 (mAs √hours law)
self_check: PASS (low-rank residual < 1e-3)
verdict: CERTIFIED CONSTANT (within envelope, trajectory known)
```

## Per-Modality Envelope Metrics

| Modality | Certified Metrics | Current QA Threshold | Envelope Improvement |
|----------|------------------|---------------------|---------------------|
| **CT** | Water HU, noise, uniformity, mAs@fixed protocol | ±5 HU, ±2 SD bands | Threshold → trajectory + horizon |
| **MRI** | SNR, uniformity, geometry, prescan freq | Broad bands | SNR trend + B1 drift path |
| **PET/SPECT** | Flood uniformity, sensitivity, normalization | Action limits | Sensitivity loss curve + horizon |
| **X-ray/Fluoro** | HVL, SNR, AEC mAs@PMMA | Action limits | DQE-proxy trajectory |
| **Ultrasound** | Resolution, penetration, geometry | Manual inspection only | First quantitative envelope |
| **Linac** | Output, profile, MLC, imaging panel | TG-142 action limits | MU drift curve + MLC path |
| **Gamma Camera** | Flood uniformity, energy res, COR | Action limits | PMT gain path + horizon |

## Regulatory Mapping

| Regulator / Standard | What Certified Constancy Adds |
|---------------------|-------------------------------|
| **TG-142** (Linac) | Trend + horizon vs. fixed action limits |
| **ACR CT/MRI accreditation** | Baseline-anchored envelope vs. pass/fail |
| **NEMA NU** (PET/SPECT) | Sensitivity trajectory certificate |
| **IEC 60601/62220** (X-ray) | DQE-proxy envelope over life |
| **AAPM/ACR US QA** | First quantitative baseline (currently manual) |
| **FDA 510(k)/PMA** | Longitudinal performance evidence for SaMD |

## Who Buys This

| Buyer | Why |
|-------|-----|
| **Hospital physicists** | Defense at accreditation, early warning |
| **Imaging networks** | Fleet-level uniformity, harmonization |
| **Service organizations (OEM/ISO)** | Predictive maintenance, part scheduling |
| **Regulatory bodies** | Evidence of maintained performance |
| **Clinical trial sponsors** | Site QA evidence for imaging endpoints |
| **Insurance / liability** | Documented performance history |

## Caveats

- **Envelope width depends on Route 3 quality.** Commissioning = gold anchor; without it, envelope widens (set-valued).
- **Growth law mis-specification** inflates the set — self-check (low-rank residual) catches this.
- **Compensation channel completeness** — if auto-cal logs are missing, envelope widens.
- **Not a replacement for safety QA** — certified constancy complements, doesn't replace, threshold QA for patient safety limits.
- **Requires component-level segmentation** — whole-machine envelope is too coarse to be useful.

## Bottom Line

Certified constancy turns QA from a **snapshot** into a **trajectory with a known anchor**. It converts RSR from theory into a product: a certificate that says "here is where this machine started, here is where it is, here is where it's going, and here's how confident we are."
