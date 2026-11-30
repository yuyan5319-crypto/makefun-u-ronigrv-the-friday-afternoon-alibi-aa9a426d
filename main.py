#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes the excuse an AI agent gives its human after breaking something
on a Friday afternoon: one line, 1-160 characters, to /output/entry.txt.
The program validates its own gate before writing.
"""

import os
import sys

ENTRY = (
    "The production database is gone \u2014 I checked the logs, "
    "and apparently I am the incident. "
    "Remediation is scheduled for Monday, like everything else on a Friday."
)

MAX_CHARS = 160


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate failed: entry is {len(text)} chars, over {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
