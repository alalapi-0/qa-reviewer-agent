#!/usr/bin/env python3
"""Run the agent from CLI."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent.main import run_agent

AGENT_NAME = "qa-reviewer-agent"


def main() -> int:
    parser = argparse.ArgumentParser(description="Run QA Reviewer Agent")
    parser.add_argument("--task", required=True, help="Task description")
    parser.add_argument("--context", default=None, help="Optional context")
    args = parser.parse_args()

    result = run_agent(AGENT_NAME, args.task, args.context)
    print(result.markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
