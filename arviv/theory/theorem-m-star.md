# Theory: Theorem M* — Forgetting Baselines Normalize Away Slow Change

## The Theorem (RSR Paper)

**Theorem M* (informal):** Any adaptive normalization that re-estimates a baseline from recent data (rolling window, exponential moving average, auto-calibration) will *necessarily absorb* slow monotonic drift, rendering it invisible to the normalized output.

**Formal:** Let x(t) = M₀ + d(t) + ε(t) where d(t) is slow drift (rank r) and ε(t) is noise. Let the normalized output be:
```
y(t) = x(t) − (1/w) Σ_{τ=t−w+1}^t x(τ)   [rolling window]
y(t) = x(t) − (1−λ) Σ_{τ=0}^t λ^{t−τ} x(τ)   [exponential moving average]
```
If d(t) varies slowly relative to the window/memory (|d(t)−d(t−w)| ≪ σ_ε), then y(t) ≈ ε(t) — the drift is subtracted out.

## M* in Medical Equipment: Auto-Calibration

Every modern modality has auto-calibration that implements M* **by design**:

| Modality | Auto-Calibration | What It Normalizes | M* Effect |
|----------|------------------|-------------------|-----------|
| **CT** | Air scan offset correction, detector gain calibration (per rotation/scan) | Detector offset, gain drift | Tube wear (mAs compensation) is **logged separately**; detector gain drift **absorbed** |
| **MRI** | Prescan (center frequency, transmit gain, receiver gain) | B0 drift, B1 drift, coil sensitivity | Gradient/RF drift **absorbed** in prescan; only residual appears in images |
| **PET/SPECT** | Normalization scan (daily/weekly), blank scan factors | Detector gain, sensitivity | Detector aging **absorbed** in norm factors; sensitivity loss **logged** |
| **X-ray/Fluoro** | AEC calibration, flat-field correction | Detector gain/offset, tube output | Tube wear → AEC increases mAs; detector drift → flat-field absorbs |
| **Ultrasound** | TGC curve auto-adjust, element sensitivity calibration | Probe sensitivity, electronics gain | Probe aging **absorbed** in TGC/element cal |
| **Linac** | Daily output calibration (MU = dose), MLC position calibration | Gun output, MLC position | Gun droop → MU increases; MLC drift → position cal absorbs |
| **Gamma Camera** | PMT gain calibration (peaking), energy peak tracking | PMT gain, energy resolution | PMT aging **absorbed** in gain factors; energy resolution loss **logged** |

## The Critical Distinction: What Gets Absorbed vs. What Gets Logged

```
Auto-calibration loop:
  Measure reference (air scan, flood, prescan, normalization)
  Compute correction factors
  Apply to subsequent patient scans
  Log correction factors (sometimes)
```

| Auto-Cal Action | Drift Component | Fate |
|-----------------|----------------|------|
| **Apply correction to patient data** | Whatever the reference measures | **ABSORBED** — patient images show no drift |
| **Log the correction factor** | Whatever the reference measures | **LOGGED** — this is the compensation channel (M* record) |
| **Don't measure it** | Components not in reference | **UNOBSERVED** — drifts silently in patient data |

## The Compensation Channel = M* Record

The compensation channel is **not** the auto-calibration applied to images. It is the **log of the calibration factors themselves**.

| Modality | Compensation Channel (M* Record) | What Drift It Tracks |
|----------|----------------------------------|---------------------|
| **CT** | mAs at fixed protocol (AEC log) | **Tube wear only** (detector gain absorbed in gain cal) |
| **CT** | Detector gain calibration factors (service log) | **Detector aging** (if logged) |
| **MRI** | Prescan center frequency, TX/RX gain | **B0 + B1 + coil sensitivity** (all absorbed in prescan) |
| **PET** | Normalization factors, blank scan factors | **Detector gain + sensitivity** (both in norm scan) |
| **X-ray** | AEC mAs at fixed PMMA, flat-field factors | **Tube + detector** (both in AEC/flat-field) |
| **Linac** | Log-file: MU/fraction, leaf pos, dose rate | **Gun + MLC + imaging** (all in daily QA + log files) |
| **Gamma** | PMT gain factors, energy peak position | **PMT gain + energy res** (both in peaking) |

## Why M* Matters for RSR

### The Trap
If you only look at **patient images** or **QA metrics after auto-calibration**, you see **no drift** — M* has done its job. The machine *appears* constant.

```
Patient HU on water = 0 ± 1 HU  (for years)
But: tube mAs compensation = +25%  (logged in compensation channel)
```

### The RSR Insight
The compensation channel **is the high-frequency absorption record** from Theorem M*. It contains the drift that auto-calibration removed.

```
x(t) = true signal (patient scan)
d(t) = slow drift (tube wear)
y(t) = normalized signal = x(t) − d(t)  (M* subtraction)
c(t) = compensation factor = d(t)  (M* record)

We observe: y(t) [patient], c(t) [compensation log]
We recover: d(t) = c(t), and M₀ from y(0) + c(0)
```

**Without the compensation channel, RSR is impossible — the drift is gone.** With it, RSR is exact.

## The QA Phantom: Excitation That Bypasses M*

The QA phantom scan is typically **not** auto-calibrated the same way as patient scans (or uses a different reference). It provides an independent check:

```
QA scan:  x_qa(t) = M₀ + d(t) + ε_qa(t)   (no auto-cal subtraction)
Patient:  y_pat(t) = x_pat(t) − d(t) + ε_pat(t)   (auto-cal applied)
Comp log: c(t) = d(t) + ε_c(t)

RSR Route 1 uses: QA series + comp log = TWO independent observations of d(t)
```

This is why **Route 1 requires both QA phantom AND compensation channel** — one measures the unnormalized response, the other records what M* subtracted.

## Practical Implications

### 1. If Compensation Log Is Missing → RSR Fails
Older software / disabled logging / service-only access = no M* record = drift invisible.

### 2. If QA Phantom Is Auto-Calibrated Same As Patient → Route 1 Fails
Some vendors auto-calibrate phantom scans too. Then QA = patient = normalized. Need raw phantom data or separate protocol.

### 3. Compensation Channel May Not Cover All Drift
| Modality | Comp Channel Covers | Misses |
|----------|-------------------|--------|
| **CT** | Tube (mAs) | Detector gain (if not logged), electronics |
| **MRI** | B0, B1, coil sens | Gradient linearity (not in prescan) |
| **PET** | Detector gain, sensitivity | Crystal light yield (not in norm scan) |
| **Linac** | Gun, MLC, imaging | Beam optics (flattening filter) |

**Solution:** Route 2 (fleet) catches what Route 1 misses. Route 3 (commissioning) anchors what neither tracks.

### 4. Software Upgrades = Nuisance M* Resets
A software upgrade may change auto-calibration algorithm → compensation channel jumps. This is a **change point**, not drift. Must segment by software version.

## M* and the Alteration Number Ψ

RSR defines the **alteration number** Ψ = (drift magnitude) / (noise × √visits). It governs the reconstruction horizon.

In equipment with auto-calibration:
- **Without comp channel:** Ψ = 0 (drift absorbed → unobservable)
- **With comp channel:** Ψ = (comp channel drift) / (comp channel noise × √QA_sessions)

The comp channel typically has **lower noise** than QA metrics (it's a direct calibration measurement), so Ψ is **larger** → longer horizon.

Example CT tube:
- QA noise (HU): σ ≈ 2 HU, drift rate: 0.5 HU / 1000 scan-sec
- Comp channel noise (mAs): σ ≈ 0.5%, drift rate: 2% / 1000 scan-sec
- Ψ_QA ≈ 0.25 × √N, Ψ_comp ≈ 4 × √N

**Comp channel gives 16× better Ψ** → horizon extends from ~10 sessions to ~160 sessions.

## Z24 Mapping

| Z24 | Equipment |
|-----|-----------|
| Ambient vibration (no shaker) | Patient scans (auto-calibrated) |
| Shaker test (controlled) | QA phantom (not auto-calibrated) |
| Accelerometer record | Compensation channel log |
| M*: ambient = low-pass filtered | M*: patient = drift-subtracted |
| Modal analysis on shaker = recovery | RSR on QA + comp = recovery |

**The Z24 shaker test is the QA phantom. The accelerometer record is the compensation channel.** Without either, the damage is invisible in ambient data — exactly M*.

## Summary

| Statement | True? |
|-----------|-------|
| Auto-calibration makes drift invisible in patient data | ✓ (M* theorem) |
| Auto-calibration makes drift invisible in QA data | ✗ (usually different path) |
| Compensation channel logs the drift that was subtracted | ✓ (by design) |
| RSR works without compensation channel | ✗ (drift is gone) |
| RSR works with only compensation channel (no QA) | ~ (can track drift but no baseline anchor) |
| RSR works with QA + compensation channel | ✓ (Route 1: exact recovery) |

**Theorem M* is not a problem for RSR — it is the mechanism that creates the compensation channel, which is the *primary data source* for Route 1.** The auto-calibration that "hides" drift from patients *exposes* it in the logs. RSR reads the logs.
