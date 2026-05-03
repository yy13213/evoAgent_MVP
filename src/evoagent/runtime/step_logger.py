from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import append_jsonl
from evoagent.storage.state import utc_now


def record_step(workspace: Path, step_id: int, phase: str, action: str, **payload: Any) -> None:
    append_jsonl(
        workspace / "logs" / "timeline.jsonl",
        {
            "time": utc_now(),
            "step_id": step_id,
            "phase": phase,
            "action": action,
            **payload,
        },
    )

