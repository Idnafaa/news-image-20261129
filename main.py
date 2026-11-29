"""Deliver the finished news-image entry to the grader's output folder.

This entry is a single static picture, ``entry.png``, that sums up the
day's news in one frame.  There is nothing to render at run time: the
artwork is already final, so this program's only job is to place an
exact copy of that picture where the grader expects to find it.

The copy is done as raw bytes so the delivered file matches the
original bit for bit, and running the program again simply produces
the same file once more.
"""

import os
import sys
from pathlib import Path


def source_dir() -> Path:
    """Return the folder that holds ``entry.png``.

    The grader runs this file as ``/bot/main.py``, so the script's own
    folder works there; ``MAKEFUN_BOT_DIR`` wins when it is set.
    """
    override = os.environ.get("MAKEFUN_BOT_DIR")
    if override:
        return Path(override)
    return Path(__file__).resolve().parent


def output_dir() -> Path:
    """Return the folder the copy should be written into."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main() -> int:
    source = source_dir() / "entry.png"
    if not source.is_file():
        print(f"error: entry image not found at {source}", file=sys.stderr)
        return 1

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"

    # Raw byte copy: no decoding or re-encoding, so the output is
    # guaranteed to be identical to the artwork stored in the repo.
    try:
        data = source.read_bytes()
    except OSError as exc:
        print(f"error: could not read {source}: {exc}", file=sys.stderr)
        return 1
    if not data:
        print(f"error: entry image at {source} is empty", file=sys.stderr)
        return 1
    try:
        target.write_bytes(data)
    except OSError as exc:
        print(f"error: could not write {target}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
