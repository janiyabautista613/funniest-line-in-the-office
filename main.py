#!/usr/bin/env python3
"""The funniest line in the office — one-sentence office joke.

Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

LINE = "I asked for a raise and my boss said we're a family here, which is when I realised families don't pay overtime either."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
