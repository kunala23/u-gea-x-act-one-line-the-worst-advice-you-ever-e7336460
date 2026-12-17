"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line (at most 140 characters) to
/output/entry.txt, as the competition gate requires.
"""

import os

LINE = (
    "\"Wing it, sincerity beats preparation,\" my best man said; "
    "I thanked my ex by name in my wedding speech."
)

OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the one-line entry, validated against the gate rules."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters, over the 140 limit")
    return text


def main() -> None:
    text = entry_text()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
