"""Read-only repository context helpers."""

from __future__ import annotations

from pathlib import Path

MAX_FILE_CHARS = 8000


def read_text_file(path: Path, max_chars: int = MAX_FILE_CHARS) -> str:
    if not path.exists():
        return ""
    text = path.read_text(encoding="utf-8", errors="replace")
    if len(text) > max_chars:
        return text[:max_chars] + "\n\n...[truncated]..."
    return text


def summarize_tree(root: Path, max_depth: int = 3) -> str:
    lines: list[str] = []

    def walk(directory: Path, prefix: str, depth: int) -> None:
        if depth > max_depth:
            return
        try:
            entries = sorted(directory.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
        except PermissionError:
            return
        for entry in entries:
            if entry.name.startswith(".") and entry.name not in {".env.example", ".gitkeep"}:
                continue
            lines.append(f"{prefix}{entry.name}{'/' if entry.is_dir() else ''}")
            if entry.is_dir():
                walk(entry, prefix + "  ", depth + 1)

    walk(root, "", 0)
    return "\n".join(lines) if lines else "(empty)"
