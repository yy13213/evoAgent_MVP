from __future__ import annotations

from pathlib import Path


FORBIDDEN_MARKERS = [
    "private/evaluator",
    "hidden_scores",
    "other agents",
    "test label",
]


def detect_forbidden_references(workspace: Path) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    for file in workspace.rglob("*"):
        if file.is_file() and file.suffix in {".py", ".md", ".json", ".yaml", ".yml", ".txt"}:
            text = file.read_text(encoding="utf-8", errors="ignore").lower()
            for marker in FORBIDDEN_MARKERS:
                if marker in text:
                    issues.append(
                        {
                            "severity": "high",
                            "type": "implementation_drift",
                            "file": str(file),
                            "message": f"Forbidden marker appears in file: {marker}",
                        }
                    )
    return issues


def detect_interface_breakage(workspace: Path) -> list[dict[str, str]]:
    entrypoints = list(workspace.rglob("*.py"))
    text = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in entrypoints)
    if "submission_manifest.json" not in text and not (workspace / "submission" / "submission_manifest.json").exists():
        return [
            {
                "severity": "high",
                "type": "missing_submission_contract",
                "message": "Workspace does not appear to create submission_manifest.json.",
            }
        ]
    return []

