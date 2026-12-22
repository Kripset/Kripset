# Verdict: Longitudinal Trial QA

## What It Claims

"Site performance drift during a multi-year imaging trial is **measured and corrected for**, not assumed absent. Imaging endpoints are interpreted against each site's *time-varying* true performance, not a frozen assumption of constancy."

## Why Trial Sponsors Pay for This

Multi-site longitudinal trials (oncology, neurology, cardiology) assume site constancy for years. In reality:

1. **Sites drift** — tubes age, detectors lose gain, coils detune, software changes
2. **Auto-calibration masks drift** — QA passes while the *actual* imaging physics shifts
3. **Endpoint drift** — tumor volume, lesion count, plaque volume measured on drifting systems
4. **Site × time confound** — is the change the drug or the scanner?
5. **Site dropout** — scanner replaced mid-trial → site effectively changes identity

Trial imaging QA (e.g., ACR-accreditation at enrollment, annual phantom scans) **checks thresholds** but does not **track trajectories**. RSR turns trial QA into a drift-corrected measurement.

## RSR Mechanism

```
1. Route 3: each site's commissioning/accreditation baseline M₀
2. Route 1: each site's phantom QA trajectory during trial
   - Compensation channel: mAs@fixed protocol, prescan gain, normalization factors
3. Route 2: fleet of trial sites (same model) at same clock = cross-check
4. Combined: per-site, per-timepoint certified performance envelope
5. Correct imaging endpoints: endpoint_measured / site_correction(t)
```

## Output Format

```yaml
trial: ONCOLOGY-2027
site: 14 (Model X CT, s/n 12345)
component: X-ray tube (installed 2024-02, mid-trial replacement 2026-08)

timepoint_performance:
  - date: 2025-01
    clock: 1,800 scan-seconds
    HU_correction: +0.4
    noise_ratio: 1.02
    correction_confidence: HIGH (Route 3 exact anchor)
    
  - date: 2025-12
    clock: 3,900 scan-seconds
    HU_correction: +0.9
    noise_ratio: 1.05
    correction_confidence: HIGH
    
  - date: 2026-09  # post tube swap
    clock: 300 scan-seconds (new tube)
    HU_correction: −0.2  (reset by new tube)
    noise_ratio: 0.99
    correction_confidence: MEDIUM (Route 2 fleet-based, new component)

endpoint_correction:
  tumor_volume:  volume_measured × (noise_ratio)^−1.5  # physics-based scaling
  site_flag:     PASS (correction confidence HIGH throughout)
```

## What Changes for Trial Sponsors

| Current Practice | With RSR Trial QA |
|------------------|-------------------|
| Annual phantom scan pass/fail | Continuous trajectory per site per component |
| Assumed site constancy | Measured site drift, corrected in endpoint |
| Scanner replacement = site requalification from scratch | Route 3 + Route 2 re-anchor in days, not months |
| Drift discovered at analysis (too late) | Drift tracked in real time, flagged as confound |
| Site QA = compliance checkbox | Site QA = measurement uncertainty for endpoint |

## Per-Modality Trial Relevance

| Trial Type | Modality | Drift Threat to Endpoint |
|-----------|----------|--------------------------|
| Oncology (RECIST) | CT, MRI | Tumor volume, density, enhancement |
| Neurology (amyloid, atrophy) | MRI, PET | Cortical thickness, amyloid uptake |
| Cardiology | CT (Ca), MRI, US | Coronary calcium, plaque volume, EF |
| Musculoskeletal | X-ray, MRI | Joint space width, cartilage volume |
| Radiation therapy trials | Linac | Dose delivered, target coverage |
| Nuclear medicine trials | PET, SPECT | SUV quantitation, uptake ratios |
| Ophthalmology | US, OCT (analog) | Retinal thickness |

## Statistical Integration

```
# Mixed-effects model with drift correction
endpoint_ijkt ~ treatment + site + time + 
                site_drift_correction(t) + error

site_drift_correction(t) = f(RSR Route 1 trajectory, Route 3 anchor)
```

- **Site as random effect** absorbs between-site differences
- **Drift correction as time-varying covariate** absorbs within-site drift
- **Correction confidence** enters as measurement-error weight
- **Without RSR:** drift is absorbed into residual error → power loss, biased estimates
- **With RSR:** drift is modeled → recovered power, unbiased estimates

## Output Artifacts

| Artifact | Consumer |
|----------|----------|
| Per-site drift certificate (monthly) | Trial QA committee |
| Endpoint correction factors per site-timepoint | Statistical analysis team |
| Drift confound flags (site-timepoint) | Data monitoring committee |
| Mid-trial scanner swap re-anchoring report | Regulatory submission |
| Site harmonization report (fleet cross-check) | Steering committee |

## Regulatory Mapping

| Standard | Relevance |
|----------|-----------|
| **FDA imaging endpoint guidance** | Site qualification + drift monitoring |
| **EMA imaging charter** | Longitudinal QA requirements |
| **ACR accreditation** | Baseline + annual — extended by RSR to continuous |
| **ISO 20916** (IVD trials) | Analogous device performance tracking |
| **ICH E9 (R1)** | Estimands — drift correction = intercurrent event handling |

## Caveats

- **Requires phantom QA continuity** — sites that skip phantom scans break Route 1
- **Component swaps mid-trial** are change points — segment; use fleet to re-anchor fast
- **Software upgrades** — must be logged; nuisance change point
- **Correction ≠ perfect endpoint recovery** — physics-based scaling has limits (e.g., HU drift on noise-sensitive endpoints)
- **Blinding** — QA team and endpoint team must be separated to avoid bias

## Bottom Line

Longitudinal trial QA converts site drift from an **uncontrolled confound** into a **modeled covariate**. RSR provides the missing piece: a defensible, per-site, per-timepoint estimate of what the scanner *would have measured* on a machine in its commissioning state.
