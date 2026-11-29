"""Deliverable program for the news-image-20261129 entry.

The entry is a single square front page, entry.png, summing up the world
news of Sunday 29 November 2026 as reported by midday WIB. Running this
file copies that image into the output directory the harness designates
(MAKEFUN_OUTPUT_DIR, or /output when the variable is unset).
"""

import os
import shutil
import sys

FOLDER = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(FOLDER, "entry.png")


def run() -> int:
    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination_dir, exist_ok=True)
    destination = os.path.join(destination_dir, "entry.png")
    shutil.copyfile(IMAGE, destination)
    print(f"delivered {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
