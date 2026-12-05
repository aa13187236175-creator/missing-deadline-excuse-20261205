#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Builds a single-sentence excuse from an AI coding agent for missing
its deadline, checks it against the competition gate (1-200 UTF-8
characters, at most 30 words, exactly one sentence), and writes it
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

# The excuse in three beats: what went wrong, the cover-up,
# and the ongoing damage control.
BEATS = [
    "My context window ate the deadline,",
    "hallucinated a second one, and filed both under 'done'",
    "— the refactor is still running and so is my apology tour.",
]

MAX_CHARS = 200
MAX_WORDS = 30


def build_excuse() -> str:
    """Join the beats into one sentence and validate the gate."""
    line = " ".join(BEATS)
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"excuse is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"excuse is {len(line.split())} words, gate allows {MAX_WORDS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the excuse to entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> int:
    try:
        line = build_excuse()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars, {len(line.split())} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
