from __future__ import annotations

from pathlib import Path

from evoagent.datasets.task_bundle import create_matbench_bundle
from evoagent.storage.jsonl import write_json


def prepare_matbench_cache(cache_dir: Path, tasks: list[str], folds: list[int]) -> None:
    """Prepare bundle manifests for Ubuntu-side data predownload.

    Real Matbench download/extraction should run on the Ubuntu runtime, not on
    this development machine. This function writes the expected cache layout and
    bundle metadata so workers do not redownload data per agent.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    bundles = []
    for task in tasks:
        bundles.append(str(create_matbench_bundle(cache_dir, task, folds)))
    write_json(
        cache_dir / "manifest.json",
        {
            "status": "bundle_manifests_created",
            "tasks": tasks,
            "folds": folds,
            "bundles": bundles,
            "ubuntu_action_required": "Run the real downloader/materializer before launching agents.",
        },
    )

