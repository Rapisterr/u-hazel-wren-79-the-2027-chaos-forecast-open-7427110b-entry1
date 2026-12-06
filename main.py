#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry 1.

Writes one line (at most 140 characters) forecasting how chaotic the
2027 economic crisis will be, to /output/entry.txt. The line is a single
concrete scene: a pre-dawn pawnshop queue, an inventory of what people
are selling to survive, ending on truck keys traded for rent.
"""

import os

LINE = (
    "The pawnshop line starts before sunrise \u2014 three TVs, two wedding "
    "rings, and one guy trading his truck keys for rent."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
