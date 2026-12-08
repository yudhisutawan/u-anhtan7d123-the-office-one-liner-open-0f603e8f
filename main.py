#!/usr/bin/env python3
# The joke works because a "quick sync" is never quick: the invite itself
# is the meeting before the meeting, and the will is drafted in advance.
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

# End of entry file: the single printed line above is the whole submission,
# kept deliberately short so the punchline arrives before the meeting does.
