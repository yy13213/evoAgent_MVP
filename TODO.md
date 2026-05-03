# TODO

This checklist tracks the next Linux-side implementation and validation work for evoAgent MVP.

## 0. Linux Runtime Setup

- [ ] Copy or clone this repository to `/home/hongchang/evoAgent_MVP`.
- [ ] Run `source scripts/env/claude_local_qwen.sh`.
- [ ] Create and activate Python environment.
- [ ] Run `pip install -e .`.
- [ ] Verify `ANTHROPIC_BASE_URL=http://59.67.225.68:8000`.
- [ ] Verify `ANTHROPIC_MODEL=qwen-local`.
- [ ] Verify `NO_PROXY` includes `localhost`, `127.0.0.1`, `59.67.225.68`, and `node01`.
- [ ] Start `claude --dangerously-skip-permissions` once manually.
- [ ] If Claude shows the workspace trust prompt, choose `1. Yes, I trust this folder`.

## 1. Phase 0 Smoke Flow

- [ ] Run `evoagent prepare-data --config configs/phase0.yaml`.
- [ ] Run `evoagent init --config configs/phase0.yaml`.
- [ ] Confirm `runs/EXP-*/experiment_state.json` exists.
- [ ] Confirm `runs/EXP-*/population.jsonl` contains 4 root agents.
- [ ] Confirm the four initial agents exist:
  - [ ] Stable Baseline Agent
  - [ ] Fast Repair Agent
  - [ ] Token-Aware Agent
  - [ ] Aggressive Modeling Agent
- [ ] Start Dashboard with `streamlit run dashboard/app.py -- --runs-dir runs`.
- [ ] Confirm Dashboard can read experiment state, population, events, and agent manifests.
- [ ] Confirm Dashboard Pause / Resume / Stop controls update `experiment_state.json`.

## 2. Worker Pool Skeleton

- [ ] Add `src/evoagent/workers/worker_pool.py`.
- [ ] Add job status model: `pending`, `running`, `completed`, `failed`, `stalled`, `retry_requested`.
- [ ] Implement JSONL job discovery from `runs/EXP-*/jobs.jsonl`.
- [ ] Implement per-job heartbeat creation.
- [ ] Implement per-job log writing.
- [ ] Ensure global JSONL writes use locking or a single writer queue.
- [ ] Ensure completed jobs are not rerun after resume.

## 3. Fake Worker End-to-End Test

- [ ] Add a fake worker that does not call Claude or Matbench.
- [ ] Fake worker writes `heartbeat.json`.
- [ ] Fake worker writes `logs/timeline.jsonl`.
- [ ] Fake worker writes `logs/tool_calls.jsonl`.
- [ ] Fake worker writes `logs/token_ledger.jsonl`.
- [ ] Fake worker writes `logs/file_changes.jsonl`.
- [ ] Fake worker writes required submission files:
  - [ ] `submission/submission_manifest.json`
  - [ ] `submission/run_report.json`
  - [ ] `submission/token_usage.json`
  - [ ] `submission/tool_usage.json`
- [ ] Run auditor against fake output.
- [ ] Confirm auditor can approve a valid fake agent.
- [ ] Confirm Dashboard displays fake job heartbeat, logs, audit, and submission.

## 4. Claude Modify Worker

- [ ] Add `src/evoagent/workers/claude_modify_worker.py`.
- [ ] Launch Claude with `claude --dangerously-skip-permissions`.
- [ ] Inject environment from `scripts/env/claude_local_qwen.sh`.
- [ ] Detect first-run workspace trust prompt.
- [ ] Send answer `1` when required.
- [ ] Send the no-interruption worker prompt.
- [ ] Require Claude to write all required JSON and JSONL files.
- [ ] Capture Claude input/output in `logs/claude_modify.jsonl`.
- [ ] Capture file changes in `logs/file_changes.jsonl`.
- [ ] Confirm Claude modifies only files inside the agent workspace.
- [ ] Test on one Phase 0 agent before running multiple agents.

## 5. Audit Worker

- [ ] Add `src/evoagent/workers/audit_worker.py`.
- [ ] Use existing `AgentAuditor` for structural checks.
- [ ] Add audit trace output to `audit/audit_trace.jsonl`.
- [ ] Check implementation drift.
- [ ] Check forbidden path access.
- [ ] Check required log completeness.
- [ ] Check token ledger completeness.
- [ ] Check tool-call completeness.
- [ ] Check submission schema.
- [ ] Check fold completeness.
- [ ] Check test evidence.
- [ ] If rejected, write retry feedback for Claude.
- [ ] Enforce max 3 audit attempts.

## 6. Long-Running Job Monitor

- [ ] Add `src/evoagent/workers/heartbeat_monitor.py`.
- [ ] Read all active `heartbeat.json` files.
- [ ] Treat short idle as normal, not failure.
- [ ] Soft idle threshold: 20 minutes.
- [ ] Hard idle threshold: 90 minutes.
- [ ] On soft idle, send wake-up prompt to Claude.
- [ ] Record wake-up event in JSONL.
- [ ] Retry wake-up at most 3 times.
- [ ] On hard idle, mark job `stalled` and preserve all logs.
- [ ] Support manual wake-up from Dashboard.

## 7. Matbench Data Materializer

- [ ] Add `src/evoagent/datasets/matbench_materializer.py`.
- [ ] Download Matbench data once on Ubuntu.
- [ ] Materialize `matbench_expt_gap` folds 0-4.
- [ ] Save train/test files under `data_cache/matbench/folds/`.
- [ ] Save task bundle under `data_cache/matbench/task_bundles/matbench_expt_gap/`.
- [ ] Ensure agent workspaces receive read-only task bundle pointers.
- [ ] Ensure agents do not redownload data.
- [ ] Ensure agents cannot write to global data cache.

## 8. Evaluation Worker

- [ ] Add `src/evoagent/workers/evaluation_worker.py`.
- [ ] Read agent `submission/submission_manifest.json`.
- [ ] Validate prediction CSV columns: `sample_id,prediction`.
- [ ] Validate prediction row count for each fold.
- [ ] Align predictions with Matbench fold labels.
- [ ] Compute fold-level MAE.
- [ ] Compute aggregate benchmark score.
- [ ] Read token usage.
- [ ] Compute `token_efficiency_score`.
- [ ] Compute `survival_score = 0.90 * benchmark_score + 0.10 * token_efficiency_score`.
- [ ] Append result to `scores.jsonl`.
- [ ] Generate `feedback/public_feedback.json`.

## 9. Reproduction and Mutation

- [ ] Add repair-first child generation.
- [ ] Ensure every child receives a `repair_plan.json`.
- [ ] Add additional mutation requests:
  - [ ] prompt compression
  - [ ] workflow reorganization
  - [ ] tool policy mutation
  - [ ] memory policy mutation
  - [ ] modeling strategy mutation
  - [ ] debugging strategy mutation
- [ ] Add crossover child generation.
- [ ] Write `crossover_request.json`.
- [ ] Require `crossover_report.json`.
- [ ] Require `conflict_resolution_report.json`.
- [ ] Record parent-child links in `lineage.jsonl`.

## 10. Capacity and Culling

- [ ] Keep all agents while `N <= 32`.
- [ ] Apply biased random death when `32 < N <= 48`.
- [ ] Force cull to 24 when `N > 48`.
- [ ] Do not use tournament selection.
- [ ] Do not use explicit diversity preservation.
- [ ] Write every culling event to `culling_events.jsonl`.
- [ ] Preserve culled agent workspace and logs.

## 11. Dashboard Enhancements

- [ ] Add manual wake-up control for a selected job.
- [ ] Add manual terminate control for a selected job.
- [ ] Add manual cull / keep control for a selected agent.
- [ ] Add lineage graph view.
- [ ] Add culling history view.
- [ ] Add token usage breakdown view.
- [ ] Add Claude session trace viewer.
- [ ] Add audit retry timeline view.
- [ ] Add file-change diff viewer.

## 12. Phase 2 Real Run Gate

- [ ] Complete Phase 0 fake worker flow.
- [ ] Complete one-agent Claude modify flow.
- [ ] Complete one-agent audit retry flow.
- [ ] Complete Matbench data materialization.
- [ ] Complete one-agent evaluation on `matbench_expt_gap` folds 0-4.
- [ ] Confirm Dashboard can inspect all logs and reports.
- [ ] Then run all 4 root agents on Phase 2.

## 13. Minimum Success Criteria

- [ ] Four root agents can be initialized.
- [ ] Long jobs are not killed by short timeouts.
- [ ] Heartbeat and wake-up flow works.
- [ ] Claude can complete a workspace task without asking questions.
- [ ] Auditor can approve and reject with retry feedback.
- [ ] Evaluator writes valid score records.
- [ ] Dashboard can pause, resume, stop, inspect logs, and inspect audit reports.
- [ ] Checkpoints preserve complete agent workspaces and logs.
- [ ] No database is required.

