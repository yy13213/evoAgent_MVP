from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable

import pexpect

from evoagent.storage.jsonl import append_jsonl


TRUST_PROMPT_MARKERS = [
    "Quick safety check",
    "Yes, I trust this folder",
]


class ClaudeLauncher:
    """Linux-only Claude Code launcher with first-run trust prompt handling.

    This class is intentionally conservative: real runs should use generous
    timeout values and external heartbeat monitoring. The development machine
    should not execute these long jobs.
    """

    def __init__(self, command: str = "claude --dangerously-skip-permissions", trust_answer: str = "1"):
        self.command = command
        self.trust_answer = trust_answer

    def launch_and_send(
        self,
        workspace: Path,
        prompt: str,
        trace_path: Path,
        env: dict[str, str] | None = None,
        startup_timeout_seconds: int = 600,
    ) -> None:
        merged_env = os.environ.copy()
        if env:
            merged_env.update(env)
        child = pexpect.spawn(
            self.command,
            cwd=str(workspace),
            env=merged_env,
            encoding="utf-8",
            timeout=startup_timeout_seconds,
        )
        try:
            index = child.expect([*TRUST_PROMPT_MARKERS, pexpect.TIMEOUT, pexpect.EOF], timeout=startup_timeout_seconds)
            append_jsonl(trace_path, {"event": "claude_startup_expect", "index": index})
            if index in (0, 1):
                child.sendline(self.trust_answer)
                append_jsonl(trace_path, {"event": "claude_trust_answer_sent", "answer": self.trust_answer})
            child.sendline(prompt)
            append_jsonl(trace_path, {"event": "claude_prompt_sent", "prompt_chars": len(prompt)})
        finally:
            # The worker manager owns long-running lifecycle and heartbeat checks.
            append_jsonl(trace_path, {"event": "claude_launcher_returned"})


def build_claude_env() -> dict[str, str]:
    return {
        "HTTP_PROXY": "http://127.0.0.1:7890",
        "HTTPS_PROXY": "http://127.0.0.1:7890",
        "ALL_PROXY": "http://127.0.0.1:7890",
        "http_proxy": "http://127.0.0.1:7890",
        "https_proxy": "http://127.0.0.1:7890",
        "all_proxy": "http://127.0.0.1:7890",
        "NO_PROXY": "localhost,127.0.0.1,::1,59.67.225.68,node01",
        "no_proxy": "localhost,127.0.0.1,::1,59.67.225.68,node01",
        "ANTHROPIC_BASE_URL": "http://59.67.225.68:8000",
        "ANTHROPIC_API_KEY": "dummy",
        "ANTHROPIC_AUTH_TOKEN": "dummy",
        "ANTHROPIC_MODEL": "qwen-local",
        "ANTHROPIC_DEFAULT_OPUS_MODEL": "qwen-local",
        "ANTHROPIC_DEFAULT_SONNET_MODEL": "qwen-local",
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": "qwen-local",
        "ANTHROPIC_CUSTOM_MODEL_OPTION": "qwen-local",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_NAME": "qwen-local",
        "ANTHROPIC_CUSTOM_MODEL_OPTION_DESCRIPTION": "Local Qwen3.6-27B via vLLM",
        "CLAUDE_CODE_MAX_CONTEXT_TOKENS": "262144",
        "CLAUDE_CODE_ATTRIBUTION_HEADER": "0",
    }

