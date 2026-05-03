from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from evoagent.datasets.task_bundle import create_phase0_bundle
from evoagent.orchestrator.manager import ExperimentManager
from evoagent.storage.jsonl import read_json, write_json


app = typer.Typer(help="evoAgent MVP CLI.")
console = Console()


@app.command()
def prepare_data(config: Path = typer.Option(Path("configs/phase2.yaml"), "--config", "-c")) -> None:
    """Prepare data-cache manifests and task bundles on the Ubuntu runtime."""
    manager = ExperimentManager(config)
    manager.prepare_data()
    console.print(f"[green]Prepared data bundle manifests from[/green] {config}")


@app.command()
def build_task_bundles(config: Path = typer.Option(Path("configs/phase2.yaml"), "--config", "-c")) -> None:
    """Build task-bundle manifests without launching agents."""
    manager = ExperimentManager(config)
    manager.prepare_data()
    console.print("[green]Task bundles ready.[/green]")


@app.command()
def init(config: Path = typer.Option(Path("configs/phase2.yaml"), "--config", "-c")) -> None:
    """Initialize a new experiment with four root agents."""
    manager = ExperimentManager(config)
    run_dir = manager.init_experiment()
    console.print(f"[green]Initialized experiment:[/green] {run_dir}")


@app.command()
def run(config: Path = typer.Option(Path("configs/phase2.yaml"), "--config", "-c")) -> None:
    """Initialize an experiment and mark it ready for the Linux worker pool."""
    manager = ExperimentManager(config)
    manager.run_forever()
    console.print("[yellow]Orchestrator state created. Start worker pool on Ubuntu for long-running jobs.[/yellow]")


@app.command()
def resume(run_dir: Path = typer.Option(..., "--run-dir")) -> None:
    """Resume an existing run by clearing manual stop flags."""
    state_path = run_dir / "experiment_state.json"
    state = read_json(state_path)
    state["manual_stop_requested"] = False
    state["status"] = "resume_requested"
    write_json(state_path, state)
    console.print(f"[green]Resume requested:[/green] {run_dir}")


@app.command()
def stop(run_dir: Path = typer.Option(..., "--run-dir")) -> None:
    """Request a graceful stop through JSON state."""
    state_path = run_dir / "experiment_state.json"
    state = read_json(state_path)
    state["manual_stop_requested"] = True
    state["status"] = "stop_requested"
    write_json(state_path, state)
    console.print(f"[red]Stop requested:[/red] {run_dir}")


if __name__ == "__main__":
    app()

