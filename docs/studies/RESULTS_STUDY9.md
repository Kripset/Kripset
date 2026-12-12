# Study 9 results: when to re-baseline

**Formal result at the main tolerance (0.02): C1 and C2 pass. Practical result: the schedule did not help.**

| Budget | Planned re-baseline | C1 violations | Wrong verdicts on schedule | Never re-baselining | Daily | C2 |
|---|---|---|---|---|---|---|
| **0.02** | every 7 days | 0 of 7 days | 9.1% | **6.8%** | 9.1% | pass |
| 0.01 | every 2 days | 0 of 2 | 11.4% | 13.6% | 11.4% | **fail** |
| 0.05 | every 39 days | 0 of 39 | 0% | 0% | 0% | pass |

- At 0.02 the rule asked for weekly re-baselining, yet the old baseline gave fewer wrong verdicts.
  The difference is one day in 44, so it is not evidence either way.
- At 0.02 over 90% of days were "can't tell" and none "no change". One day holds only 80 runs.
- C1 checked only 7 days at 0.02, so it is weak evidence.
- **Cause (interpretation):** the horizon came from the random-walk bound (D ≈ 6.5e-5), which read
  day-to-day noise as drift. The trend bound alone gave 35 days.
- **Design flaw:** the pre-registered block bootstrap shuffles whole blocks, which removes slow
  drift, so D's upper bound is barely above its estimate. It is not a trustworthy 90% bound.

**Conclusion:** one endpoint that never changed cannot validate a horizon. No claim for Krisps.
