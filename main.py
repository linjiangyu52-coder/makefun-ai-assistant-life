#!/usr/bin/env python3
"""One funny line about daily life with an AI assistant.

The joke: the assistant is so eager to be useful that even
sleep-talking gets transcribed, summarised and turned into work.
"""

import os

LINE = (
    "My assistant turned my 3:12 a.m. sleep-talking into action items, "
    "so I owe my dream-boss a Q3 report Friday — a meeting I slept through."
)

MAX_CHARS = 140


def entry_text() -> str:
    """Return the one-line entry, checked against the cap."""
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} characters"
    return text


def main() -> None:
    text = entry_text()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        # Local runs may not be able to write to /output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
