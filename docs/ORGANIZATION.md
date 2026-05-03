# Organizational Architecture

This document describes the evoAgent MVP organization as a set of cooperating roles. It is intended for future maintainers and for Claude/Auditor agents that need to understand the system without reading implementation code first.

## 1. Roles

### Orchestrator

Owns experiment flow.

Responsibilities:

```text
initialize experiments
create root agents
schedule jobs
monitor heartbeats
wake stalled Claude sessions
honor Dashboard controls
record global events
trigger checkpoints
```

Does not:

```text
score agents
edit agent code
audit code quality
run hidden benchmark logic inside agent workspaces
```

### Agent

An evolving individual.

Owns:

```text
workspace
logs
submission
feedback
audit feedback
local project files
```

Can see:

```text
own workspace
own logs
public evaluator feedback
audit retry feedback
shared read-only task bundle
```

Cannot see:

```text
private evaluator
hidden labels
other agents
hidden scores
culling internals
```

### Claude Code Worker

The programming intelligence for each agent.

Must:

```text
finish in one uninterrupted run
not ask questions
not wait for confirmation
modify only allowed workspace files
run sufficient tests
write all required JSON and JSONL outputs
```

### Auditor

The implementation-drift defense layer.

Must inspect:

```text
all modifications
all logs
all tool calls
all token records
test outputs
submission format
feedback alignment
forbidden path access
```

Can:

```text
approve
reject_retry
reject_final
```

### Evaluator

The black-box selection environment.

Reads:

```text
submission files
fold predictions
token usage
logs for public feedback generation
```

Writes:

```text
score record
public step-level feedback
```

### Dashboard

The human control surface.

Can:

```text
pause experiment
resume experiment
stop experiment
inspect running jobs
inspect heartbeats
inspect individual agents
inspect logs
inspect audit reports
inspect scores
inspect lineage
request manual operations
```

## 2. Data Ownership

```text
configs/               human-owned experiment configuration
templates/             human-owned initial policies and prompts
data_cache/            shared prepared datasets and task bundles
runs/EXP-.../shared/   public task resources for one experiment
runs/EXP-.../private/  evaluator-private material
runs/EXP-.../agents/   agent-owned workspaces
runs/EXP-.../events    append-only system memory
```

## 3. Control Flow

```text
Dashboard/CLI
  -> Orchestrator
  -> Job Queue
  -> Claude Worker / Agent Runtime / Auditor / Evaluator
  -> JSONL logs
  -> Dashboard
```

## 4. Feedback Flow

```text
Evaluator feedback:
  used by future mutations
  step-level
  benchmark/token oriented

Audit feedback:
  used by immediate Claude retry
  implementation correctness oriented
  max three retries

Claude execution feedback:
  internal repair loop evidence
  stored in logs
  audited before scoring
```

These three feedback types must not be merged.

## 5. Mutation Organization

Every child starts with:

```text
Repair Mutation
```

Then optional additional mutation:

```text
prompt compression
workflow reorganization
tool policy mutation
memory policy mutation
modeling strategy mutation
debugging strategy mutation
crossover
```

No material-feature-specific mutation is part of the general mutation taxonomy.

## 6. Crossover Organization

Crossover is structured rather than file concatenation.

It may inherit:

```text
stronger benchmark strategy
lower-token workflow
successful repair memory
better testing discipline
more reliable logging pattern
```

It must write:

```text
crossover_request.json
crossover_report.json
conflict_resolution_report.json
```

## 7. Logging Organization

All logs are append-only.

Agent logs:

```text
timeline.jsonl
tool_calls.jsonl
token_ledger.jsonl
file_changes.jsonl
claude_modify.jsonl
```

Global logs:

```text
events.jsonl
jobs.jsonl
scores.jsonl
lineage.jsonl
culling_events.jsonl
```

Audit logs:

```text
audit_report.json
audit_trace.jsonl
```

## 8. Failure Ownership

```text
Claude startup failure -> Claude launcher / environment
long idle -> heartbeat monitor / wakeup flow
invalid submission -> auditor first, evaluator second
missing logs -> auditor
low benchmark -> evaluator feedback / mutation
high token waste -> evaluator feedback / token pressure
workspace escape -> auditor / isolation
stale dashboard state -> JSON state reader
```

