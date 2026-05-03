# evoAgent MVP

evoAgent is an evolutionary research-agent platform for Matbench-style scientific tasks. Each agent is a complete project that can run, log, receive black-box feedback, modify itself through Claude Code, pass an audit gate, and reproduce through repair-first mutation or crossover.

The MVP is optimized for a Linux/Ubuntu runtime where Claude Code is launched against a local Qwen model through a vLLM-compatible Anthropic endpoint. This development machine is used only to author project code and documentation; real Matbench runs and Claude sessions should happen on the Ubuntu host.

## Core Idea

Agents are not forced to complete tasks under a hard token limit. Instead, token usage is part of the black-box evaluator:

```text
survival_score = 0.90 * benchmark_score + 0.10 * token_efficiency_score
```

The evaluator rewards benchmark performance first, while token efficiency acts as a continuous ecological pressure against wasteful workflows.

## Key Guarantees

- Claude Code workers are instructed to finish in one uninterrupted run.
- Long-running jobs use generous time windows, heartbeat files, wake-up prompts, and recovery state.
- Every agent has an isolated workspace and can only see its own logs, public feedback, audit feedback, and shared read-only task bundles.
- Every Claude modification must pass an audit gate before evaluation; failed audits can be sent back up to three times.
- All persistent state is stored as JSON or JSONL. No database is required for the MVP.
- The Dashboard can pause, stop, resume, wake jobs, terminate agents, force checkpoints, inspect logs, and browse lineage history.

## Runtime Assumptions

Ubuntu runtime:

```text
/home/hongchang
Claude Code CLI
Local vLLM/Qwen endpoint at http://59.67.225.68:8000
External network proxy at http://127.0.0.1:7890
```

Claude must be launched with:

```bash
claude --dangerously-skip-permissions
```

On first workspace access, choose:

```text
1. Yes, I trust this folder
```

The launcher is designed to handle this initial prompt before sending the task prompt.

## Quick Start on Ubuntu

```bash
cd /home/hongchang/evoAgent_MVP
source scripts/env/claude_local_qwen.sh

python -m venv .venv
source .venv/bin/activate
pip install -e .

evoagent prepare-data --config configs/phase2.yaml
evoagent init --config configs/phase2.yaml
evoagent run --config configs/phase2.yaml

streamlit run dashboard/app.py -- --runs-dir runs
```

## Project Phases

- Phase 0: synthetic smoke task for orchestration, logging, auditing, checkpointing, and dashboard control.
- Phase 2: `matbench_expt_gap`, all five folds.
- Phase 3: multi-task Matbench ecology.

There is no fixed generation limit. The experiment runs until stopped from the Dashboard or CLI.

## Initial Population

The initial population has four root agents:

1. Stable Baseline Agent
2. Fast Repair Agent
3. Token-Aware Agent
4. Aggressive Modeling Agent

They differ in workflow policy, repair policy, token policy, and modeling strategy. They are not hard-coded around a material-feature mutation.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Runbook](docs/RUNBOOK.md)
- [Audit System](docs/AUDIT_SYSTEM.md)
- [Long-Running Jobs](docs/LONG_RUNNING_JOBS.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Project Structure](docs/PROJECT_STRUCTURE.md)
- [Reproducibility Guide](docs/REPRODUCIBILITY.md)
- [Organizational Architecture](docs/ORGANIZATION.md)
