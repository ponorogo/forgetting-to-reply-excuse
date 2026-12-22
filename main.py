#!/usr/bin/env python3
"""Ticked Off for the Dopamine — a one-line excuse for forgetting to reply.

Writes a single standalone sentence (at most 200 characters, and in fact
at most 140 bytes) to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that environment variable is set. Standard library only.
"""

import os
import sys

LINE = (
    "Sorry, I ticked 'reply to you' off my to-do list for the dopamine "
    "and never typed a word, but the checkbox gave me closure."
)


def main() -> int:
    # Validate the entry against the bounty gate before writing it:
    # UTF-8 text of 1 to 200 characters, not only white space, one line.
    if not LINE.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"error: entry is {len(LINE)} characters, limit is 200", file=sys.stderr)
        return 1
    if len(LINE.encode("utf-8")) > 140:
        print(f"error: entry is {len(LINE.encode('utf-8'))} bytes, limit is 140", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
