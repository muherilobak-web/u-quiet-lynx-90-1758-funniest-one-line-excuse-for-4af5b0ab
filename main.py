#!/usr/bin/env python3
"""Funniest one-line excuse for being late — a make.fun entry.

Writes a single one-line excuse to entry.txt in the directory given by
the MAKEFUN_OUTPUT_DIR environment variable (or the current directory
when that variable is not set). Deterministic, offline, no network.
"""

import os
import sys

EXCUSE = "My GPS sent me to a lake, and I was too polite to argue with it."


def main() -> int:
    if not EXCUSE or len(EXCUSE) > 200 or "\n" in EXCUSE:
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
