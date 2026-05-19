"""Input/output contract helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class AgentInput:
    task: str
    context: str | None = None

    def to_messages_user_content(self) -> str:
        parts = [f"## Task\n{self.task}"]
        if self.context:
            parts.append(f"## Context\n{self.context}")
        return "\n\n".join(parts)


@dataclass
class AgentOutput:
    markdown: str
    metadata: dict[str, Any] | None = None

    def validate_non_empty(self) -> None:
        if not self.markdown or not self.markdown.strip():
            raise ValueError("Agent output markdown is empty")
