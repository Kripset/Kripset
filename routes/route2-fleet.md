# Route 2 — Matched Fleet / Cohort (Peer Machines)

## Universal Principle

A fleet of same-model, same-configuration machines from the same generation is the "sibling cohort." One machine's slow drift is another's preserved structure — the fleet average *is* the reference state when synchronized on physical clock (hours, counts, fractions), not calendar date.

## Per-Modality Fleet Matching Keys

| Modality | Matching Keys (Must Match) | Tolerated Variation |
|----------|---------------------------|---------------------|
| **CT** | Model, detector type (CdTe/Gd2O2S), slice count, software gen, kVp range | Tube serial, install site, workload |
| **MRI** | Field strength, vendor, coil suite, gradient system, software gen | Site shim, RF cabinet, workload |
| **PET/SPECT** | Detector crystal (LSO/LYSO/BGO), ring geometry, TOF capability, software gen | Coincidence window, energy window |
| **X-ray/Fluoro** | Detector type (CsI/a-Se/Gd2O2S), pixel pitch, AEC mode, generator type | Table, collimator, workload |
| **Ultrasound** | Platform, probe type (phased/linear/convex), beamformer gen, software gen | Cable length, footprint |
| **Linac** | Energy (6/10/15/18 MV), MLC type, imaging panel, software gen | Room temp, room humidity |
| **Gamma Camera** | Crystal (NaI thickness), PMT count, collimator set, software gen | Room temp, flood source |

## What Route 2 Recovers

From RSR Theorem R2:
- **Finite ambiguity** (≤ p candidates) when one fleet machine anchors as "young"
- **Exact recovery** when fleet spans the full drift path and onset dates known for a subset
- **Self-check:** residual of low-rank fit to *inter-machine* differences at fixed physical age measures departure from "same drift directions" assumption

## Synchronization: Physical Clock, Not Calendar

| Wrong | Right |
|-------|-------|
| "3 years old" | "4,200 scan-seconds" (CT) |
| "Installed 2021" | "1.2M counts" (PET) |
| "5000 fractions" | "2.8M MU" (Linac) |

**Every modality needs its clock:**
- CT: scan-seconds × mA (tube), frame count (detector)
- MRI: gradient duty-cycle hours, RF transmit hours
- PET/SPECT: coincidence counts, single rates
- X-ray/Fluoro: kVp×mAs×seconds, frame count
- Ultrasound: transmit hours per element
- Linac: MU, leaf distance, gantry angle-hours
- Gamma Camera: accumulated counts per PMT block

## Fleet Data Requirements

1. **Install base list** with serial numbers, model, config, install date
2. **Component-level physical clocks** per machine (not just install date)
3. **QA series** from each machine (Route 1 data)
4. **Service logs** for change-point alignment (swaps, upgrades)

## Segmentation Strategy

- **Primary:** Model × Config × Software Generation (the "drift cohort")
- **Secondary:** Physical age bins (e.g., 0-1K hrs, 1K-5K hrs, 5K-10K hrs)
- **Tertiary:** Workload intensity (low/med/high duty cycle)

## Practical Workflow

```python
# Pseudocode
def build_fleet_cohort(model, config, sw_gen, age_bins):
    machines = query_fleet(model, config, sw_gen)
    
    # Synchronize on physical clock
    for m in machines:
        m.physical_clock = compute_clock(m)  # modality-specific
        m.age_bin = bin_physical_clock(m.physical_clock, age_bins)
    
    # Within each age bin: fleet average = reference state
    for bin in age_bins:
        cohort = [m for m in machines if m.age_bin == bin]
        if len(cohort) >= 3:  # min for residual self-check
            ref_state = fleet_average(cohort, qa_metric)
            drift_residual = low_rank_residual(cohort, rank=drift_dim)
            if drift_residual < threshold:
                # Fleet validates "same drift directions" assumption
                for m in cohort:
                    m.route2_baseline = project_to_preserved(m.qa, ref_state)

# Anchor: find "young" machine(s) in fleet with known early QA
anchors = [m for m in machines if m.physical_clock < young_threshold]
if anchors:
    # Theorem R2: one anchor gives finite ambiguity
    for m in machines:
        m.set_route2 = rsr_route2(m, anchors, fleet_drift_space)
```

## Why This Beats Patient Cohort Studies

| Patient Cohort | Equipment Fleet |
|----------------|-----------------|
| "Same disease" = noisy label | "Same model/config" = **exact spec match** |
| Age synchronization = birthday | Age synchronization = **physical clock** (counts, hours, MU) |
| Drift directions = unknown | Drift directions = **component topology** (known) |
| N = dozens, sparse | N = hundreds to thousands, **scheduled QA** |
| Self-check = p-value | Self-check = **deterministic residual** on same-model machines |

## Caveats

- **Software upgrades** are nuisance change points — segment by SW generation
- **Component swaps** reset physical clock for that component — track by serial
- **Phantom differences** across sites — standardize phantom or correct
- **Site environment** (temp, humidity, power) — usually minor vs. component drift
- **Survivorship bias** — retired machines drop out; weight by survival probability

## Z24 Analog

Z24 bridge: 5 identical spans, 1 damaged, 4 intact → intact spans = reference.
Equipment: Fleet of 50 identical scanners, 1 degrading → 49 intact = reference.
**Difference:** Z24 damage was staged; equipment drift is natural. But the *math* is identical — intact machines define the preserved structure L.