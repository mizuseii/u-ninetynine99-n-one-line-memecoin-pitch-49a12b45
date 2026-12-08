#!/usr/bin/env python3
"""One-Line Memecoin Pitch: PERMYLASTEMAIL.

Writes the entry text to /output/entry.txt.
"""

import os

ENTRY = "PERMYLASTEMAIL: the coin for everyone who has ever typed 'per my last email' — passive-aggressive by design, and it never forgets."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
