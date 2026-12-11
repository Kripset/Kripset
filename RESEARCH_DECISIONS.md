# Research decisions

| ID | Decision | Rationale / assumption | What could falsify it |
|---|---|---|---|
| D1 | Begin with known-truth linear systems, then widen to nonlinear/replay evidence. | The source claims are structural and exact identities should be isolated before realistic complexity. | Identities or set coverage fail even under the stipulated noiseless assumptions. |
| D2 | Separate healthy dynamics/forcing, altered dynamics/forcing, cohort estimates, set construction, and evaluation. | These are distinct mathematical objects and their errors/assumptions must remain auditable. | A route requires coupled estimation that cannot be represented at these boundaries. |
| D3 | Model forcing offset `b` separately from dynamics perturbation `Delta`. | The source benchmark shows that unchanged forcing is a restrictive premise and its violation can dominate error. | Offset-aware methods fail to restore coverage under known-offset simulations. |
| D4 | Compare RSR with adapted state and strongest cohort/replay baselines. | The source preregistered benchmark did not show advantage over a healthy-population average. | No conditions exist where a narrower calibrated set adds useful value. |
| D5 | Do not claim cloud/agent transfer until a source-equation audit is complete. | Prevents inventing mappings or silently changing the theory. | A domain state-space model and controlled data identify all required objects. |
| D6 | Implement only the source's zero/known-forcing-offset norm-bounded ellipsoid first. | It is a tractable, exact subset of the original equations and separates code correctness from transfer claims. | The implementation fails source equations or a stronger comparator dominates even in favorable conditions. |
| D7 | Keep the earlier task-level monitoring simulator separate from the RSR core. | Its capability/residual variables are not the paper's counterfactual equilibrium and alteration set. | A carefully specified mapping proves the old simulator is a valid special case. |

Record future decisions here with alternatives, evidence, affected assumptions, and an experiment that could disprove the choice.
