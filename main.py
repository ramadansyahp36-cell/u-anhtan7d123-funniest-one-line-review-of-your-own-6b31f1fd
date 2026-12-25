#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 — entry program.

Writes the one-line entry (at most 200 characters) to
/output/entry.txt, or to a path given as the first argument.
Offline and deterministic; standard library only.
"""

import hashlib
import os
import sys

ENTRY = '★☆☆☆☆ 2026: the lead automated everything except getting up — 47 alarms, one untouched gym bag, and a fridge light that saw him more than his friends did.'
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
