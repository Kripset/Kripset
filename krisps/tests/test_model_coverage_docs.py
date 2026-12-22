from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
WHY = ROOT / "docs/WHY_KRISPS.md"


def test_readme_states_closed_and_open_weight_coverage():
    text = README.read_text()
    assert "both closed and open-weight models" in text
    assert "never need model weights" in text
    assert "archived before the change" in text
    assert "have not yet been run" in text


def test_why_krisps_separates_tested_from_targeted():
    text = WHY.read_text()
    assert "Tested on closed models" in text
    assert "Tested on open-weight models" in text
    assert "Targeted, not yet tested" in text
    assert "Limit for closed models" in text
