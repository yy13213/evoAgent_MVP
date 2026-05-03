from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any


@dataclass
class AgentSpec:
    agent_id: str
    generation: str
    parents: list[str]
    archetype: str
    workspace: Path
    status: str = "created"

    def to_json(self) -> dict[str, Any]:
        data = asdict(self)
        data["workspace"] = str(self.workspace)
        return data

