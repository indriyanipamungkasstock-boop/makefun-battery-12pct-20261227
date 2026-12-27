#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes the single entry line to /output/entry.txt.

The joke: the phone's screen time report shows the battery at 12%, and
the speaker treats that number as a relationship ultimatum -- as if the
phone itself were filing for divorce over being drained. The humour comes
from blaming the phone's low battery on the owner's screen addiction and
personifying the battery as a fed-up partner walking out.
The one-liner lands because the reader expects a tech tip and gets a
breakup note instead -- the battery is the one leaving, not the owner.
"""

import os

ENTRY = "I saw your screen time report. Twelve percent is me filing for divorce."
OUTPUT_PATH = "/output/entry.txt"


def format_entry() -> str:
    """Return the entry line with its terminating newline."""
    return ENTRY + "\n"


def write_entry() -> None:
    """Create the output directory and write the entry line."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(format_entry())


if __name__ == "__main__":
    write_entry()
