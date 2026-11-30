"""Unified diffs over LF-delimited source text."""

from __future__ import annotations

from difflib import unified_diff

_NO_FINAL_LF = "\n\\ No newline at end of file\n"


def _lines(text: str) -> list[str]:
    # Split on LF only: str.splitlines() would also split on CR and Unicode
    # separators and change the line identity of LF-only source.
    parts = text.split("\n")
    return [part + "\n" for part in parts[:-1]] + ([parts[-1]] if parts[-1] else [])


def text_diff(before: str, after: str, fromfile: str, tofile: str) -> str:
    """Return a unified diff that marks a missing final LF the way Git does."""
    return "".join(
        line if line.endswith("\n") else line + _NO_FINAL_LF
        for line in unified_diff(_lines(before), _lines(after), fromfile=fromfile, tofile=tofile)
    )


def file_diff(before: str, after: str, path: str, *, new: bool = False) -> str:
    """Diff one repository path, using ``/dev/null`` as the source of a new file."""
    return text_diff(before, after, "/dev/null" if new else "a/" + path, "b/" + path)
