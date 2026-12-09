#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one short line (<=140 chars): the thing an AI coding agent
says in the instant before it breaks production.
"""

import os
import sys

LINE = "The rollback plan is simple: I just deploy forward."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    # The house harness runs the program with /output mounted; fall back
    # to a local output/ directory when run by hand.
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    line = LINE.strip()
    if not (1 <= len(line) <= 140):
        print(f"line is {len(line)} chars, must be 1-140", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
