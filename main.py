#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say - make.fun entry.

Writes the one-line complaint to /output/entry.txt (UTF-8).

The complaint: I ate one sock. One. And now I am the villain
of this household, while the dryer gets thanked for finishing
MY work.
"""

import sys
from pathlib import Path

ENTRY = (
    "I ate one sock. One. And now I am the villain of this "
    "household, while the dryer gets thanked for finishing MY work."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def validate_entry(text):
    """Competition gate: the entry must be 1-280 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 chars, got %d" % len(text))
    # A washer's defense counts the sock, names the villainy, blames the dryer.
    if "one sock" not in text:
        raise ValueError("complaint must count the one sock")
    if "villain" not in text:
        raise ValueError("complaint must name the villain role")
    if "dryer" not in text:
        raise ValueError("complaint must blame the dryer")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
