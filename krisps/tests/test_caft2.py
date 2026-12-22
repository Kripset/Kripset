import numpy as np
import pytest

from krisps.caft2 import BREAK_FEATURES, LEAK_FEATURES, CAFT2Guard


def _scores(break_value: float, leak_value: float) -> dict[str, float]:
    return {name: break_value for name in BREAK_FEATURES} | {
        name: leak_value for name in LEAK_FEATURES
    }


def test_guard_requires_calibration_before_decision():
    guard = CAFT2Guard()

    with pytest.raises(RuntimeError, match="not fitted"):
        guard.decide(_scores(0.0, 0.0))


def test_guard_rejects_empty_calibration():
    guard = CAFT2Guard()

    with pytest.raises(ValueError, match="At least one calibration"):
        guard.fit([])


def test_guard_attributes_extreme_scores():
    calibration = [_scores(value, -value) for value in np.linspace(0.0, 1.0, 51)]
    calibration_units = [{"s": score} for score in calibration]
    guard = CAFT2Guard(alpha=0.05)
    guard.fit(calibration_units)

    break_decision = guard.decide(_scores(1.0, 0.0))
    leak_decision = guard.decide(_scores(0.0, 1.0))

    assert break_decision["CAFT2"] is True
    assert break_decision["attr"] == "break"
    assert leak_decision["CAFT2"] is True
    assert leak_decision["attr"] == "leak"
