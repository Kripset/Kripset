# Theory: Preserved Structure (L) in Medical Equipment

## What Is Preserved Structure?

In RSR, the preserved subspace **L** is the set of directions in latent space that are *unaffected* by the alteration (drift/damage). The theorem states: recovery of M₀ is possible *iff* drift lies in a low-rank subspace and L = its orthogonal complement has sufficient dimension.

For medical equipment, **L is not discovered — it is known from component topology.**

## Component-Level Preserved Structure

Each component defines its own latent subspace. The alteration (aging) of one component affects only its subspace. Other components' subspaces are preserved.

```
Whole machine latent space = ⊕ (component subspaces)
                           = tube_space ⊕ detector_space ⊕ ...
```

When **tube ages**:
- **Destroyed subspace (tube_space):** anode wear direction, filament wear direction
- **Preserved subspaces (L):** detector_space, geometry_space, electronics_space

When **detector ages**:
- **Destroyed subspace (detector_space):** gain drift, noise increase, bad pixel growth
- **Preserved subspaces (L):** tube_space, geometry_space, electronics_space

## Per-Modality Preserved Structure Table

### CT
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **X-ray tube** | anode_roughness, filament_emission | detector_pixel_gain, geometry, electronics |
| **Detector** | pixel_gain, pixel_noise, bad_pixels | tube_spectrum, geometry, electronics |
| **Gantry/mechanics** | bearing_wear, wobble | tube, detector, electronics |
| **DAS/electronics** | offset_drift, gain_drift | tube, detector, geometry |

### MRI
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **Gradient coils** | eddy_current, linearity, heating | RF_coil_sensitivity, B0_homogeneity, geometry |
| **RF transmit coil** | B1_efficiency, SAR_limit | gradient_linearity, B0, geometry |
| **RF receive coil** | element_sensitivity, SNR | gradient, B0, B1_transmit, geometry |
| **Shim/B0** | field_drift | gradients, RF, geometry |
| **Electronics** | gain_drift, phase_drift | all physics subsystems |

### PET/SPECT
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **Detectors (PMT/SiPM)** | gain, energy_resolution, timing | geometry, crystal_map, electronics |
| **Crystals** | light_yield, radiation_damage | PMT_gain, geometry, electronics |
| **Electronics/DAQ** | coincidence_window, dead_time | detectors, crystals, geometry |
| **Bed/mechanics** | positioning_accuracy | all detector physics |

### X-ray/Fluoro
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **X-ray tube** | anode_wear, filtration_change | detector_gain, geometry, AEC_logic |
| **Detector panel** | pixel_gain, lag, ghosting | tube_spectrum, geometry, AEC_logic |
| **AEC system** | calibration_drift | tube, detector, geometry |
| **Generator** | kVp/mA_accuracy | tube, detector, geometry |

### Ultrasound
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **Probe elements** | sensitivity, coupling, dropout | beamformer, geometry, electronics |
| **Beamformer** | delay_accuracy, apodization | probe_elements, geometry |
| **Electronics** | gain, phase | probe, beamformer, geometry |
| **Mechanics** | wobble, alignment | all electronics |

### Linac
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **Gun/magnetron** | output_droop, spectrum_change | MLC, imaging_panel, beam_optics |
| **MLC** | leaf_position, speed, interdigitation | gun, imaging_panel, beam_optics |
| **Imaging panel (kV/MV)** | gain, noise, uniformity | gun, MLC, beam_optics |
| **Beam optics (flattening filter)** | profile_drift | gun, MLC, imaging_panel |
| **Mechanics (gantry, couch)** | isocenter_accuracy | all beam components |

### Gamma Camera
| Component | Latent Variables (Drift) | Preserved L (Unaffected) |
|-----------|-------------------------|-------------------------|
| **PMT blocks** | gain, energy_res, linearity | crystal, collimator, geometry |
| **Crystal (NaI)** | light_yield, cracking | PMT_gain, collimator, geometry |
| **Collimator** | septal_penetration, damage | PMT, crystal, geometry |
| **Electronics** | energy_window, ADC_gain | PMT, crystal, collimator |

## Mathematical Form

Let the machine state be decomposed:
```
M = M_tube ⊕ M_detector ⊕ M_geometry ⊕ M_electronics ⊕ ...
```

Each component has its own alteration (drift) manifold:
```
A_tube(t) ⊂ M_tube      (e.g., 1D: anode wear)
A_detector(t) ⊂ M_detector   (e.g., 2D: gain + noise)
```

The **preserved structure** for tube alteration is:
```
L_tube = M_detector ⊕ M_geometry ⊕ M_electronics ⊕ ...
```

Dimension of L_tube = dim(M) - dim(A_tube) ≫ 1 (typically 10+ vs. 1-3)

## Why This Makes RSR Exact

In structural engineering, L is *learned* from the intact spans (empirical). In equipment, L is *known* from design (a priori).

| Aspect | Structures | Equipment |
|--------|------------|-----------|
| **L is** | Learned from data | Known from component topology |
| **Dimension of L** | Estimated | Known exactly |
| **Uncertainty in L** | Statistical | Zero (if segmentation correct) |
| **Theorem applicability** | Approximate | **Exact** |

## Practical Use: Segment by Component Serial

The key operational rule: **never run RSR on whole-machine metrics without segmenting by component.**

```
Wrong:
  qa_series = all_CT_metrics(t)
  rsr(qa_series)  # mixes tube + detector + electronics drift

Right:
  for component in [tube, detector, electronics]:
    segment = qa_series[component.serial, phantom, protocol]
    L = preserved_space(component)
    m0_set = rsr(segment, L, onset, growth_law)
```

## Growth Laws per Component (Deterministic)

| Component | Physical Clock | Growth Law | Parameters |
|-----------|---------------|------------|------------|
| **CT tube** | scan-sec × mA | mAs_comp = a + b·√clock | a=initial, b=wear_rate |
| **CT detector** | accumulated dose | gain_drift = a·exp(−clock/τ) | a, τ=radiation hardness |
| **MRI gradient** | duty-cycle hours | eddy_current = a·log(1+clock) | a, saturation |
| **PET detector** | coincidence counts | gain_drift = a·clock^b | a, b≈0.5 |
| **Linac gun** | MU | output_droop = a + b·√MU | a, b |
| **Gamma PMT** | counts | gain_drift = a·exp(−clock/τ) | a, τ |

These are **not fitted** — they come from physics (Arrhenius, power-law, Poisson statistics). The RSR growth law input is a *physics formula with unknown parameters*, estimated from early QA.

## The Self-Check on L

RSR provides a deterministic self-check: the low-rank residual of the drift model.

```
residual = || qa_increments − projection_to_drift_subspace ||

If residual > threshold:
  - Drift is not low-rank (violates fit test 2)
  - Or segmentation is wrong (mixed components)
  - Or growth law is wrong (physics misspecified)
  - Or nuisance change point (SW upgrade, protocol change)
```

This self-check runs on **every machine's own data** — no fleet needed.

## Z24 Analogy

| Z24 | Equipment |
|-----|-----------|
| 5 spans, 1 damaged | Machine = 5 components, 1 aging |
| Intact spans = reference | Other components = L (preserved) |
| Damage = cut tendon | Aging = anode wear / gain drift |
| Modal frequencies = metrics | QA metrics = functions of latent state |
| Undamaged mode shapes = L | Component topology = L (known exactly) |

**Key difference:** In Z24, L is *learned* from 4 intact spans. In equipment, L is *known* from design. This is why equipment RSR can be exact.
