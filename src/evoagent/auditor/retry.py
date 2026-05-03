from __future__ import annotations


def should_retry(audit_status: str, attempt: int, max_retries: int = 3) -> bool:
    return audit_status == "rejected_retry" and attempt < max_retries


def build_retry_feedback(audit_report: dict) -> str:
    issues = audit_report.get("issues", [])
    lines = ["Audit rejected the modification. Fix the following issues before resubmission:"]
    for index, issue in enumerate(issues, start=1):
        lines.append(f"{index}. [{issue.get('severity', 'unknown')}] {issue.get('message', issue)}")
    lines.append("Do not ask questions. Repair, test, and write the required JSON outputs.")
    return "\n".join(lines)

