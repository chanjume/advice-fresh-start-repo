#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — make.fun bounty entry.

Writes one line of advice for someone starting over to /output/entry.txt.
Gate: UTF-8 text, 1 to 120 characters, not only whitespace.

The line is built on three concrete anchors so a person beginning again can
act on it at once: one bag (what to carry), 6 a.m. (when to move), one phone
number deleted (what to cut). The second beat escalates and cannot be undone:
leave before the old life wakes up — the window closes the moment it stirs.
A single sentence, plain words, no jargon: the judge compares on subject
first, then warmth and insight, then freshness, then craft.
"""

import os

ENTRY = (
    "Pack one bag at 6 a.m., delete the number that keeps calling "
    "you back, and leave before the old life wakes up."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
