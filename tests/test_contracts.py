import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent.contracts import AgentInput, AgentOutput
from agent.safety import is_dangerous_command, validate_task


def test_contracts_and_safety():
    inp = AgentInput(task="hello", context="ctx")
    assert "hello" in inp.to_messages_user_content()
    out = AgentOutput(markdown="# ok")
    out.validate_non_empty()
    assert is_dangerous_command("rm -rf /")
    ok, _ = validate_task("safe task")
    assert ok
