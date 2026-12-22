# Route 1 — Post-Change Excitation (The Person's Own Data)

## Universal Principle

The phantom *is* the controlled excitation. Daily/weekly QA scans of a known object, repeated under the same protocol, are the direct analog of the shaker on the Z24 bridge. The compensation channel (auto-calibration factors logged per session) is the high-frequency absorption record — M* in practice.

## Per-Modality Excitation Channels

| Modality | Phantom (Excitation) | Compensation Channel (M* Record) |
|----------|---------------------|----------------------------------|
| **CT** | Water/air phantom (HU, noise, uniformity) | mAs at fixed protocol (tube aging curve) |
| **MRI** | ACR/NEMA phantom (uniformity, geometry, T1/T2) | Prescan center frequency, transmit/receiver gain |
| **PET/SPECT** | NEMA NU-2 cylinder (uniformity, sensitivity, resolution) | Normalization factors, blank scan factors, well counter cross-cal |
| **X-ray/Fluoro** | PMMA/Al step wedge (DQE, SNR, HVL) | mAs/kVp at fixed thickness (AEC compensation) |
| **Ultrasound** | AIUM tissue-mimicking phantom (resolution, penetration, geometry) | Element sensitivity maps, TGC curve verification |
| **Linac** | Daily QA (output, profile, MLC, imaging) | Log-file params: MU/fraction, leaf speed, dose rate |
| **Gamma Camera** | Co-57/Tc-99m flood (uniformity, energy res, COR) | PMT gain factors, energy peak tracking |

## What Route 1 Recovers

From RSR Theorem R1:
- **Exact recovery** when regulation drifts along fixed directions (low-rank drift) and onset date + growth law known
- **Finite ambiguity** (≤ p candidates) when one old coordinate value anchors instead of onset date
- **Self-check:** residual of best rank-r fit to visit increments measures departure from drift assumption on *this machine's own data*

## Key Insight for Equipment

The "visits" are **QA sessions**. The "onset" is **installation/commissioning** (or component replacement). The "growth law" is **physics-based aging** (e.g., tube mAs ∝ √hours for anode wear; PMT gain decay ∝ accumulated counts). The "drift directions" are **component-specific** (tube, detector, coil, PMT — each moves along its own subspace).

## Data Requirements

1. **Time-ordered QA records** with consistent phantom + protocol
2. **Compensation channel logs** (auto-cal factors per session)
3. **Change-point markers:** component swaps, software upgrades, baseline resets (from service logs)
4. **Physical clock:** scan-seconds, MU, counts, hours — per component serial number

## Segmentation Strategy

- Segment by **component serial number** (tube, detector, coil, PMT block)
- Segment by **software version** (nuisance change point)
- Segment by **phantom instance** (phantom aging is real)

## Practical Workflow

```python
# Pseudocode
for component in [tube, detector, coil, pmt_block]:
    qa_series = load_qa_series(component.serial, phantom_id, protocol)
    comp_channel = load_compensation_log(component.serial)
    change_points = load_service_logs(component.serial)  # swaps, resets, sw versions
    
    # RSR Theorem R1
    for segment in segment_by_change_points(qa_series, change_points):
        drift_rank = estimate_drift_rank(segment.increments)
        if drift_rank <= p - 1:  # preserved directions exist
            preserved_space = learn_preserved_space(segment.increments, drift_rank)
            m0_set = rsr_route1(segment, preserved_space, onset_date, growth_law)
            report_set(m0_set, component, segment)
```

## Why This Beats Patient-Level Route 1

| Patient | Equipment |
|---------|-----------|
| Onset date unknown/uncertain | Install date / component swap date = **documented event** |
| Growth law = hypothesis | Growth law = **physics** (Arrhenius, power-law, Poisson) |
| Drift directions = hypothesis | Drift directions = **component topology** (known L) |
| Visits sparse, irregular | QA sessions **scheduled, frequent, protocol-locked** |
| Self-check = statistical | Self-check = **deterministic residual on known physics** |
