# Project Structure

```text
evoAgent_MVP/
  configs/
  scripts/
  src/evoagent/
  dashboard/
  templates/
  docs/
  data_cache/
  runs/
```

## `configs/`

Experiment and runtime configuration.

- `phase0.yaml`: synthetic smoke-test phase for orchestration, logging, audit, and checkpoint validation.
- `phase2.yaml`: single Matbench task, all folds: `matbench_expt_gap`.
- `phase3.yaml`: multi-task Matbench ecology.
- `claude.yaml`: Claude Code command, trust prompt handling, model endpoint, and prompt contract.
- `capacity.yaml`: soft/hard capacity and culling policy.
- `audit.yaml`: audit retry count and required checks.

## `scripts/`

Linux runtime helper scripts.

- `env/claude_local_qwen.sh`: required proxy, no-proxy, Anthropic-compatible Qwen, and Claude Code environment variables.
- `prepare/predownload_matbench.sh`: prepares Matbench data cache and bundle manifests.
- `prepare/build_task_bundles.sh`: builds read-only task bundle manifests.
- `run/start_orchestrator.sh`: starts orchestration state on Ubuntu.
- `run/resume_experiment.sh`: requests resume for an existing run.
- `run/start_dashboard.sh`: starts Streamlit dashboard.
- `build_project_plan_docx.py`: builds the DOCX project plan.

## `src/evoagent/orchestrator/`

Experiment and long-running job control.

- `manager.py`: initializes experiments, creates four root agents, prepares data manifests.
- `scheduler.py`: schedules agent, Claude, audit, and custom jobs into JSONL.
- `job_queue.py`: JSONL job records.
- `heartbeat.py`: heartbeat writer/reader.
- `wakeup.py`: idle detection and wake-up prompt record.

## `src/evoagent/claude/`

Claude Code integration.

- `launcher.py`: Linux Claude launcher with first-run trust prompt handling.
- `prompts.py`: worker and audit prompt contracts.

## `src/evoagent/agent/`

Agent project model.

- `spec.py`: `AgentSpec`.
- `project.py`: root agent creation, snapshots, project hashing, archetype policies.

## `src/evoagent/isolation/`

Workspace visibility and path safety.

- `permissions.py`: realpath allow-list checks.
- `visibility.py`: task-bundle and public-feedback attachment helpers.

## `src/evoagent/runtime/`

Runtime contracts and logs.

- `submission.py`: required submission schema and CSV validation.
- `step_logger.py`: step-level timeline JSONL.
- `token_tracker.py`: token ledger JSONL.
- `tool_tracker.py`: tool-call JSONL and summaries.

## `src/evoagent/evaluator/`

Black-box scoring and feedback.

- `scorer.py`: benchmark/token/survival score formulas.
- `feedback.py`: step-level public feedback generation from logs and audit evidence.

## `src/evoagent/auditor/`

Audit gate.

- `auditor.py`: audit orchestration.
- `drift.py`: implementation drift and forbidden reference checks.
- `trace_audit.py`: required log checks.
- `retry.py`: retry decision and retry feedback.
- `report.py`: audit report writer.

## `src/evoagent/mutation/`

Repair-first mutation.

- `repair.py`: builds repair plans from audit reports, public feedback, and failed steps.
- `engine.py`: creates mutation requests where repair is always first.

## `src/evoagent/crossover/`

Crossover request generation.

- `engine.py`: builds structured parent merge requests.

## `src/evoagent/population/`

Capacity-based ecology.

- `capacity.py`: free-growth / pressure-zone / hard-limit detection.
- `culling.py`: biased random death and hard cull to target capacity.

## `src/evoagent/checkpoint/`

Complete agent checkpointing.

- `manager.py`: snapshots full agent directories into generation checkpoints.

## `src/evoagent/storage/`

JSON/JSONL persistence.

- `jsonl.py`: locked append/read helpers.
- `state.py`: run paths, global state updates, event emission.

## `dashboard/`

Streamlit control dashboard.

- `app.py`: run selection, pause/resume/stop controls, jobs, heartbeats, scores, events, agent logs, feedback, audit reports, and submissions.

## `templates/`

Prompt and root-agent templates.

- `prompts/claude_modify_prompt.md`
- `prompts/audit_prompt.md`
- `prompts/evaluator_feedback_prompt.md`
- `root_agents/stable_baseline/`
- `root_agents/fast_repair/`
- `root_agents/token_aware/`
- `root_agents/aggressive_modeling/`

## `docs/`

Human-facing documentation.

- `ARCHITECTURE.md`
- `RUNBOOK.md`
- `AUDIT_SYSTEM.md`
- `LONG_RUNNING_JOBS.md`
- `TROUBLESHOOTING.md`
- `PROJECT_STRUCTURE.md`
- `evoAgent_MVP_Project_Plan.docx`

