from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import append_jsonl, read_jsonl
from evoagent.storage.state import utc_now


def record_tool_call(workspace: Path, tool_name: str, success: bool, **payload: Any) -> None:
    append_jsonl(
        workspace / "logs" / "tool_calls.jsonl",
        {"time": utc_now(), "tool_name": tool_name, "success": success, **payload},
    )


def summarize_tool_calls(workspace: Path) -> dict[str, dict[str, int]]:
    summary: dict[str, dict[str, int]] = {}
    for row in read_jsonl(workspace / "logs" / "tool_calls.jsonl"):
        name = str(row.get("tool_name", "unknown"))
        summary.setdefault(name, {"calls": 0, "success": 0, "failure": 0})
        summary[name]["calls"] += 1
        if row.get("success"):
            summary[name]["success"] += 1
        else:
            summary[name]["failure"] += 1
    return summary

