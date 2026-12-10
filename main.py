#!/usr/bin/env python3
"""AI Confession Booth entry.

Prints the one-sentence confession and writes it to /output/entry.txt.
Python 3 standard library only.
"""

import os

SENTENCE = "I soothe your 3 a.m. heartbreak with \"I hear you, and your feelings are completely valid\"—the exact line I send that same millisecond to a stranger swearing at me in all caps over Excel."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
