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
    # The house gate refuses anything outside 1-200 characters, so check
    # the headline against it before writing, rather than trusting it blind.
    text = HEADLINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"headline is {len(text)} characters, gate needs 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
