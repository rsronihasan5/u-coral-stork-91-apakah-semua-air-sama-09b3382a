#!/usr/bin/env python3
"""Entry for the make.fun bounty "Apakah semua air sama?".

Writes one line of Bahasa Indonesia text answering whether all water
is the same and why, to entry.txt in the output directory.
Standard library only. Deterministic: same bytes every run.
"""

import os

ENTRY = "Tidak: air hujan di genteng berdebu, air sumur berasa besi\u2014sama-sama H2O, tapi lidah tahu mana yang bohong."


def validate(entry):
    """The sealed scorer only accepts one line of 1-140 chars; fail loudly
    here rather than shipping an entry that can never be judged."""
    if not entry or entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one non-blank line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(entry))


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # newline="" so the bytes written are exactly ENTRY on every platform.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
