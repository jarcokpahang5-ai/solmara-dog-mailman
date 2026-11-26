#!/usr/bin/env python3
"""The Dog Reviews the Mailman — one-line entry.

A dog's review of the mailman, written to /output/entry.txt.
Pure Python 3 standard library, deterministic, no network.
"""

import os

ENTRY = "Five stars: he comes every day, smells of every dog in the neighborhood, and still has the nerve to leave without giving me a single treat."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
