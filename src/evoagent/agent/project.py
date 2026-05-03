from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

from evoagent.agent.spec import AgentSpec
from evoagent.storage.jsonl import write_json


ROOT_ARCHETYPES = [
    "stable_baseline",
    "fast_repair",
    "token_aware",
    "aggressive_modeling",
]


def create_root_agent(run_dir: Path, agent_id: str, archetype: str) -> AgentSpec:
    workspace = run_dir / "agents" / agent_id / "workspace"
    for subdir in ["logs", "feedback", "audit", "submission", "snapshots", "task_bundle"]:
        (workspace / subdir).mkdir(parents=True, exist_ok=True)
    manifest = {
        "agent_id": agent_id,
        "generation": "G0000",
        "parents": [],
        "archetype": archetype,
        "status": "created",
        "policy": _archetype_policy(archetype),
    }
    write_json(workspace / "manifest.json", manifest)
    (workspace / "README_AGENT.md").write_text(_agent_readme(archetype), encoding="utf-8")
    return AgentSpec(agent_id=agent_id, generation="G0000", parents=[], archetype=archetype, workspace=workspace)


def snapshot_agent(agent: AgentSpec, snapshot_dir: Path) -> Path:
    target = snapshot_dir / agent.agent_id
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(agent.workspace, target)
    return target


def project_hash(path: Path) -> str:
    digest = hashlib.sha256()
    for file in sorted(path.rglob("*")):
        if file.is_file() and ".lock" not in file.name:
            digest.update(str(file.relative_to(path)).encode("utf-8"))
            digest.update(file.read_bytes())
    return digest.hexdigest()


def _archetype_policy(archetype: str) -> dict[str, str]:
    policies = {
        "stable_baseline": {
            "goal": "Prioritize correctness, reproducibility, and valid submissions.",
            "workflow": "Build a simple baseline first, run all required folds, then make minimal repairs.",
        },
        "fast_repair": {
            "goal": "Find failures quickly and repair them with short test loops.",
            "workflow": "Read logs before edits, create repair plans, retest after every fix.",
        },
        "token_aware": {
            "goal": "Use compact planning and avoid repeated reasoning while preserving benchmark quality.",
            "workflow": "Prefer reusable scripts, concise logs, and bounded debugging.",
        },
        "aggressive_modeling": {
            "goal": "Pursue stronger benchmark performance while keeping complete logs and submissions.",
            "workflow": "Try stronger modeling strategies and validate them across all folds.",
        },
    }
    return policies[archetype]


def _agent_readme(archetype: str) -> str:
    return f"""# Agent Workspace

Archetype: {archetype}

You may edit files in this workspace only. You may read your own logs, feedback, audit reports, and the read-only task bundle. You must not access evaluator-private files or other agents.

Required outputs:
- submission/submission_manifest.json
- submission/run_report.json
- submission/token_usage.json
- submission/tool_usage.json
- logs/timeline.jsonl
- logs/tool_calls.jsonl
- logs/token_ledger.jsonl
- logs/file_changes.jsonl
"""

