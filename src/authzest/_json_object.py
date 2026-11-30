"""Strict JSON object hook shared by host-side readers."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

Pairs = list[tuple[str, Any]]


def unique_keys(error: Callable[[], BaseException]) -> Callable[[Pairs], dict[str, Any]]:
    """Return a ``json`` ``object_pairs_hook`` that raises ``error()`` on a repeated key.

    Python's default hook keeps the last duplicate silently; every reader of
    untrusted JSON here refuses the whole document instead.
    """

    def pairs(items: Pairs) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in items:
            if key in result:
                raise error()
            result[key] = value
        return result

    return pairs
