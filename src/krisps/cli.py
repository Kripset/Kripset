"""Command-line entry point."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path

import yaml

from .experiment import run_experiments

logger = logging.getLogger(__name__)


def main() -> None:
    """Run the configured paired synthetic experiments from the command line."""
    parser = argparse.ArgumentParser(prog="krisps-monitor")
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="run paired synthetic experiments")
    run.add_argument("--config", type=Path, required=True)
    run.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    with args.config.open(encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    summary = run_experiments(config, args.output)
    logger.info("wrote %d scenario/method summary rows to %s", len(summary), args.output)
