#!/usr/bin/env bash
set -euo pipefail

# External network proxy: GitHub / Hugging Face / pip / npm.
export HTTP_PROXY="http://127.0.0.1:7890"
export HTTPS_PROXY="http://127.0.0.1:7890"
export ALL_PROXY="http://127.0.0.1:7890"

export http_proxy="$HTTP_PROXY"
export https_proxy="$HTTPS_PROXY"
export all_proxy="$ALL_PROXY"

# Internal / localhost / vLLM endpoints should bypass proxy.
export NO_PROXY="localhost,127.0.0.1,::1,59.67.225.68,node01"
export no_proxy="$NO_PROXY"

# Claude Code through local vLLM / Qwen.
export ANTHROPIC_BASE_URL="http://59.67.225.68:8000"
export ANTHROPIC_API_KEY="dummy"
export ANTHROPIC_AUTH_TOKEN="dummy"

export ANTHROPIC_DEFAULT_OPUS_MODEL="qwen-local"
export ANTHROPIC_DEFAULT_SONNET_MODEL="qwen-local"
export ANTHROPIC_DEFAULT_HAIKU_MODEL="qwen-local"
export ANTHROPIC_MODEL="qwen-local"

export ANTHROPIC_CUSTOM_MODEL_OPTION="qwen-local"
export ANTHROPIC_CUSTOM_MODEL_OPTION_NAME="qwen-local"
export ANTHROPIC_CUSTOM_MODEL_OPTION_DESCRIPTION="Local Qwen3.6-27B via vLLM"

export CLAUDE_CODE_MAX_CONTEXT_TOKENS=262144
export CLAUDE_CODE_ATTRIBUTION_HEADER=0

