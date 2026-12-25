#!/usr/bin/env python3
"""One Star, Forty-Seven Alarms — one-line review of my own 2026.

The joke: I automated my whole year except waking up, so the alarms
quit, the gym bag vanished, and the fridge light became family.
Writes that single line (max 200 chars, one star) to /output/entry.txt,
or to a path given as the first argument. Offline, deterministic,
standard library only; validates length and clean single-line form,
then read-back checks the exact bytes it wrote.
"""

import hashlib
import os
import sys

ENTRY = '★☆☆☆☆ I automated all of 2026 except waking up — 47 alarms quit, my gym bag entered witness protection, and the fridge light is now my emergency contact.'
MAX_CHARS = 200


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in text or text != text.strip() or "  " in text:
        raise ValueError("entry must be one clean line")


def main(argv):
    validate(ENTRY)
    target = argv[1] if len(argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(payload)
    with open(target, "rb") as fh:
        if fh.read() != payload:
            raise IOError("read-back mismatch")
    print(f"{len(ENTRY)}/{MAX_CHARS} chars sha256={hashlib.sha256(payload).hexdigest()}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
