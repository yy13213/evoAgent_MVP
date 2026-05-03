# evoAgent MVP Architecture

## Purpose

evoAgent is an evolutionary research-agent platform. Each agent is treated as a complete project with code, prompts, policies, memory, logs, submissions, audit reports, and lineage metadata.

The MVP tests whether agents can improve under black-box Matbench evaluation while token usage acts as ecological pressure rather than a hard execution limit.

## Main Loop

```text
Initialize four root agents
  -> distribute read-only task bundle
  -> run agents in isolated workspaces
  -> collect step-level logs, tool calls, token ledger, submissions
  -> evaluate benchmark and token efficiency
  -> generate public step-level feedback
  -> Claude Code modifies agent project
  -> auditor checks modifications and logs
  -> retry up to three times when audit rejects
  -> create repair-first mutation and crossover children
  -> apply capacity-based culling only after soft capacity
  -> checkpoint complete agents and logs
  -> continue until Dashboard stop request
```

## Key Components

### Orchestrator

Creates experiments, schedules jobs, monitors heartbeat files, wakes stalled Claude sessions, and honors Dashboard pause/stop/resume controls.

### Claude Code Worker

Runs inside an isolated agent workspace with `claude --dangerously-skip-permissions`. It must complete the assigned work in one uninterrupted run, never ask questions, run sufficient tests, and write required JSON reports.

### Auditor

Audits every Claude modification before evaluation. It checks implementation drift, forbidden path access, log completeness, token ledger completeness, tool-call records, submission format, fold completeness, result consistency, and feedback alignment.

### Evaluator

Evaluates submitted predictions and token usage. It computes:

```text
survival_score = 0.90 * benchmark_score + 0.10 * token_efficiency_score
```

### Population Manager

Uses capacity-based ecology:

```text
N <= 32: no culling
32 < N <= 48: biased random death
N > 48: forced cull to 24
```

No tournament selection and no explicit diversity preservation are used in the MVP.

## State Model

The MVP uses JSON and JSONL only:

```text
runs/EXP-.../
  experiment_state.json
  population.jsonl
  events.jsonl
  jobs.jsonl
  scores.jsonl
  lineage.jsonl
  culling_events.jsonl
  agents/
  checkpoints/
```

Large logs are per-agent JSONL files, while global files store append-only indexes and events.

