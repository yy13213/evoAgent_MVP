# evoAgent MVP Runbook

## Runtime Host

Run real experiments on Ubuntu:

```text
/home/hongchang
Claude Code CLI
Local vLLM/Qwen endpoint: http://59.67.225.68:8000
Proxy: http://127.0.0.1:7890
```

This repository can be authored elsewhere, but long-running Claude jobs and Matbench evaluation should run on Ubuntu.

## Environment

```bash
source scripts/env/claude_local_qwen.sh
```

This sets proxy variables, `NO_PROXY`, Anthropic-compatible local Qwen variables, and Claude Code context limits.

## First Claude Launch

Claude must be started as:

```bash
claude --dangerously-skip-permissions
```

On first workspace access, select:

```text
1. Yes, I trust this folder
```

The launcher is designed to detect this prompt and send `1` before the task prompt.

## Prepare Data

```bash
evoagent prepare-data --config configs/phase2.yaml
```

This creates Matbench task-bundle manifests and cache layout. The Ubuntu runtime should materialize real fold data before agent execution so agents do not redownload data independently.

## Initialize Experiment

```bash
evoagent init --config configs/phase2.yaml
```

This creates four root agents:

```text
Stable Baseline
Fast Repair
Token-Aware
Aggressive Modeling
```

## Start Orchestrator

```bash
scripts/run/start_orchestrator.sh configs/phase2.yaml
```

The MVP has no generation limit. Stop or pause it from the Dashboard.

## Start Dashboard

```bash
scripts/run/start_dashboard.sh
```

Dashboard controls:

```text
Pause
Resume
Stop
Agent inspection
Log inspection
Audit report inspection
Score history
Heartbeat monitoring
```

## Required Agent Submission

Each agent must submit:

```text
submission/submission_manifest.json
submission/run_report.json
submission/token_usage.json
submission/tool_usage.json
submission/predictions/<task>/fold_<k>_predictions.csv
```

Prediction CSV format:

```csv
sample_id,prediction
0,1.23
1,0.98
```

