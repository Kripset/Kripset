# Study 9 pre-registration: the re-baseline horizon on a deployed model (RSR Prop. 7)

**Written:** 2026-12-12. Written before any drift rate, trend or variogram
was computed. Study 3 used this series only for alarm counts against a
14-day reference.

## Source

- **RSR Prop. 7** (horizons) and Table 6 (growth laws).
- **Static Krisps form:** A′ = −I, so σ = 1 and the "alteration" is the
  drift of the score level since the reference was measured. The norm-class
  set then has radius equal to the drift bound ρ(s).
- Prop. 7(a) becomes: the reference stays within drift budget b until
  `s_g = inf{s : ρ(s) > b}`. Table 6 gives the closed forms:
  - **constant drift,** ρ = s|g|, so `s_g = b/|g|`;
  - **random walk,** ρ = √(Ds) (rms), so `s_g = b²/D`;
  - **no growth:** `s_g = ∞`.
- The paper calls these planning estimates. Here the test is whether a
  horizon estimated on the first half is honoured on the second half.

## Data

- OSF GPT-4o series, as in Study 3: one fixed snapshot, one task, 10 runs
  every 3 hours, from 2025-08-05 to 2025-10-31 (88 days). The authors'
  scoring rule is used.
- **Unit of time:** the day. The daily level is the mean of that day's runs.
- **Fit half:** days 1–44. **Check half:** days 45–88.

## Estimation on the fit half (fixed rules)

1. **Self-check for constant drift** (the analogue of RSR Theorem R1(e)
   with r = 1).
   - Fit an OLS line to daily levels.
   - `g_U` is the upper 90% one-sided bound on |slope|:
     `|ĝ| + z_{0.90}·SE_NW`.
   - SE_NW is a Newey–West standard error with 3 lags.
2. **Self-check for a random walk.**
   - Compute the variogram `V(k) = mean (y_{t+k} − y_t)²` for k = 1…10.
   - Fit `V(k) = 2σ_e² + kD` by least squares.
   - `D_U` is the 90th percentile of D over 2,000 moving-block bootstraps
     (block length 5 days), floored at 0.
3. **Planning horizon.**
   - `s_g = min(b/g_U, b²/D_U)`, taking the most pessimistic growth law,
     consistent with the paper's union over premises.
   - A law whose bound is 0 contributes ∞.
4. **Budget.** b = τ = 0.02, the verdict tolerance pre-registered for the
   error-level study. Sensitivity: b = 0.01 and b = 0.05.

## Checks on the check half

**C1 (horizon honoured).**
- The reference is the fit-half mean level `m̂`.
- For each check-half day s with `s − 44 ≤ s_g`, compute the 7-day centred
  rolling mean `ȳ_s` and its standard error (from that window's run-level
  scores, clustered by time point).
- **Violation:** `|ȳ_s − m̂| − b > z_{0.95}·SE`, meaning the drift
  significantly exceeds the budget.
- **Pass if** at most 10% of eligible days are violations.

**C2 (verdicts under the schedule).**
- Re-baseline every `H = ⌈s_g⌉` days (capped at 44). Each new reference is
  the mean of the 7 days before re-baselining.
- Each check-half day gets a Krisps direct three-way verdict against its
  current reference.
  - Inputs: the daily mean vs the reference mean; τ = b; α = 0.10;
    paired SE replaced by the two-sample SE of day vs reference, clustered
    by time point.
- The model never changes, so "degraded" and "improved" are wrong verdicts.
- **Pass if** the wrong-verdict rate is ≤ 0.10.
- **Reported alongside:**
  - the same rate with no re-baselining (the fit-half reference kept for
    all 44 days);
  - the same rate with daily re-baselining;
  - the share of days decided "continuous" under each schedule.

## Reading

- **Finite `s_g` and C1/C2 pass:** Krisps can state a tested re-measurement
  interval.
- **Infinite `s_g`:** neither growth law is detectable. Krisps would then
  report "no re-baseline needed within the observed window, at 90%
  confidence", and C1 tests that claim on the second half.
- **C1 fails:** the horizon from the first half was over-optimistic, so the
  planning estimate is unreliable for AI endpoints.

All outcomes are reported, and nothing is re-tuned.
