#!/usr/bin/env python3
"""Entry for 'The Funniest Excuse for Skipping a Meeting' (make.fun).

Writes a single-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
Pure stdlib, no network, no secrets.
"""

import os

ENTRY = "My Wi-Fi died the exact second it was my turn to present \u2014 three meetings in a row, like it was dodging the meeting for me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
