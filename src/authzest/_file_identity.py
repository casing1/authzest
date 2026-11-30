"""Comparable ``stat`` identities for host-side change detection.

The first five fields (device, inode, mode, owner and group) identify a
directory entry. The full tuple also changes when a file's link count, size or
timestamps change, so equal tuples mean "no ordinary edit was observed".
"""

from __future__ import annotations

import os


def file_identity(info: os.stat_result) -> tuple[int, ...]:
    """Return the fields compared before and after every guarded file operation."""
    return (
        info.st_dev,
        info.st_ino,
        info.st_mode,
        info.st_uid,
        info.st_gid,
        info.st_nlink,
        info.st_size,
        info.st_mtime_ns,
        info.st_ctime_ns,
    )
