#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline from crypto's last day to /output/entry.txt.
Original work, standard library only.
"""

import os

HEADLINE = (
    "CRYPTO DIES AT 17: SURVIVED BY NOTHING, MISSED BY NO ONE "
    "\u2014 STILL UP 4% IN AFTER-HOURS TRADING"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
