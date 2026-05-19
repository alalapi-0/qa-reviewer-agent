"""Phase 4+ patch planning stubs — no writes in Round 00."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class PatchPlan:
    description: str
    files: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return {"description": self.description, "files": self.files}


class PatchPlanner:
    """Stub: future rounds may plan patches; Round 00 is read-only."""

    def plan(self, task: str, context: str) -> PatchPlan:
        return PatchPlan(
            description="Patch planning is disabled in Round 00 (read-only phase).",
            files=[],
        )
