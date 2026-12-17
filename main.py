#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late; my front door and I were both pushing for a "
    "full minute, and neither of us would admit we were wrong."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
