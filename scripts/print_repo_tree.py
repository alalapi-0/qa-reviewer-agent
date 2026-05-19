#!/usr/bin/env python3
"""Print repository tree."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent.repo_reader import summarize_tree

if __name__ == "__main__":
    print(summarize_tree(ROOT))
