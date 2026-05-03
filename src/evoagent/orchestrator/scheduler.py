from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.orchestrator.job_queue import enqueue_job, new_job
from evoagent.storage.state import RunPaths, emit_event


class Scheduler:
    """Creates JSONL job records. A Linux worker pool consumes these records."""

    def __init__(self, paths: RunPaths):
        self.paths = paths

    def schedule_agent_run(self, agent_id: str, workspace: Path, task_bundle: Path) -> None:
        log_path = workspace / "logs" / "agent_run.jsonl"
        job = new_job("agent_run", workspace, log_path, agent_id, task_bundle=str(task_bundle))
        enqueue_job(self.paths.jobs, job)
        emit_event(self.paths, "job_scheduled", job_id=job.job_id, job_type=job.job_type, agent_id=agent_id)

    def schedule_claude_modify(self, agent_id: str, workspace: Path, feedback_path: Path) -> None:
        log_path = workspace / "logs" / "claude_modify.jsonl"
        job = new_job("claude_modify", workspace, log_path, agent_id, feedback_path=str(feedback_path))
        enqueue_job(self.paths.jobs, job)
        emit_event(self.paths, "job_scheduled", job_id=job.job_id, job_type=job.job_type, agent_id=agent_id)

    def schedule_audit(self, agent_id: str, workspace: Path, attempt: int) -> None:
        log_path = workspace / "logs" / "audit.jsonl"
        job = new_job("audit", workspace, log_path, agent_id, attempt=attempt)
        enqueue_job(self.paths.jobs, job)
        emit_event(self.paths, "job_scheduled", job_id=job.job_id, job_type=job.job_type, agent_id=agent_id)

    def schedule_custom(self, job_type: str, workspace: Path, payload: dict[str, Any]) -> None:
        log_path = workspace / "logs" / f"{job_type}.jsonl"
        job = new_job(job_type, workspace, log_path, payload=payload)
        enqueue_job(self.paths.jobs, job)
        emit_event(self.paths, "job_scheduled", job_id=job.job_id, job_type=job.job_type)

