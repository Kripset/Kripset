import sys

from krisps import cli


def test_main_loads_config_and_passes_output_path_to_experiment_runner(
    tmp_path, monkeypatch
):
    config_path = tmp_path / "config.yaml"
    config_path.write_text("scenario: smoke\n", encoding="utf-8")
    output_path = tmp_path / "results.csv"
    captured = {}

    def run_experiments(config, output):
        captured["config"] = config
        captured["output"] = output
        return [object(), object()]

    monkeypatch.setattr(cli, "run_experiments", run_experiments)
    monkeypatch.setattr(
        sys,
        "argv",
        ["krisps-monitor", "run", "--config", str(config_path), "--output", str(output_path)],
    )

    cli.main()

    assert captured["config"] == {"scenario": "smoke"}
    assert captured["output"] == output_path
