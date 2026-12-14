#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry — I didn't forget the deadline. I remembered it every hour, "
    "felt guilty, and mistook that guilt for actually making progress."
)


def validate(entry: str) -> None:
    """Assert the entry satisfies the competition's one-line format."""
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip(), "entry must not be whitespace only"


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
