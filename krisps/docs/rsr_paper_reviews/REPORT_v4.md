# RSR v4: Route 1 with a slow memory clock (red-cell carbamylation)

Pre-registered (PREREG_v4.md, frozen 2026-12-05T12:00:18Z; hashes in FREEZE_v4.txt, verified by an independent reviewer). **Simulation only.** The real-data sites are still unreachable from this workspace. The independent review is in review/REVIEW_v4.md, and its corrections are applied below.

## What was fixed in Theorem M

Theorem M assumed the memory decays exponentially. Red cells do not work that way: they live a roughly fixed lifespan L, so the ages in the pool are uniform. The memory kernel is the pool's age-survival function S(s) = P(age > s).

**Theorem M\*.** H(t) = g ∫ S(s)[x(t − s) + c0] ds.

- The exponential case, S = e^{−λs}, gives back the old Theorem M.
- For red cells, S = 1 − s/L. Of the steady-state signal laid down before onset, the share still present T days later is (1 − T/L)². Three days after an acute event that is about 95%. It is a share of the pre-event signal, not of the measured level.
- An exact simulation of 4,000 individual cells matched the formula to 8.5e−5. The reviewer derived it independently.

**Derivative identity.** dH/dt = g[x(t) − E x(t − A)]. The adduct rises at a rate set by how far today's exposure sits above the average exposure the pool has seen. A constant non-urea background c0 cancels exactly; the reviewer confirmed this to 1e−7.

**Identification from the person's own data.** Each CarbHb increment between in-hospital draws gives ΔH_i = g(A_i − x0 B_i). Two or more increments identify the pre-event urea x0 without knowing the person's gain g or background c0. This needs the average urea to differ between intervals, for example a rise followed by recovery.

- **The memory clock L matters.** In the two-increment case, x0 moves by 0.64% for every 1% error in L. A wrong L of 126 days against a true 115 gave 4.71 instead of 5.0. In the run L comes from the person's own CO breath test. With six draws, a 20% CV on L moved the median error only from 0.093 to 0.107.
- **Onset error acts in one direction.** Assuming onset too early has no effect. Assuming it 1 or 2 days too late adds 0.006 or 0.018 to the error.

**What is not identified.**
- The level alone, because gain, lifespan and background are all person-specific. Lifespan in healthy people is 126 ± 26 days (Zhang 2018, PMID 29400658).
- Increments when urea is flat.
- Pre-event creatinine, unless the urea-to-creatinine ratio is preserved between before onset and admission. In prerenal states, fractional urea excretion falls to about 28% (Carvounis 2002, PMID 12427149, abstract), and catabolism and bleeding raise urea generation. No memory stores the ratio.

## Results: target is pre-event urea, comparator Kregu

Kregu is a population regression of healthy urea on age, sex and weight. The reviewer found it is essentially the best population predictor this simulator allows.

| Claim | CarbHb within-run CV | Route 1 median error | Kregu median error | Ratio | Holm p | Share closer [95% CI] | Failed fits replaced by admission urea | Holds |
|---|---|---|---|---|---|---|---|---|
| D1 | 0.5% | 0.096 | 0.169 | 0.56 | 0.004 | 65% [64, 67] | 0.1% | **Yes** |
| D2 | 1% | 0.191 | 0.165 | 1.12 | 1.00 | 47% [45, 48] | 2.8% | No |
| D3 | 3% | 0.537 | 0.163 | 3.21 | 1.00 | 18% [17, 20] | 25.6% | No |
| D4 | 11% | 0.987 | 0.161 | 6.10 | 1.00 | 6% [5, 6] | 42.0% | No |

**How to read the table.**
- The failure rate climbs with CV, so the D3 and D4 medians are partly admission urea, not the estimator's error.
- The bootstrap intervals ignore clustering by replicate and are too narrow. D1 still stands.
- The 11% comes from Dalmo 2014 (doi 10.1186/s13550-014-0059-x, PMID 26116120, read in full): the work-up repeatability of valine hydantoin in mice by LC-MS/MS. It is the only CarbHb precision figure I could read, not a human clinical assay.

**Breakers** (all at CV 0.5%, 4 replicates each, descriptive):

| Scenario | Median error | Share closer than Kregu | Source |
|---|---|---|---|
| Urea generation +30% at onset | 0.133 | 56% | my run |
| Clearance falls over 2 days | 0.100 | 64% | my run |
| Onset known only to ±1.5 days | 0.092 | 66% | my run |
| No recovery (urea plateaus) | 0.439 | 24% (16% of fits failed) | my run |
| Three draws over 7 days | 1.108 | 7% (38% of fits failed) | my run |
| Transfusion, 15% of the pool, modelled properly | 0.280 | 33% | reviewer |
| Slower recovery | 0.235 | 39% | reviewer |
| Within-run CV 0.7% | 0.137 | 57% | reviewer |
| Within-run CV 1.5% | 0.291 | 34% | reviewer |
| Carbamylation gain drifts 10% over 14 days | 0.555 | 18% | reviewer |
| 15% new red cells at day 1 (bleeding or production) | 0.619 | 21% | reviewer |
| Urea assay CV 5% | 0.098 | 65% | reviewer |

My own transfusion breaker was faulty (run_v4.py, line 135). It gave the donor cells the host's increments, which left the later increments unchanged. Its result, 0.121 and 58%, is withdrawn. Modelled properly, transfusion turns the win into a loss.

**Predictions recorded before the run.** D1 holds; D2 is near a tie; D3, D4, three draws and no recovery fail. Those came out as predicted. I predicted that a change in urea generation would make little difference, and it made more (0.133 against 0.096).

## Verdict on Route 1 (simulation)

Route 1 can recover the pre-event urea reference from the person's own data and beat a population reference whose spread is 0.25 log units, if all of the following hold:

- a CarbHb assay with a within-run CV near 0.5%, with every sample run together (a shared run bias cancels exactly);
- six draws over about two weeks;
- an AKI in which urea recovers within about a week;
- a constant carbamylation gain;
- an undisturbed red-cell pool: no transfusion, no major bleeding, no surge in red-cell production.

It does not hold:
- at 1% CV or worse;
- with slow or no recovery;
- with a drifting gain;
- after transfusion or a shift in red-cell turnover.

Pre-event creatinine follows only if the urea-to-creatinine ratio is preserved. That is argued in algebra here, not simulated.

**The margin depends on the population spread.** If healthy urea varies by about 0.14 log units rather than 0.25, the population reference reaches the D1 error of about 0.096. The person's own prior urea record, which is Route 3, would be the natural real-world comparator, and it was not tested.

**What this suggests for design (interpretation).** The memory has to outlast the time since onset, and the sampling window has to see the exposure change. Increments carry the person-specific information; levels carry the person's gain, lifespan and background. This is a design rule from one simulated marker, not an established law.

## Limits

- **Assumed parameters.** The person-level parameters are assumptions: urea spread 0.25, gain CV 0.15, background up to x0, CO breath CV 10%.
- **Literature read only in abstract.** Human CarbHb kinetics in acute kidney injury: Wynckel 2000, Stim 1995 and Han 1997.
- **No red-cell production model.** The run had none; only the reviewer's sensitivity check models new cells.
- **Seed overlap.** Exploratory seeds 749001 to 749003 overlap the transfusion scenario's benchmark seeds. The reviewer found no shared patient and no transfusion in the exploration, so D1 to D4 are unaffected.
- **Harmless warning.** The overflow warning in the no-recovery scenario comes from an unused branch of np.where.
