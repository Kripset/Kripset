# Earlier generic monitor simulator (not the RSR model)

> This is retained only as an exploratory baseline environment. The RSR
> mathematical core is defined in [CANDIDATE_FORMALIZATION.md](CANDIDATE_FORMALIZATION.md).

This note defines the first experimental data-generating process only. It is **not** a new formal RSR theory.

For task `i`, let `w_i = (intensity, complexity, input_size, category)`. The demand proxy is:

```text
d_i = 0.25 + 0.45 * intensity_i + 0.35 * complexity_i
      + 0.08 * log(1 + input_size_i)
```

System parameters `theta = (capability, efficiency, resource_capacity, configuration_bias)` produce pressure:

```text
pressure_i = max(0, d_i / resource_capacity - 0.65) + environment_pressure
```

Latency is sampled from a lognormal distribution whose log-location is based on
`(0.4 + 1.8 * d_i / efficiency) * (1 + 0.8 * pressure_i)`. Success is Bernoulli with probability clipped to `[0.01, 0.995]`:

```text
p_success_i = capability - 0.28 * complexity_i - 0.22 * pressure_i
```

Quality and resource cost are noisy, clipped functions of capability, complexity, configuration bias, demand and pressure. Exact implementation coefficients are in `system.py`.

Workload profiles modify \(w_i\) only. Interventions modify named entries of \(\theta\) only. The generated truth table labels workload change, structural change, capability degradation and improvement; monitoring code receives no truth labels. `configuration_bias` deliberately shifts quality without changing capability, illustrating why an observed change is not itself a degradation label.

## Limitations and next mathematical audit

- The simulation uses independent tasks and simplified response equations; it has no queues, feedback, persistent memory, or multi-agent coordination. Scheduled interventions can create basic temporal regimes, but not realistic within-system dynamics.
- The first workload-conditioned model is a linear regression fit on pre-change observations. It can fail when the workload/performance relationship changes structurally.
- Alert threshold calibration, uncertainty intervals, workload composition leakage, and dependent task streams need investigation before drawing conclusions.
- No reference-validity set, preserved-subspace assumption, or original RSR theorem is implemented here.
- The original RSR equations need an audit mapping each symbol and premise to observable inputs before implementation.
