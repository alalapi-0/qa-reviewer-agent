"""Safety checks and dangerous command blocking."""

from __future__ import annotations

import re

DANGEROUS_PATTERNS = [
    r"\brm\s+-rf\b",
    r"\bsudo\b",
    r"\bchmod\s+777\b",
    r"\bcurl\s+.*\|\s*sh\b",
    r"\bwget\s+.*\|\s*sh\b",
    r"\bdrop\s+database\b",
    r"\bformat\s+c:\b",
    r">\s*/dev/",
    r"\beval\s*\(",
    r"\bexec\s*\(",
]

COMPILED = [re.compile(p, re.IGNORECASE) for p in DANGEROUS_PATTERNS]


def is_dangerous_command(text: str) -> bool:
    return any(p.search(text) for p in COMPILED)


def validate_task(task: str) -> tuple[bool, str | None]:
    if is_dangerous_command(task):
        return False, "Task contains blocked dangerous command patterns."
    return True, None


def assert_read_only_phase(phase: int = 0) -> None:
    if phase < 4:
        return
    raise NotImplementedError("Write phase not enabled in Round 00.")
