from __future__ import annotations

from pathlib import Path

from evoagent.auditor.drift import detect_forbidden_references, detect_interface_breakage
from evoagent.auditor.report import write_audit_report
from evoagent.auditor.trace_audit import audit_log_completeness
from evoagent.runtime.submission import validate_submission


class AgentAuditor:
    def __init__(self, max_retries: int = 3):
        self.max_retries = max_retries

    def audit(self, workspace: Path, agent_id: str, attempt: int, expected_folds: list[int]) -> Path:
        issues = []
        issues.extend(audit_log_completeness(workspace))
        issues.extend(detect_forbidden_references(workspace))
        issues.extend(detect_interface_breakage(workspace))
        issues.extend(
            {"severity": "high", "type": "invalid_submission", "message": error}
            for error in validate_submission(workspace, expected_folds)
        )
        if not issues:
            status = "approved"
        elif attempt < self.max_retries:
            status = "rejected_retry"
        else:
            status = "rejected_final"
        return write_audit_report(workspace, agent_id, attempt, status, issues)

