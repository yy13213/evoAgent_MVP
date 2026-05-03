# Troubleshooting

## Where to Look First

For an experiment:

```text
runs/EXP-.../experiment_state.json
runs/EXP-.../events.jsonl
runs/EXP-.../jobs.jsonl
runs/EXP-.../scores.jsonl
```

For one agent:

```text
runs/EXP-.../agents/A-.../workspace/logs/
runs/EXP-.../agents/A-.../workspace/audit/
runs/EXP-.../agents/A-.../workspace/submission/
runs/EXP-.../agents/A-.../workspace/feedback/
```

## Claude Does Not Start

Check:

```text
scripts/env/claude_local_qwen.sh was sourced
ANTHROPIC_BASE_URL points to http://59.67.225.68:8000
NO_PROXY includes 59.67.225.68 and localhost
claude --dangerously-skip-permissions is installed and available
first trust prompt was answered with 1
```

## Job Looks Stalled

Check:

```text
heartbeat.json last_update
latest job log
process PID
stdout/stderr tail
Dashboard heartbeat panel
```

Do not kill on short idle. Use wake-up flow first.

## Audit Rejects Repeatedly

Inspect:

```text
audit/audit_report.json
logs/file_changes.jsonl
logs/timeline.jsonl
submission/submission_manifest.json
```

Common causes:

```text
missing JSON reports
incomplete folds
invalid prediction CSV columns
missing token ledger
implementation drift
forbidden path access
insufficient test evidence
```

## Evaluator Cannot Score

Check:

```text
submission_manifest.json
prediction file paths
prediction CSV columns
row count per fold
task bundle fold order
```

