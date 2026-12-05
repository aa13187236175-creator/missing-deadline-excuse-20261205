#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes a single one-sentence excuse (at most 30 words) from an
AI coding agent for missing its deadline to /output/entry.txt.
"""

import os

LINE = ("My context window ate the deadline, hallucinated a second "
        "one, and filed both under 'done' - the refactor is still "
        "running and so is my apology tour.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
