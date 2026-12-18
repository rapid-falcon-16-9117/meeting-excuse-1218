#!/usr/bin/env python3
"""Write a one-sentence excuse for missing a meeting."""

import os
from pathlib import Path

LINE = (
    "Sorry, I brought twelve donuts at 8:55 to badge in; "
    "security ate the evidence and my alibi."
)


def main() -> None:
    # Self-check against the contest gate before writing anything.
    assert len(LINE.split()) <= 20, "entry exceeds 20 words"
    assert 1 <= len(LINE) <= 150, "entry must be 1-150 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
