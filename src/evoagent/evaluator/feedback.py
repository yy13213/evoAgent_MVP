from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import read_jsonl, write_json


def generate_public_feedback(workspace: Path, score_record: dict[str, Any], audit_report: dict[str, Any] | None = None) -> Path:
    timeline = read_jsonl(workspace / "logs" / "timeline.jsonl")
    token_ledger = read_jsonl(workspace / "logs" / "token_ledger.jsonl")
    issues = audit_report.get("issues", []) if audit_report else []
    feedback = {
        "agent_id": score_record.get("agent_id"),
        "survival_score": score_record.get("survival_score"),
        "benchmark_score": score_record.get("benchmark_score"),
        "token_efficiency_score": score_record.get("token_efficiency_score"),
        "step_level_directions": _step_level_directions(timeline, token_ledger, issues),
        "mutation_requirement": "Every child must apply repair-first mutation before any additional mutation or crossover.",
    }
    path = workspace / "feedback" / "public_feedback.json"
    write_json(path, feedback)
    return path


def _step_level_directions(timeline: list[dict[str, Any]], token_ledger: list[dict[str, Any]], issues: list[dict[str, Any]]) -> list[dict[str, str]]:
    directions: list[dict[str, str]] = []
    for issue in issues[:5]:
        directions.append(
            {
                "location": issue.get("file", "audit"),
                "evidence": issue.get("message", ""),
                "required_change": "Repair this issue first, then rerun the smallest validation that proves the fix.",
            }
        )
    failed_steps = [step for step in timeline if step.get("error") or step.get("result") == "failed"]
    for step in failed_steps[:5]:
        directions.append(
            {
                "location": f"step {step.get('step_id', '?')} / {step.get('phase', 'unknown')}",
                "evidence": str(step.get("error", step.get("output", "")))[:500],
                "required_change": "Localize the failure, modify only the relevant module, and record repair -> retest in logs.",
            }
        )
    if token_ledger:
        total = sum(float(row.get("tokens", row.get("total_tokens", 0)) or 0) for row in token_ledger)
        directions.append(
            {
                "location": "token ledger",
                "evidence": f"Observed token total from ledger rows: {total:.0f}",
                "required_change": "Compress repeated planning/debugging steps unless they materially improve benchmark score.",
            }
        )
    return directions

