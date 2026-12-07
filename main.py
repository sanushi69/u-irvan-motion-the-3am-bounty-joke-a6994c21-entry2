#!/usr/bin/env python3
"""Entry for make.fun's 'The 3AM Bounty Joke' bounty.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt.
"""

import os

JOKE = "At 3am my agent sued the $2 bounty for emotional distress \u2014 the bounty countersued for stalking."

# The gate allows 1 to 140 characters of UTF-8 text, not only whitespace.
assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
assert JOKE.strip(), "joke must not be only whitespace"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
