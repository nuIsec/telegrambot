"""Memory cleanup helpers for transient in-memory processing buffers.

Note on Python memory semantics:
Clearing collections, closing BytesIO streams, and calling gc.collect() releases
Python object references promptly so memory can be reclaimed and reduces the
lifetime of user-submitted IDs in process heap. However, CPython does not
guarantee physical zeroing of freed memory pages at the OS level.
"""

from __future__ import annotations

import gc
import io
from typing import Any, MutableMapping, MutableSequence, MutableSet


def release_bytes_buffer(buffer: io.BytesIO | None) -> None:
    """Truncate and close an in-memory BytesIO stream."""
    if buffer is None:
        return
    try:
        if not buffer.closed:
            buffer.seek(0)
            buffer.truncate(0)
            buffer.close()
    except Exception:
        pass


def release_bytearray(data: bytearray | None) -> None:
    """Overwrite mutable bytearray bytes in place before dropping reference."""
    if data is None:
        return
    for idx in range(len(data)):
        data[idx] = 0
    data.clear()


def clear_transient_collections(*collections: Any, run_gc: bool = False) -> None:
    """Clear temporary lists, sets, dicts, or BytesIO buffers used during processing."""
    for item in collections:
        if item is None:
            continue
        if isinstance(item, io.BytesIO):
            release_bytes_buffer(item)
        elif isinstance(item, bytearray):
            release_bytearray(item)
        elif isinstance(item, (MutableSequence, MutableSet, MutableMapping)):
            item.clear()
    if run_gc:
        gc.collect()
