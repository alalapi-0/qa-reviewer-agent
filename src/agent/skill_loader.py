"""Load skill markdown files."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT / "skills"
MAX_SKILLS = 3


def list_skills() -> list[str]:
    if not SKILLS_DIR.exists():
        return []
    return sorted(p.name for p in SKILLS_DIR.glob("*.md") if p.name != "README.md")


def load_skill(name: str) -> str:
    path = SKILLS_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Skill not found: {path}")
    return path.read_text(encoding="utf-8")


def load_default_skills(max_count: int = MAX_SKILLS) -> str:
    names = list_skills()[:max_count]
    if not names:
        return ""
    blocks = [f"## Skill: {n}\n\n{load_skill(n)}" for n in names]
    return "\n\n".join(blocks)
