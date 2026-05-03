from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import read_json, read_jsonl, write_json


def build_repair_plan(workspace: Path) -> Path:
    audit = read_json(workspace / "audit" / "audit_report.json", default={})
    feedback = read_json(workspace / "feedback" / "public_feedback.json", default={})
    failed_steps = [row for row in read_jsonl(workspace / "logs" / "timeline.jsonl") if row.get("error") or row.get("result") == "failed"]
    plan = {
        "source": ["audit_report", "public_feedback", "timeline"],
        "priority": "repair_first",
        "audit_issues": audit.get("issues", []),
        "feedback_directions": feedback.get("step_level_directions", []),
        "failed_steps": failed_steps[:20],
        "instruction": "Apply this repair plan before any additional mutation or crossover changes.",
    }
    path = workspace / "feedback" / "repair_plan.json"
    write_json(path, plan)
    return path

