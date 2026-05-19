import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent.skill_loader import list_skills, load_default_skills


def test_skills():
    names = list_skills()
    assert len(names) >= 2
    block = load_default_skills()
    assert "Skill:" in block or len(block) == 0
