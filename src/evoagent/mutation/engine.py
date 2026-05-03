from __future__ import annotations

from pathlib import Path

from evoagent.mutation.repair import build_repair_plan
from evoagent.storage.jsonl import write_json


ADDITIONAL_MUTATIONS = [
    "prompt_compression",
    "workflow_reorganization",
    "tool_policy",
    "memory_policy",
    "modeling_strategy",
    "debugging_strategy",
]


def create_mutation_request(workspace: Path, additional_mutation: str) -> Path:
    repair_plan = build_repair_plan(workspace)
    request = {
        "mutation_stack": ["repair", additional_mutation],
        "repair_plan_path": str(repair_plan),
        "rule": "Repair is mandatory and must be applied before the additional mutation.",
    }
    path = workspace / "feedback" / "mutation_request.json"
    write_json(path, request)
    return path

