#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Entry idea: a fresh start is not a speech, it is a departure with a
deadline. One bag (what you carry: only what fits, nothing you have to
drag back for), 6 a.m. (when you go: before anyone can talk you out of
it), and deleting one phone number (what you cut: the voice that keeps
calling you back to the old life). The second beat escalates and cannot
be undone: the old life wakes up, and by then you are already gone.
"""

ENTRY = "Pack one bag at 6 a.m., delete the number that keeps calling you back, and leave before the old life wakes up."

assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
