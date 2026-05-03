from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import write_json
from evoagent.storage.state import utc_now


def write_audit_report(
    workspace: Path,
    agent_id: str,
    attempt: int,
    status: str,
    issues: list[dict[str, Any]],
    evidence: list[dict[str, Any]] | None = None,
) -> Path:
    report = {
        "audit_id": f"AUDIT-{agent_id}-{attempt:03d}",
        "agent_id": agent_id,
        "attempt": attempt,
        "status": status,
        "implementation_drift": any(issue.get("type") == "implementation_drift" for issue in issues),
        "issues": issues,
        "evidence": evidence or [],
        "created_at": utc_now(),
        "next_action": "retry" if status == "rejected_retry" else "approve" if status == "approved" else "reject_final",
    }
    path = workspace / "audit" / "audit_report.json"
    write_json(path, report)
    return path

