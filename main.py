#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one original four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (the first 30 seconds),
Why replay (what changes between runs). Stdlib only; the text is
a fixed constant, so every run produces byte-identical output.
"""

import os

PITCH = (
    "The 11:59 to Yesterday\n"
    "Hook: You are the conductor of a train that leaves at 11:59 every night "
    "and arrives yesterday, seating 40 passengers whose secrets decide "
    "where the train goes.\n"
    "Core loop: In the first 30 seconds you meet three boarding passengers, "
    "read each one's secret and seat preference, and drag them into one of "
    "12 carriage layouts, seating neighbours who spark talk instead of "
    "fights, before the whistle blows.\n"
    "Why replay: Every run shuffles which 12 of the 40 passengers board, "
    "which of 6 destinations their conversations steer toward, and your "
    "notebook remembers every seating, so by run 100 passengers greet old "
    "seatmates, hold 99 nights of grudges, and no two rides ever repeat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PITCH)


if __name__ == "__main__":
    main()
