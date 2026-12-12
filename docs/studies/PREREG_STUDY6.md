# Study 6 pre-registration: the projection "never worse" wrapper (RSR Prop. 6(g))

**Written:** 2026-12-12, before running.

## Design

The design is study 1's exactly:
- Open LLM Leaderboard, 550 pairs, GroupKFold(5) by base model;
- 20 repeats;
- estimation and calibration halves;
- α = 0.10.

**Convex set J.** The static Krisps Euclidean ball `B(ya − δ̄, ε̂)`, with
ε̂ the conformal quantile from the calibration half.

**Outside estimators.** The ridge and kNN predictions of the base-model
scores, as in study 1.

**Projection.** `P(x) = c + min(1, r/‖x − c‖)(x − c)`.

## Predictions

- **P6.1 (mathematical check).** On test units whose true reference lies in
  the ball, the projected error is never larger than the unprojected error.
  The expected number of violations is 0, up to 1e-9 numerical tolerance.
- **P6.2 (empirical).** Over all test units, the projected estimator's
  squared error is lower than the unprojected one.
  - The test is a one-sided Wilcoxon signed-rank test on the per-unit
    squared errors, with p < 0.05.
  - It is run separately for ridge and kNN.
- **P6.3 (reported, no pass rule).**
  - the share of units where the projection is active, meaning the
    estimate falls outside the ball;
  - the RMSE before and after projection;
  - the largest increase in error on uncovered units. Theory bounds this by
    the distance from the true reference to the ball.

**Expectation, stated in advance.** Study 1's balls were wide, so the
projection may rarely be active. In that case P6.2 can fail for lack of
effect, and that will be reported as it is.
