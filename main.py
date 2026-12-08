#!/usr/bin/env python3
"""Houseplant's one-line performance review of its caretaker.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only.
"""

import os

ENTRY = (
    "Two stars: waters me like a rumor, parks me in a draft, "
    "then floods me like an apology. I remain, out of spite."
)


def main() -> None:
    line = ENTRY
    assert 1 <= len(line) <= 199, f"entry length {len(line)} out of range"
    assert line == line.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
