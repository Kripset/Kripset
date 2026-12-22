# RSR applications: where Reference State Recovery does real work

Nelson Dorbo IGBIRIKI · 11 December 2026

A summary of a chat held beside the review doc *Krisps reevaluated against the full RSR maths*. It covers three questions: which field outside medicine suits RSR best, how Krisps relates to RSR, and the top five applications of RSR including Krisps.

---

## 1. The test for a good RSR application

A field suits RSR when all five of these hold:

1. **The system adapts after the change.** The adapted state is then a biased estimate of the baseline. That bias is the paper's central claim: RSR estimates the baseline better than the plug-in.
2. **The old state can't be re-run.** If it can, the baseline is observed directly and there is nothing to recover (Theorem R3(a) with a complete record).
3. **Some structure provably survives the change.** This is the preserved structure (L, t).
4. **There is a route outside the post-change data.** A matched cohort (Route 2) or an archived record (Route 3).
5. **The decision needs a set-valued answer with a tolerance δ.** This matches the revised C1 decided on 11 Dec 2026: valid if every point of S_t is within δ of r_t, invalid if none is, undecidable otherwise.

Medicine meets all five. Its weak point is test 3: the constitutional baseline rests on HC1 to HC4, which have to be argued for. In the best application, test 3 would be physical law.

### Where RSR does not belong

- Systems that can be re-run: A/B tests, rolling software back to an earlier version, or any case where the old version still answers the same inputs.
- Systems where nothing is preserved. Without (L, t) the set is the whole space and every verdict is undecidable.

---

## 2. Best fit outside medicine: damage on structures with no pre-damage record

### Why it fits

Damage in a bridge, wind turbine blade or airframe changes stiffness K. It almost never changes mass M or how the members connect. The preserved structure is then Newton's second law and the design topology, not a hypothesis. The state matrix moves from A to A′, and RSR is linear in exactly that object.

### Mapping to the RSR model

| RSR element | Structural counterpart |
|---|---|
| Change from A to A′ | Loss of stiffness from damage |
| Preserved structure (L, t) | Mass matrix and connectivity, which damage leaves unchanged |
| Route 1 | Repeated vibration surveys after damage, plus controlled excitation (shaker or traffic). The paper's "excitation as a constraint" idea becomes ordinary practice |
| Route 2 | Structures built to the same design: fleets of identical turbine blades, overpasses from one standard drawing. Copies of the same object, so not a general population reference |
| Route 3 | As-built finite-element model, commissioning test, design drawings |
| Theorem M* | Data-driven structural health monitoring often retrains its baseline on a rolling window to remove temperature effects. By M*, slow damage is fully normalised away after one window |
| Proposition 8 and C1 with δ | Damage detection against an uncertain baseline, giving a certified verdict on whether stiffness loss exceeds δ. Load rating already works this way |

### Why it matters for the paper

Ground truth. The Z24 bridge in Switzerland was deliberately damaged in stages before demolition, after about a year of recordings with no damage. If the pre-damage data are hidden and recovered by RSR, the central claim can be tested on real data with a known baseline, which medical data can rarely give. As a second application section, it would show RSR as general theory rather than a medical model with abstract notation.

### Variant close to Nelson's own background

When a scanner component drifts, the QA baseline is often reset after service, so the drift is absorbed. That is M* in practice. A fleet of identical scanners is Route 2 and the factory acceptance test is Route 3.

### Main risk

Temperature effects can swamp the damage signal unless they are handled as an estimated alteration (Proposition 6(f) widening by δ_Δ).

---

## 3. Wider candidates considered

Ranked by fit before the final top five was set.

1. **Legal damages for harm to the environment.** Under the US Oil Pollution Act, the baseline is legally the condition the resource would have been in had the incident not occurred. The ecosystem has compensated since. Protected sites are the cohort; catch logs and sediment cores are archives. Pauly's "shifting baseline syndrome" is M* with human memory as the finite-lifetime pool. Courts need a defensible set, not a point.
2. **Attackers hiding inside a network for a long time.** Security tools that learn a behavioural baseline over a rolling window (for example 30 days) absorb an intruder who has been present longer than the window. That is M* exactly. Peer hosts with the same role are Route 2; the original "golden image" configuration is Route 3.
3. **Hysteresis after a recession.** An HP-filtered trend is a forgetting baseline: it absorbs the shock and the measured output gap shrinks towards zero. Theorem M says how much of the old trend remains recoverable. Sharp mapping, weak preserved structure.
4. **Antitrust "but-for" prices.** Courts already use other markets as a yardstick (Route 2) and pre-cartel prices (Route 3), with no theory joining them. The market adapts to the cartel. Little preserved structure.
5. **Recovering a painting's original colours.** Fading chemistry is known (A′), pigment chemistry is preserved, workshop works are a cohort, old photographs are an archive. Ground truth exists from lab ageing. Niche.

---

## 4. How Krisps relates to RSR

### Same maths, different system

Krisps applies RSR to AI models across versions instead of a patient's healthy state. Its estimator code in `rsr.py` mostly follows the paper:

- norm-class set and ellipsoid: Propositions 2 and 3
- offset-aware set: Theorem R2(a)
- projection step: Proposition 6(g)

Two fixes remain open: the radius of the offset set (the paper centres the ball on m_c and is much tighter) and the Hurwitz check (the paper needs only invertibility).

### How much RSR actually ran

- **Study 2** compared two GPT versions that could both still answer the same items. The old version could be re-run, so its baseline was observed directly. The results came from Definition B with standard statistics (FAB intervals and the three-way TOST). No RSR equation did any work.
- **Study 1** is the only Krisps study where RSR recovered a reference that could not be observed. It tied with the comparator, matching the clinical finding that a cohort helps only when properly matched.

So Krisps is an RSR application, but so far it has mostly run on paired tests wrapped in RSR's verdict logic.

### Against the five tests

- Fails test 2 whenever the old model can still be run.
- Test 3 is unclear: there is no obvious preserved structure (L, t) for a language model whose weights changed. It would have to be argued for, as HC1 to HC4 are in medicine.

### When Krisps becomes real RSR

When the old version is gone: a retired API, weights changed in place, or an agent whose tools drifted. Hence the review doc's recommendation to add a not-re-runnable arm to the 10% / 5% / 1% runs, recovering old scores from the Epoch cohort (Route 2) or an archived aggregate (Route 3). That is the first Krisps experiment where the theorems make a prediction that could fail.

---

## 5. Top five applications of RSR, including Krisps

| Rank | Application | Why it fits | Routes | Weak point |
|---|---|---|---|---|
| 1 | Damage on bridges, turbines and airframes | Damage changes stiffness, not mass or connectivity, so (L, t) is physical law. Z24 gives a known baseline to test the central claim | R1 post-damage surveys and excitation; R2 identical-design fleets; R3 as-built FE model | Temperature effects can swamp the signal unless handled as an estimated alteration |
| 2 | A person's disease-free baseline | The original use and the highest value | R1 repeated post-onset visits; R2 matched cohorts; R3 old records | Preserved structure rests on HC1 to HC4; the true baseline is rarely known |
| 3 | Legal damages for harm to the environment | The law defines the baseline as the counterfactual; courts need a defensible range; M* formalises shifting baselines | R2 protected sites; R3 catch logs, sediment cores | Preserved structure comes from ecological scaling laws, softer than physics |
| 4 | Attackers hiding inside a network for a long time | Rolling-window behavioural baselines absorb long-present intruders: M* exactly. Strong commercial need | R2 peer hosts of the same role; R3 golden-image configurations | Must argue which behaviours an intruder can't change |
| 5 | Krisps: AI models when the old version is gone | Routes 2 and 3 are the only principled source of old scores; M* explains why rolling dashboards hide decline | R2 Epoch cohort; R3 archived aggregates | (L, t) undefined so far; only real RSR test (study 1) tied |

### How the top two work together

Application 1 can test the central claim against a known truth. Application 2 is where the claim matters most.

### What would move Krisps up the list

Running the not-re-runnable arm, and defining a preserved structure for AI models that can be defended the way mass and connectivity can for structures.

---

## 6. Open points from this discussion

- Decide whether to add a structural application section (using Z24) to the RSR paper as a second, ground-truth application.
- Define a candidate (L, t) for Krisps before the not-re-runnable arm is designed.
- The Theorem M / M* specialisations used here (rolling-window and EWMA baselines) are the same statements flagged in the review doc as "derived here, needs approval".
