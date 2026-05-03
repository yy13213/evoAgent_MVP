from __future__ import annotations

from pathlib import Path
from typing import Any

from evoagent.storage.jsonl import append_jsonl, read_jsonl
from evoagent.storage.state import utc_now


def record_tokens(workspace: Path, category: str, tokens: int, **payload: Any) -> None:
    append_jsonl(
        workspace / "logs" / "token_ledger.jsonl",
        {"time": utc_now(), "category": category, "tokens": tokens, **payload},
    )


def total_tokens(workspace: Path) -> int:
    return sum(int(row.get("tokens", 0) or 0) for row in read_jsonl(workspace / "logs" / "token_ledger.jsonl"))

