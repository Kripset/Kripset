"""Controlled system interventions and ground-truth label generation."""

from __future__ import annotations

from dataclasses import dataclass

from .domain import Intervention


@dataclass(frozen=True)
class SystemParameters:
    capability: float = 0.82
    efficiency: float = 1.0
    resource_capacity: float = 1.0
    configuration_bias: float = 0.0


def intervene(parameters: SystemParameters, kind: str, time: int) -> tuple[SystemParameters, list[Intervention]]:
    """Apply a named event; changes are explicit and independently controllable."""
    if kind == "none":
        return parameters, []
    event_map = {
        "capability_loss": ("capability", -0.18),
        "capability_gain": ("capability", 0.10),
        "capability_recovery": ("capability", 0.18),
        "configuration_shift": ("configuration_bias", 0.16),
        "capacity_reduction": ("resource_capacity", -0.35),
        "efficiency_improvement": ("efficiency", 0.25),
    }
    if kind not in event_map:
        raise ValueError(f"unknown intervention {kind!r}")
    parameter, magnitude = event_map[kind]
    updates = {"capability": parameters.capability, "efficiency": parameters.efficiency,
               "resource_capacity": parameters.resource_capacity,
               "configuration_bias": parameters.configuration_bias}
    updates[parameter] += magnitude
    if parameter == "capability":
        updates[parameter] = min(0.995, max(0.01, updates[parameter]))
    elif parameter in {"efficiency", "resource_capacity"}:
        updates[parameter] = max(0.1, updates[parameter])
    updated = SystemParameters(**updates)
    event = Intervention(f"{kind}-{time}", time, kind, parameter, magnitude)
    return updated, [event]
