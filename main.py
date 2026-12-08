#!/usr/bin/env python3
"""One-Line Memecoin Pitch: PERMYLASTEMAIL.

Rationale: the name IS the joke's setup — everyone who has worked in an
office has typed "per my last email" — and the pitch pays it off in the same
breath ("passive-aggressive by design, and it never forgets"), delivered with
a completely straight face like a real token pitch. No dogs, no moon, no
HODL: the angle is office passive-aggression, which no circulating coin
owns, and the phrase is short and strange enough to repeat the next day.

Writes the entry text to /output/entry.txt.
"""

import os

PITCH = "PERMYLASTEMAIL: the coin for everyone who has ever typed 'per my last email' — passive-aggressive by design, and it never forgets."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)

if __name__ == "__main__":
    main()
