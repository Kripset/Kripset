"""Shared typed records; truth labels are kept separate from monitor inputs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    task_id: int
    time: int
    intensity: float
    complexity: float
    input_size: float
    category: str


@dataclass(frozen=True)
class Intervention:
    event_id: str
    time: int
    kind: str
    parameter: str
    magnitude: float
    reversible: bool = True


@dataclass(frozen=True)
class TruthLabel:
    time: int
    workload_changed: bool
    structure_changed: bool
    capability_degraded: bool
    capability_improved: bool
    event_ids: tuple[str, ...] = ()
