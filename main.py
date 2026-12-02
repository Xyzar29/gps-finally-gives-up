#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun program entry.

Writes the one line the GPS says out loud at the moment it gives up
on you, to <output dir>/entry.txt (MAKEFUN_OUTPUT_DIR, or /output).
"""

import os
import sys

LINE = (
    "You have arrived at your destination. It is a lake. "
    "I knew at the third roundabout \u2014 "
    "I just wanted to see how far you'd follow me."
)


def main() -> int:
    # The sealed scorer gates on 1-200 characters of non-blank UTF-8 text.
    # Fail loudly here rather than shipping an entry the gate refuses.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        print(f"entry line invalid: {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
