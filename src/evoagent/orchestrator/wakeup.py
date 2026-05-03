from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from evoagent.storage.jsonl import append_jsonl


WAKEUP_PROMPT = """Continue working. Do not stop.
Summarize the current state briefly, inspect the latest errors and logs, then proceed until the assigned task is complete.
Do not ask questions. Do not wait for confirmation. If the previous attempt is stuck, repair it and continue."""


def minutes_since(iso_timestamp: str) -> float:
    last = datetime.fromisoformat(iso_timestamp.replace("Z", "+00:00"))
    now = datetime.now(timezone.utc)
    return (now - last).total_seconds() / 60


def should_wake(heartbeat: dict, idle_soft_minutes: int) -> bool:
    if not heartbeat or "last_update" not in heartbeat:
        return True
    return minutes_since(str(heartbeat["last_update"])) >= idle_soft_minutes


def record_wakeup(log_path: Path, job_id: str, reason: str, prompt: str = WAKEUP_PROMPT) -> None:
    append_jsonl(log_path, {"event": "wakeup_sent", "job_id": job_id, "reason": reason, "prompt": prompt})

