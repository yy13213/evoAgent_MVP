from __future__ import annotations

import shutil
from pathlib import Path

from evoagent.storage.jsonl import write_json
from evoagent.storage.state import utc_now


def create_checkpoint(run_dir: Path, generation: str, agent_ids: list[str]) -> Path:
    checkpoint_dir = run_dir / "checkpoints" / generation
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for agent_id in agent_ids:
        src = run_dir / "agents" / agent_id
        dst = checkpoint_dir / "agents" / agent_id
        if dst.exists():
            shutil.rmtree(dst)
        if src.exists():
            shutil.copytree(src, dst)
            records.append({"agent_id": agent_id, "checkpoint_path": str(dst)})
    write_json(
        checkpoint_dir / "checkpoint_manifest.json",
        {"generation": generation, "created_at": utc_now(), "agents": records},
    )
    return checkpoint_dir

