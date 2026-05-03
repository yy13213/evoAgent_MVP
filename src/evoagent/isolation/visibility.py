from __future__ import annotations

import shutil
from pathlib import Path


def attach_readonly_task_bundle(agent_workspace: Path, bundle_path: Path) -> Path:
    target = agent_workspace / "task_bundle"
    target.mkdir(parents=True, exist_ok=True)
    manifest = target / "bundle_pointer.txt"
    manifest.write_text(str(bundle_path.resolve()), encoding="utf-8")
    return target


def copy_public_feedback(agent_workspace: Path, feedback_path: Path) -> Path:
    target = agent_workspace / "feedback" / feedback_path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(feedback_path, target)
    return target

