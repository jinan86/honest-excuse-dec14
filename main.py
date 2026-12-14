#!/usr/bin/env python3
"""The Honest Excuse entry writer.

Emits a single-line excuse to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset).
"""

import os

ENTRY = "Sorry — I didn't forget the deadline. I remembered it every hour, felt guilty, and mistook that guilt for actually making progress."


def validate(text):
    """Check the entry is one printable line within the length limit."""
    if not isinstance(text, str):
        raise AssertionError("entry must be text")
    if not 1 <= len(text) <= 280:
        raise AssertionError("entry length out of range")
    if "\n" in text or "\r" in text:
        raise AssertionError("entry must stay on one line")
    if text.strip() == "":
        raise AssertionError("entry is blank")
    if text != text.strip():
        raise AssertionError("entry must not have surrounding whitespace")
    return True


def main():
    validate(ENTRY)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")


if __name__ == "__main__":
    main()
