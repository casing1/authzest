"""One exact typed confirmation in an interactive workflow."""

from __future__ import annotations

from collections.abc import Callable
from typing import Literal

Choice = Literal["approve", "decline", "cancel"]


def read_choice(read: Callable[[str], str], phrase: str) -> Choice:
    """Ask once; only the exact phrase approves, and EOF or Ctrl-C cancels."""
    try:
        answer = read(f"Type '{phrase}' to confirm; Enter declines, 'cancel' cancels: ")
    except (EOFError, KeyboardInterrupt):
        return "cancel"
    if answer == phrase:
        return "approve"
    return "cancel" if answer == "cancel" else "decline"
