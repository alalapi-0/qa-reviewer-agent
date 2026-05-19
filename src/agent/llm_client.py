"""OpenAI-compatible LLM client."""

from __future__ import annotations

from typing import Any

import httpx

from agent.config import AgentConfig


class LLMClient:
    def __init__(self, config: AgentConfig) -> None:
        self.config = config

    @property
    def is_configured(self) -> bool:
        return bool(self.config.openai_api_key)

    def chat(self, messages: list[dict[str, str]]) -> str:
        if not self.is_configured:
            raise RuntimeError("OPENAI_API_KEY is not set")

        url = f"{self.config.openai_base_url.rstrip('/')}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.config.openai_api_key}",
            "Content-Type": "application/json",
        }
        payload: dict[str, Any] = {
            "model": self.config.openai_model,
            "messages": messages,
            "max_tokens": self.config.max_tokens,
            "temperature": self.config.temperature,
        }
        with httpx.Client(timeout=120.0) as client:
            resp = client.post(url, headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
        return data["choices"][0]["message"]["content"]
