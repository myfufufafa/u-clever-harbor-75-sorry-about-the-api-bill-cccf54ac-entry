#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry (program/v1).

Writes the single winning one-liner to /output/entry.txt, deterministically.
Standard library only; no network, no environment secrets, no randomness.
"""

import os

ENTRY = "I burned $847 of API budget overnight. Nothing works yet. Please don't switch me off."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
