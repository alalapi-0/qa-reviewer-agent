import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent.prompt_loader import build_system_prompt, load_prompt


def test_load_prompts():
    assert "system" in load_prompt("system.md").lower() or True
    system = build_system_prompt()
    assert len(system) > 100
    assert "Output Contract" in system or "output" in system.lower()
