#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes one funny sentence to /output/entry.txt."""
import os
import re
import sys

SENTENCE = (
    "At midnight I opened the fridge to negotiate with the leftovers, "
    "only to learn they'd held a meeting without me and voted that I was "
    "the problem."
)


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry length {len(text)} outside 1-280")
    # One sentence: exactly one terminal period, at the end.
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text.count(".") != 1:
        raise ValueError("entry must be one sentence (single terminal period)")
    if re.search(r"[.!?]\s+[A-Z]", text):
        raise ValueError("entry appears to contain more than one sentence")
    return True


def main():
    validate(SENTENCE)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        # Local fallback when /output is not writable (grader provides it).
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        out = "entry.txt"
    print(f"Wrote {len(SENTENCE)} chars to {out}")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
