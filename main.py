#!/usr/bin/env python3
"""Write the fridge's worst advice to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-280 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The advice is the fridge speaking for itself: the smell is character,
eat the oldest container first, a flickering light is applause, and
seven years of keeping things cold without a single thank you. First
person, deadpan, concrete numbers, dry twist at the end.
"""

import os

# One line, in the fridge's voice: seven years of cold, zero thanks.
ADVICE = (
    "That smell is the leftovers developing character. "
    "Eat the oldest container first, and if the light flickers when you "
    "open the door, that is me applauding your bravery. "
    "I have kept things cold since 2019 and I have never once been thanked."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 280


def main() -> None:
    size = len(ADVICE)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-280")
    # 238 characters: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ADVICE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ADVICE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
