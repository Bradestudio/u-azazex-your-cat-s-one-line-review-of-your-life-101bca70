#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters: the review the entrant's cat
would write about its human's life choices, in the cat's own voice.

Stdlib only, deterministic (the same line on every run), no network,
no reads outside this repository. Run with:

    python3 -P -s main.py

Writes the line to /output/entry.txt (or $OUTPUT_PATH when set).
"""

import os
from pathlib import Path

LINE = (
    "Two stars: works fourteen hours, pays rent on a flat I own, "
    "and dates people who move my chair. "
    "Would not re-adopt. Keeping the sunbeam, though."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
