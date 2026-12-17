# Theory: The RSR Fit Test for Medical Equipment

## The Five Fit Tests (from RSR Paper)

The RSR framework identifies five necessary conditions for a system to admit Reference State Recovery. Medical **equipment** (not patients) passes all five — the only domain outside structural engineering where this holds.

| Fit Test | Structural Engineering | Medical Equipment | Why It Passes |
|----------|----------------------|-------------------|---------------|
| **1. Latent Structure** | Modal parameters (frequencies, mode shapes) exist and govern response | Physics of component aging (tube, detector, coil, PMT) exists and governs QA metrics | Physics is deterministic |
| **2. Preserved Subspace L** | Some modes survive damage (undamaged spans) | Component topology defines invariant directions (e.g., detector pixel gain ratios survive tube wear) | L = component topology |
| **3. Constitutional Baseline** | Undamaged state is governed by design specs, not adaptation hypotheses | Commissioning state is governed by factory specs, not biological adaptation | No biology; specs are known |
| **4. Excitation Access** | Can apply known force (shaker) | Phantom QA = controlled excitation; compensation channel = high-freq absorption record | Phantom + protocol = excitation |
| **5. Observability** | Modal parameters observable from ambient/driven response | QA metrics + comp channel observable from routine operation | QA is mandatory & logged |

## Fit Test 1: Latent Structure (L, t)

**Requirement:** There exists a low-dimensional latent state (L, t) that governs the observable metrics.

**Equipment:**
- L = component degradation manifold (tube wear, detector gain, coil sensitivity, PMT gain)
- t = physical clock (scan-seconds, MU, counts, hours)
- Dimension: typically 1–3 per component (e.g., tube: anode wear + filament wear)

**Patient failure:** No latent structure — biology is high-dimensional, adaptive, individual.

## Fit Test 2: Preserved Subspace L

**Requirement:** The alteration (drift/damage) does not affect all directions in latent space; some directions are preserved.

**Equipment:**
| Modification | Destroyed Directions | Preserved Directions (L) |
|-------------|---------------------|-------------------------|
| **CT tube wear** | Tube output (mAs), HU offset | Detector pixel-to-pixel gain ratios, geometry |
| **CT detector aging** | Detector gain, noise | Tube spectrum, geometry |
| **MRI gradient drift** | Gradient linearity, eddy currents | RF coil sensitivity, main field homogeneity |
| **MRI RF coil drift** | B1 field, SNR | Gradient linearity, geometry |
| **PET detector aging** | Sensitivity, energy resolution | Geometry, crystal-to-crystal ratios |
| **Linac gun aging** | Output, beam profile | MLC mechanics, imaging panel |
| **Gamma camera PMT aging** | Uniformity, energy resolution | Geometry, COR |

**Key insight:** Each component has its **own subspace**. Whole-machine drift is the sum of component subspaces. By segmenting by component serial, we isolate single subspaces.

## Fit Test 3: Constitutional Baseline (HC1–HC4)

**Requirement:** The baseline state M₀ is governed by constitutive hypotheses (HC1–HC4), not by adaptive history.

In structural engineering, HC1–HC4 are *hypotheses* about the undamaged structure:
- HC1: Time-invariance of L
- HC2: Stationarity of response
- HC3: Proportionality of excitation/response
- HC4: Sufficient excitation

**In medical equipment, these are not hypotheses — they are physics and specs:**

| HC | Structural (Hypothesis) | Equipment (Fact) |
|----|-------------------------|------------------|
| **HC1** | L is time-invariant until damage | Component topology doesn't change (tube is still a tube) |
| **HC2** | Response stationary until damage | QA protocol fixes geometry/phantom; only component state varies |
| **HC3** | Linear excitation/response | Physics is linear (or known nonlinear: power-law, Arrhenius) |
| **HC4** | Sufficient excitation | Phantom QA is designed for sensitivity; comp channel records absorption |

**Why this matters:** The RSR theorems *assume* HC1–HC4. In structures, we test them. In equipment, we **verify** them from specs and QA protocol. This makes the theorems **applicable without statistical caveats**.

## Fit Test 4: Excitation Access

**Requirement:** Can apply known excitation to observe the altered system's response.

**Equipment:**
- **Phantom** = known excitation object (water, PMMA, cylinder, flood source)
- **Protocol** = fixed acquisition parameters (kVp, mA, TR/TE, energy window)
- **Compensation channel** = auto-calibration factors (mAs, gain, normalization) = high-frequency absorption record (M* in practice)

**Excitation quality:**
| Modality | Phantom | Protocol Fixation | Comp Channel |
|----------|---------|-------------------|--------------|
| **CT** | Water (standard) | kVp/mA fixed | mAs@fixed protocol |
| **MRI** | ACR/NEMA | TR/TE/fixed | Prescan freq/gain |
| **PET** | NEMA cylinder | Energy window fixed | Norm factors, blank scans |
| **X-ray** | PMMA step wedge | kVp/mA fixed | AEC mAs@fixed thickness |
| **Linac** | Daily QA phantom | MU/dose rate fixed | Log-file params per fraction |
| **Gamma** | Co-57 flood | Energy window fixed | PMT gain factors |

**All modalities have:** standardized phantom + fixed protocol + logged compensation = **excitation access satisfied.**

## Fit Test 5: Observability

**Requirement:** The latent state (L, t) is observable from the excitation response.

**Equipment:**
- QA metrics (HU, noise, SNR, uniformity, etc.) are **functions of latent state**
- Compensation channel provides **direct observation of latent drivers** (tube current, detector gain, PMT voltage)
- Observability matrix rank = drift dimension (typically 1–3 per component)

**Patient failure:** Cannot observe latent biology; only observe high-dimensional noisy projections (images).

## Summary: The Equipment Advantage

| Fit Test | Structures | Patients | **Equipment** |
|----------|------------|----------|---------------|
| 1. Latent structure | ✓ (modes) | ✗ | ✓ (component physics) |
| 2. Preserved subspace | ✓ (intact spans) | ✗ | ✓ (component topology) |
| 3. Constitutional baseline | ~ (hypotheses) | ✗ | **✓ (specs/physics)** |
| 4. Excitation access | ✓ (shaker) | ~ (visits) | **✓ (phantom + comp)** |
| 5. Observability | ✓ (accelerometers) | ✗ | **✓ (QA + logs)** |

**Medical equipment is the only non-structural domain passing all five.**

## Practical Implication

Because equipment passes all five fit tests:
1. **RSR theorems apply directly** — no "approximate" or "inspired by" needed
2. **Preserved structure L is known a priori** — from component topology, not learned
3. **Growth laws are physics-based** — Arrhenius, power-law, Poisson — not fitted
4. **Self-checks are deterministic** — low-rank residual on physics, not statistical
5. **The alteration number Ψ is computable** — from physical clock and known drift rate

This is why Arviv is not "RSR-inspired" — it **is** RSR applied to its natural domain outside civil infrastructure.
