#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes the final boss name to /output/entry.txt and prints it.
Stdlib only; no network, no files read.
"""

import os
import sys

BOSS_NAME = "The Drowned Lighthouse"


def _check_name(name):
    words = name.split()
    if not 1 <= len(words) <= 3:
        raise SystemExit("boss name must be 1-3 words, got %d" % len(words))
    if not 1 <= len(name) <= 60:
        raise SystemExit("boss name must be 1-60 characters, got %d" % len(name))


def main():
    _check_name(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)
    print(BOSS_NAME)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
