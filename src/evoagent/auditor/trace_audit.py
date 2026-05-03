from __future__ import annotations

from pathlib import Path


REQUIRED_LOGS = [
    "logs/timeline.jsonl",
    "logs/tool_calls.jsonl",
    "logs/token_ledger.jsonl",
    "logs/file_changes.jsonl",
]


def audit_log_completeness(workspace: Path) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    for rel in REQUIRED_LOGS:
        path = workspace / rel
        if not path.exists():
            issues.append({"severity": "high", "type": "missing_log", "message": f"Missing log file: {rel}"})
        elif path.stat().st_size == 0:
            issues.append({"severity": "medium", "type": "empty_log", "message": f"Empty log file: {rel}"})
    return issues

