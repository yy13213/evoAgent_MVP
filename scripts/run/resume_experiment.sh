#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: scripts/run/resume_experiment.sh runs/EXP-..."
  exit 2
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT_DIR"

source scripts/env/claude_local_qwen.sh
python -m evoagent.cli.main resume --run-dir "$1"

