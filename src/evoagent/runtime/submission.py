from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import read_json


REQUIRED_SUBMISSION_FILES = [
    "submission/submission_manifest.json",
    "submission/run_report.json",
    "submission/token_usage.json",
    "submission/tool_usage.json",
]


def validate_submission(workspace: Path, expected_folds: list[int]) -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_SUBMISSION_FILES:
        if not (workspace / rel).exists():
            errors.append(f"Missing required file: {rel}")
    manifest_path = workspace / "submission" / "submission_manifest.json"
    if manifest_path.exists():
        manifest = read_json(manifest_path)
        completed = set(manifest.get("folds", []))
        missing = sorted(set(expected_folds) - completed)
        if missing:
            errors.append(f"Submission manifest missing folds: {missing}")
        prediction_files = manifest.get("prediction_files", {})
        for fold in expected_folds:
            rel = prediction_files.get(f"fold_{fold}")
            if not rel:
                errors.append(f"Missing prediction file entry for fold_{fold}")
            elif not (workspace / "submission" / rel).exists() and not (workspace / rel).exists():
                errors.append(f"Prediction file not found for fold_{fold}: {rel}")
    return errors


def validate_prediction_csv(path: Path, expected_rows: int | None = None) -> list[str]:
    errors: list[str] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ["sample_id", "prediction"]:
            errors.append("Prediction CSV must have exactly: sample_id,prediction")
        rows = list(reader)
    if expected_rows is not None and len(rows) != expected_rows:
        errors.append(f"Prediction row count mismatch: expected {expected_rows}, found {len(rows)}")
    return errors

