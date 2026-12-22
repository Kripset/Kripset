from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_MAP = ROOT / "docs/studies/EVIDENCE_MAP.md"


def test_committed_result_files_are_in_evidence_map():
    evidence_map = EVIDENCE_MAP.read_text()
    result_files = sorted(
        path
        for folder in (ROOT / "experiments", ROOT / "results")
        for path in folder.rglob("*")
        if path.suffix in {".csv", ".json", ".md"}
        and path.name != "README.md"
        and "data/" not in path.relative_to(ROOT).as_posix()
        and "__pycache__" not in path.parts
    )

    assert result_files
    for path in result_files:
        assert path.relative_to(ROOT).as_posix() in evidence_map, path
