"""Configuration loaded from environment."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]


@dataclass
class AgentConfig:
    agent_name: str
    openai_api_key: str | None
    openai_base_url: str
    openai_model: str
    max_tokens: int
    temperature: float

    @classmethod
    def load(cls, agent_name: str) -> "AgentConfig":
        load_dotenv(ROOT / ".env")
        return cls(
            agent_name=agent_name,
            openai_api_key=os.getenv("OPENAI_API_KEY") or None,
            openai_base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
            openai_model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            max_tokens=int(os.getenv("MAX_TOKENS", "4096")),
            temperature=float(os.getenv("TEMPERATURE", "0.2")),
        )
