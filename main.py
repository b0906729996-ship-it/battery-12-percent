#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line battery excuse to /output/entry.txt and print it."""

import os
import sys

ENTRY = "12% was my emergency fund; you blew it on max brightness and a video you never even watched."


def write_entry():
    primary = os.path.join(os.sep + "output", "entry.txt")
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        return primary
    except OSError:
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        fallback = os.path.join(fallback_dir, "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        return fallback


def main():
    write_entry()
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
