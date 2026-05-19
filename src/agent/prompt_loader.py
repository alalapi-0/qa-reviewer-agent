"""Load prompt markdown files."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROMPTS_DIR = ROOT / "prompts"


def load_prompt(name: str) -> str:
    path = PROMPTS_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Prompt not found: {path}")
    return path.read_text(encoding="utf-8")


def build_system_prompt() -> str:
    parts = [
        load_prompt("system.md"),
        load_prompt("role.md"),
        load_prompt("output_contract.md"),
        load_prompt("safety_rules.md"),
    ]
    return "\n\n---\n\n".join(parts)
