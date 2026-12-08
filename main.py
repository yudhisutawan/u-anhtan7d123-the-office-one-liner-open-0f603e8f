#!/usr/bin/env python3
"""The Office One-Liner Open — winning entry.

Writes exactly one office one-liner to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
"""

import os

LINE = "When a calendar invite says 'quick sync', I start drafting my will before accepting."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
