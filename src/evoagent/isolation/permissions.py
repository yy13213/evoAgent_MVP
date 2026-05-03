from __future__ import annotations

from pathlib import Path


class WorkspaceEscapeError(RuntimeError):
    pass


def assert_path_allowed(path: Path, allowed_roots: list[Path]) -> None:
    resolved = path.resolve()
    roots = [root.resolve() for root in allowed_roots]
    if not any(resolved == root or root in resolved.parents for root in roots):
        raise WorkspaceEscapeError(f"Path is outside allowed roots: {resolved}")


def is_path_allowed(path: Path, allowed_roots: list[Path]) -> bool:
    try:
        assert_path_allowed(path, allowed_roots)
        return True
    except WorkspaceEscapeError:
        return False

