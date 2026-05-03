#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT_DIR"

source scripts/env/claude_local_qwen.sh
streamlit run dashboard/app.py -- --runs-dir runs

