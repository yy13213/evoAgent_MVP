# Long-Running Jobs

## Principle

Long jobs must not use short timeouts. Claude work, audit, Matbench evaluation, and checkpointing can take a long time. The system must prefer heartbeat monitoring, wake-up prompts, and recovery over premature termination.

## Job Types

```text
agent_run
claude_modify
audit
evaluation
crossover
checkpoint
```

Each job writes:

```text
heartbeat.json
logs/<job_type>.jsonl
```

## Heartbeat Policy

Default configuration:

```yaml
heartbeat_interval_seconds: 60
monitor_interval_seconds: 120
idle_soft_minutes: 20
idle_hard_minutes: 90
max_single_job_hours: 12
wakeup_retry_limit: 3
```

## Wake-Up Prompt

If Claude appears idle but the process still exists, send:

```text
Continue working. Do not stop.
Summarize the current state briefly, inspect the latest errors and logs,
then proceed until the assigned task is complete.
Do not ask questions. Do not wait for confirmation.
If the previous attempt is stuck, repair it and continue.
```

## Escalation

```text
normal heartbeat -> continue
soft idle -> send wake-up prompt
hard idle -> mark needs human review or restart from checkpoint
process exited with incomplete outputs -> send to audit/retry flow
repeated wake-up failure -> mark job stalled and preserve all logs
```

## Recovery

Recovery must never delete logs. It should:

```text
read latest heartbeat
read job JSONL
detect completed outputs
skip completed work
requeue incomplete job
append recovery event
```

