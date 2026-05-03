from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

from evoagent.agent.project import ROOT_ARCHETYPES, create_root_agent
from evoagent.datasets.matbench_cache import prepare_matbench_cache
from evoagent.datasets.task_bundle import create_phase0_bundle
from evoagent.storage.jsonl import append_jsonl, write_json
from evoagent.storage.state import RunPaths, emit_event, update_experiment_state, utc_now


def new_experiment_id(prefix: str = "EXP") -> str:
    now = datetime.now(ZoneInfo("Asia/Shanghai"))
    return f"{prefix}-{now:%Y%m%d-%H%M%S}"


class ExperimentManager:
    def __init__(self, config_path: Path):
        self.config_path = config_path
        self.config = yaml.safe_load(config_path.read_text(encoding="utf-8"))

    def prepare_data(self) -> None:
        phase = self.config["experiment"]["phase"]
        if phase == "phase0":
            create_phase0_bundle(Path("data_cache"))
            return
        matbench = self.config.get("matbench", {})
        prepare_matbench_cache(Path(matbench.get("cache_dir", "data_cache/matbench")), matbench.get("tasks", []), matbench.get("folds", []))

    def init_experiment(self) -> Path:
        exp_id = new_experiment_id()
        root_dir = Path(self.config["experiment"].get("root_dir", "runs"))
        run_dir = root_dir / exp_id
        paths = RunPaths(run_dir)
        for path in [paths.agents_dir, paths.shared_dir, paths.private_dir, run_dir / "checkpoints"]:
            path.mkdir(parents=True, exist_ok=True)
        write_json(
            paths.experiment_state,
            {
                "experiment_id": exp_id,
                "phase": self.config["experiment"]["phase"],
                "status": "initialized",
                "current_generation": "G0000",
                "population_size": 0,
                "manual_stop_requested": False,
                "created_at": utc_now(),
                **self.config.get("capacity", {}),
            },
        )
        (run_dir / "config.yaml").write_text(yaml.safe_dump(self.config, sort_keys=False), encoding="utf-8")
        agents = []
        for index, archetype in enumerate(ROOT_ARCHETYPES):
            agent_id = f"A-G0000-{index + 1:03d}"
            agent = create_root_agent(run_dir, agent_id, archetype)
            agents.append(agent)
            append_jsonl(run_dir / "population.jsonl", agent.to_json())
            emit_event(paths, "agent_created", agent_id=agent_id, archetype=archetype)
        update_experiment_state(paths, {"population_size": len(agents), "status": "ready"})
        return run_dir

    def run_forever(self) -> None:
        """Create a run record for the Linux orchestrator loop.

        The real worker loop intentionally has no generation limit and should be
        controlled through Dashboard state files. This method does not run long
        tasks on the development machine.
        """
        run_dir = self.init_experiment()
        paths = RunPaths(run_dir)
        update_experiment_state(paths, {"status": "orchestrator_ready"})
        emit_event(paths, "orchestrator_ready", message="Start Linux worker pool to consume jobs. Dashboard controls stop/pause.")

