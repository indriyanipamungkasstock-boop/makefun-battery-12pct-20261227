#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse — make.fun entry.

Writes one original one-line excuse from a phone battery dying at
12 percent to /output/entry.txt.

The joke: the battery is not failing, it is quitting — it has read
the owner's screen time report and is filing for divorce. The 12%
is not a malfunction, it is a deliberate walkout after witnessing
hours of doomscrolling. The last word, "divorce", does the work:
a battery ending a relationship with its owner.
"""

import os

ENTRY = "I saw your screen time report. Twelve percent is me filing for divorce."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
