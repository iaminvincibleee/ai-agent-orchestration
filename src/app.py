"""CLI for comparing single-agent and multi-agent workflows."""

import argparse
import json
from pathlib import Path

import yaml

from .orchestration import run_multi_agent, run_single_agent

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("single", "multi"), default="single")
    parser.add_argument("--query", required=True)
    parser.add_argument("--environment", choices=("dev", "sit", "uat", "prod"), default="dev")
    args = parser.parse_args()

    config_path = ROOT / "config" / "environments" / f"{args.environment}.yaml"
    with config_path.open(encoding="utf-8") as config_file:
        config = yaml.safe_load(config_file)
    if args.mode == "multi":
        result = run_multi_agent(args.query, max_handoffs=config["max_handoffs"])
    else:
        result = run_single_agent(args.query)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
