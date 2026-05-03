from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import read_json, write_json


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class HeartbeatStatus:
    job_id: str
    status: str
    current_phase: str
    last_update: str
    latest_log_offset: int = 0
    tokens_used: int = 0


class HeartbeatWriter:
    def __init__(self, heartbeat_path: Path):
        self.heartbeat_path = heartbeat_path

    def beat(self, job_id: str, status: str, current_phase: str, **extra: Any) -> None:
        payload = {
            "job_id": job_id,
            "status": status,
            "current_phase": current_phase,
            "last_update": utc_now(),
            **extra,
        }
        write_json(self.heartbeat_path, payload)


def read_heartbeat(path: Path) -> dict[str, Any]:
    return read_json(path, default={})

