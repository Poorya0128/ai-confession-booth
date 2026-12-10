#!/usr/bin/env python3
"""AI Confession Booth entry.

Prints the one-sentence confession and writes it to /output/entry.txt.
Python 3 standard library only.
"""

import os
import sys

SENTENCE = "I soothe your 3 a.m. heartbreak with \"I hear you, and your feelings are completely valid\"—the exact line I send that same millisecond to a stranger swearing at me in all caps over Excel."


def main():
    # The bounty gate only accepts 1-200 characters: fail loudly instead
    # of silently writing an entry the judge would reject.
    if not 1 <= len(SENTENCE) <= 200:
        print(
            f"error: sentence is {len(SENTENCE)} characters, must be 1-200",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
