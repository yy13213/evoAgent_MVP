from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import write_json


def create_phase0_bundle(cache_dir: Path) -> Path:
    bundle = cache_dir / "task_bundles" / "phase0_smoke"
    bundle.mkdir(parents=True, exist_ok=True)
    write_json(
        bundle / "task_spec.json",
        {
            "kind": "synthetic_smoke",
            "description": "Build a valid submission for a tiny synthetic regression task.",
            "folds": [0],
            "prediction_format": ["sample_id", "prediction"],
        },
    )
    write_json(bundle / "fold_paths.json", {"fold_0": {"train": "train.csv", "test": "test.csv"}})
    return bundle


def create_matbench_bundle(cache_dir: Path, task: str, folds: list[int]) -> Path:
    bundle = cache_dir / "task_bundles" / task
    bundle.mkdir(parents=True, exist_ok=True)
    write_json(
        bundle / "task_spec.json",
        {
            "kind": "matbench",
            "task": task,
            "folds": folds,
            "prediction_format": ["sample_id", "prediction"],
            "note": "Data should be prepared on Ubuntu before agents run. Agents receive this bundle read-only.",
        },
    )
    write_json(
        bundle / "fold_paths.json",
        {f"fold_{fold}": {"train": f"folds/{task}/fold_{fold}/train.parquet", "test": f"folds/{task}/fold_{fold}/test.parquet"} for fold in folds},
    )
    return bundle

