from __future__ import annotations

from pathlib import Path

from evoagent.storage.jsonl import read_json, write_json


def create_crossover_request(parent_a: Path, parent_b: Path, child_workspace: Path) -> Path:
    request = {
        "parents": [str(parent_a), str(parent_b)],
        "inheritance_policy": [
            "Use stronger benchmark strategy from either parent when supported by logs.",
            "Use lower-token workflow policy from either parent when benchmark is not harmed.",
            "Merge successful repair memories.",
            "Resolve conflicts explicitly in crossover_report.json.",
        ],
        "parent_a_manifest": read_json(parent_a / "manifest.json", default={}),
        "parent_b_manifest": read_json(parent_b / "manifest.json", default={}),
    }
    path = child_workspace / "feedback" / "crossover_request.json"
    write_json(path, request)
    return path

