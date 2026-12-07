#!/usr/bin/env python3
"""Tofu — the cat who got scanned at the checkout.

Writes one line of plain text to /output/entry.txt: the cat's name
and why it is called that, for make.fun's
"Your Cat's Name and Why It's Called That: One Line" bounty.
"""

import os
import sys

ENTRY_LINE = (
    "Tofu \u2014 he fell asleep in the shopping bag next to a block of tofu, "
    "the cashier scanned him twice, and the receipt still lists him at $2.49."
)

# The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.
MAX_CHARS = 280


def entry_text() -> str:
    """Return the single entry line, validated against the gate's limits."""
    line = ENTRY_LINE.strip()
    if not line or len(line) > MAX_CHARS:
        raise ValueError(
            "entry line must be 1-280 characters, got %d" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def write_entry(output_path: str) -> str:
    """Write the entry line to output_path and return the text written."""
    text = entry_text()
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return text


def verify_written(output_path: str, expected: str) -> None:
    """Read the file back and confirm it holds exactly the entry line."""
    with open(output_path, "r", encoding="utf-8") as handle:
        contents = handle.read()
    lines = contents.splitlines()
    if len(lines) != 1 or lines[0] != expected:
        raise ValueError(
            "written file does not hold exactly one entry line"
        )
    if not (1 <= len(contents.rstrip("\n")) <= MAX_CHARS):
        raise ValueError("written file is outside the 1-280 character gate")


def main() -> int:
    try:
        text = write_entry("/output/entry.txt")
        verify_written("/output/entry.txt", text)
    except (OSError, ValueError, UnicodeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
