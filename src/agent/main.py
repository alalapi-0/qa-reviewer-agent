"""Agent entry point."""

from __future__ import annotations

from agent.config import AgentConfig
from agent.contracts import AgentInput, AgentOutput
from agent.llm_client import LLMClient
from agent.prompt_loader import build_system_prompt
from agent.report_writer import write_latest
from agent.safety import validate_task
from agent.skill_loader import load_default_skills


def run_agent(agent_name: str, task: str, context: str | None = None) -> AgentOutput:
    ok, err = validate_task(task)
    if not ok:
        return AgentOutput(markdown=f"# Blocked\n\n{err}")

    config = AgentConfig.load(agent_name)
    client = LLMClient(config)

    if not client.is_configured:
        msg = (
            "# Agent 未配置 API Key\n\n"
            "请复制 `.env.example` 为 `.env` 并设置 `OPENAI_API_KEY` 与 `OPENAI_MODEL`。\n\n"
            f"**Agent**: {agent_name}\n"
            f"**Task**: {task}\n"
        )
        write_latest(msg)
        return AgentOutput(markdown=msg, metadata={"configured": False})

    system = build_system_prompt()
    skills = load_default_skills()
    if skills:
        system += "\n\n---\n\n# Skills\n\n" + skills

    user_content = AgentInput(task=task, context=context).to_messages_user_content()
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user_content},
    ]

    try:
        content = client.chat(messages)
    except Exception as exc:  # noqa: BLE001
        content = f"# LLM 调用失败\n\n```\n{exc}\n```"

    output = AgentOutput(markdown=content, metadata={"configured": True})
    output.validate_non_empty()
    write_latest(output.markdown)
    return output
