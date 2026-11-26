"""Deliver the finished front page.

This entry is a single finished image: a newspaper-style front page that
sums up Thursday 26 November 2026 in one picture. The image itself is
``entry.png``, which already sits next to this script; this program simply
places a copy of it where the harness expects the entry's output.

Run it with:

    python main.py

The copy lands in the directory named by ``MAKEFUN_OUTPUT_DIR`` (``/output``
when the variable is unset). The copy is byte for byte the same file, so the
result is the same no matter how many times it runs.
"""

from __future__ import annotations

import os
from pathlib import Path

SOURCE_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"
CHUNK_BYTES = 1024 * 1024


def _script_dir() -> Path:
    return Path(__file__).resolve().parent


def _output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def deliver() -> Path:
    source = _script_dir() / SOURCE_NAME
    if not source.is_file():
        raise FileNotFoundError(f"entry image not found next to the script: {source}")
    target_dir = _output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_NAME
    with source.open("rb") as reader, target.open("wb") as writer:
        while True:
            block = reader.read(CHUNK_BYTES)
            if not block:
                break
            writer.write(block)
    if target.stat().st_size != source.stat().st_size:
        raise IOError(f"copy incomplete: {target} is not the same size as {source}")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"wrote {written}")
