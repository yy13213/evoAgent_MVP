from __future__ import annotations

from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any
from uuid import uuid4

from evoagent.storage.jsonl import append_jsonl
from evoagent.storage.state import utc_now


@dataclass
class JobSpec:
    job_id: str
    job_type: str
    agent_id: str | None
    status: str
    workspace: str
    log_path: str
    created_at: str
    payload: dict[str, Any]


def new_job(job_type: str, workspace: Path, log_path: Path, agent_id: str | None = None, **payload: Any) -> JobSpec:
    return JobSpec(
        job_id=f"JOB-{uuid4().hex[:12]}",
        job_type=job_type,
        agent_id=agent_id,
        status="pending",
        workspace=str(workspace),
        log_path=str(log_path),
        created_at=utc_now(),
        payload=payload,
    )


def enqueue_job(jobs_path: Path, job: JobSpec) -> None:
    append_jsonl(jobs_path, asdict(job))

