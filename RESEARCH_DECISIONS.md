# Research decisions

| ID | Decision | Rationale / assumption | What could falsify it |
|---|---|---|---|
| D1 | Begin with synthetic ground-truth experiments, not production telemetry. | Controlled interventions are needed to separate workload from system change. | Synthetic findings fail to transfer to replayed or real operational traces. |
| D2 | Keep workload generation, system model, intervention truth, monitoring, and evaluation in separate modules. | Reduces accidental leakage and makes assumptions auditable. | A method requires unavailable signals or module boundaries prevent realistic interactions. |
| D3 | Treat configuration change separately from capability degradation. | A change can improve or alter performance without constituting capability loss. | The operational definition of capability fails to match task-level outcomes. |
| D4 | Compare static and workload-conditioned baselines before RSR. | Establishes strong, interpretable comparators. | Comparators are poorly calibrated or receive unequal information. |
| D5 | Do not implement RSR until a mathematical audit is complete. | Prevents inventing mappings or silently changing the theory. | The audit confirms all inputs, bounds, and assumptions are operationally identifiable. |

Record future decisions here with alternatives, evidence, affected assumptions, and an experiment that could disprove the choice.
