#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line battery excuse to /output/entry.txt and print it."""

import os
import sys

ENTRY = "12% was my emergency fund; you blew it on max brightness and a video you never even watched."


def write_entry():
    if not ENTRY or len(ENTRY) > 140 or "\n" in ENTRY:
        raise ValueError("entry must be one non-empty line of at most 140 characters")
    primary_dir = os.sep + "output"
    fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    last_error = None
    for directory in (primary_dir, fallback_dir):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(ENTRY)
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    write_entry()
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
