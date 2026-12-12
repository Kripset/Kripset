from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_documents_reusable_caft2_api():
    text = (ROOT / "README.md").read_text()
    assert "Use the CAFT-2 reusable API" in text
    assert "from krisps import CAFT2Guard, extract_features" in text
    assert "guard.fit(calibration_units)" in text
    assert "guard.decide(features)" in text
