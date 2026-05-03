from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import append_jsonl, read_json, write_json


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class RunPaths:
    run_dir: Path

    @property
    def experiment_state(self) -> Path:
        return self.run_dir / "experiment_state.json"

    @property
    def events(self) -> Path:
        return self.run_dir / "events.jsonl"

    @property
    def jobs(self) -> Path:
        return self.run_dir / "jobs.jsonl"

    @property
    def scores(self) -> Path:
        return self.run_dir / "scores.jsonl"

    @property
    def lineage(self) -> Path:
        return self.run_dir / "lineage.jsonl"

    @property
    def agents_dir(self) -> Path:
        return self.run_dir / "agents"

    @property
    def shared_dir(self) -> Path:
        return self.run_dir / "shared"

    @property
    def private_dir(self) -> Path:
        return self.run_dir / "private"


def update_experiment_state(paths: RunPaths, patch: dict[str, Any]) -> dict[str, Any]:
    state = read_json(paths.experiment_state)
    state.update(patch)
    state["updated_at"] = utc_now()
    write_json(paths.experiment_state, state)
    return state


def emit_event(paths: RunPaths, event: str, **payload: Any) -> None:
    append_jsonl(paths.events, {"time": utc_now(), "event": event, **payload})

