# Reproducibility Guide

This document defines how to reproduce an evoAgent MVP experiment from a fresh Ubuntu runtime.

The project intentionally uses Markdown documentation, JSON, and JSONL rather than DOCX or database-backed state. This keeps the full experiment history inspectable by humans, Claude Code workers, audit agents, and version-control tools.

## 1. Runtime Contract

Real experiments must run on Ubuntu:

```text
workspace: /home/hongchang/evoAgent_MVP
Claude command: claude --dangerously-skip-permissions
local model endpoint: http://59.67.225.68:8000
external proxy: http://127.0.0.1:7890
state format: JSON + JSONL
database: none
```

This development machine should only author code and documentation. Do not use it as evidence that Matbench, Claude Code, or long-running jobs are valid.

## 2. Fresh Setup

```bash
cd /home/hongchang
git clone <repo-url> evoAgent_MVP
cd evoAgent_MVP

source scripts/env/claude_local_qwen.sh

python -m venv .venv
source .venv/bin/activate
pip install -e .
```

The environment script is mandatory. It configures:

```text
HTTP_PROXY / HTTPS_PROXY / ALL_PROXY
NO_PROXY for localhost, node01, and local vLLM
ANTHROPIC_BASE_URL
ANTHROPIC_MODEL
Claude Code max context
```

## 3. Claude First-Run Trust Prompt

The first Claude session in `/home/hongchang` may show:

```text
Quick safety check
1. Yes, I trust this folder
2. No, exit
```

The launcher must answer:

```text
1
```

Only after that should it send the real worker or auditor prompt.

## 4. Data Preparation

Before any agent runs, prepare shared task bundles:

```bash
evoagent prepare-data --config configs/phase2.yaml
```

Expected output layout:

```text
data_cache/
  matbench/
    manifest.json
    task_bundles/
      matbench_expt_gap/
        task_spec.json
        fold_paths.json
```

The actual Ubuntu data materializer should download and prepare Matbench folds once. Agents must receive read-only pointers to prepared task bundles and must not redownload datasets independently.

## 5. Experiment Initialization

```bash
evoagent init --config configs/phase2.yaml
```

This creates:

```text
runs/EXP-YYYYMMDD-HHMMSS/
  experiment_state.json
  population.jsonl
  events.jsonl
  jobs.jsonl
  scores.jsonl
  lineage.jsonl
  agents/
    A-G0000-001/
    A-G0000-002/
    A-G0000-003/
    A-G0000-004/
  shared/
  private/
  checkpoints/
```

Initial agents:

```text
A-G0000-001 Stable Baseline
A-G0000-002 Fast Repair
A-G0000-003 Token-Aware
A-G0000-004 Aggressive Modeling
```

## 6. Start Orchestration

```bash
scripts/run/start_orchestrator.sh configs/phase2.yaml
```

The MVP has no generation limit. It continues until a Dashboard or CLI stop request is written into `experiment_state.json`.

## 7. Start Dashboard

```bash
scripts/run/start_dashboard.sh
```

Dashboard reads only project files:

```text
experiment_state.json
jobs.jsonl
events.jsonl
scores.jsonl
population.jsonl
agents/*/workspace/logs/*.jsonl
agents/*/workspace/audit/*.json
agents/*/workspace/feedback/*.json
agents/*/workspace/submission/*.json
```

## 8. Required Agent Submission

Every evaluated agent must produce:

```text
submission/submission_manifest.json
submission/run_report.json
submission/token_usage.json
submission/tool_usage.json
submission/predictions/<task>/fold_<k>_predictions.csv
```

Prediction CSV:

```csv
sample_id,prediction
0,1.23
1,0.98
```

Rules:

```text
sample_id must match task-bundle order
prediction must be numeric
all required folds must be present
true labels must not be included
```

## 9. Required Logs

Every agent must write:

```text
logs/timeline.jsonl
logs/tool_calls.jsonl
logs/token_ledger.jsonl
logs/file_changes.jsonl
```

Claude modification jobs additionally write:

```text
logs/claude_modify.jsonl
```

Audit jobs additionally write:

```text
audit/audit_report.json
audit/audit_trace.jsonl
```

## 10. Audit and Retry

After Claude modifies an agent:

```text
attempt 1 -> audit
if rejected_retry -> Claude receives audit feedback and modifies again
attempt 2 -> audit
if rejected_retry -> Claude modifies again
attempt 3 -> audit
if still rejected -> rejected_final
```

The auditor must check:

```text
implementation drift
forbidden path access
missing logs
missing token ledger
missing tool-call records
invalid submission schema
missing folds
result inconsistency
feedback misalignment
insufficient test evidence
```

## 11. Long Job Reproducibility

Long jobs must never depend on short timeouts. Each job writes:

```text
heartbeat.json
logs/<job_type>.jsonl
```

Default monitoring:

```text
heartbeat every 60 seconds
monitor every 120 seconds
soft idle after 20 minutes
hard idle after 90 minutes
single job max review window: 12 hours
wakeup retries: 3
```

If a job is soft-idle, send the wake-up prompt from `docs/LONG_RUNNING_JOBS.md`.

## 12. Capacity Reproduction

Initial experiment:

```text
soft_capacity = 32
hard_capacity = 48
target_after_cull = 24
```

Culling rule:

```text
N <= 32: no culling
32 < N <= 48: biased random death
N > 48: force cull to 24
```

The system must not use tournament selection or explicit diversity preservation for this MVP.

## 13. Scoring Reproduction

```text
survival_score = 0.90 * benchmark_score + 0.10 * token_efficiency_score
```

Token efficiency:

```text
token_efficiency_score = reference_tokens / (reference_tokens + used_tokens)
```

Phase 2 reference:

```text
reference_tokens = 50000
```

## 14. Recovery Procedure

When recovering a run:

1. Read `experiment_state.json`.
2. Read latest `events.jsonl` and `jobs.jsonl`.
3. For each running job, inspect `heartbeat.json`.
4. If outputs are complete, mark completed and do not rerun.
5. If outputs are incomplete and process is dead, requeue from the last checkpoint.
6. If process is alive but soft-idle, send wake-up prompt.
7. If process is hard-idle, preserve logs and mark for restart or human review.
8. Never delete JSONL history.

## 15. Minimum Reproducibility Checklist

An experiment is reproducible if it preserves:

```text
config used
four initial root agents
task bundle manifest
all agent workspaces
all public feedback
all audit reports
all submissions
all logs
all score records
all lineage records
all checkpoint manifests
```

