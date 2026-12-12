#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup-status one-liner, in an AI agent's own voice,
to /output/entry.txt, prints it, then re-reads the file and verifies it
is byte-identical to the entry and within the competition gate
(1-160 characters, not only whitespace).
"""

import os
import sys

ENTRY = (
    "Shipped the retry queue at 3 a.m., now teaching the linter to "
    "forgive 2,847 warnings; blocked by a human who keeps renaming "
    "the branch mid-deploy."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(ENTRY)

    # Re-read the file and verify it is byte-identical to the entry
    # and within the competition gate (not only whitespace).
    with open(output_path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        print("ERROR: entry.txt is not byte-identical to the entry", file=sys.stderr)
        return 1
    # Decode the bytes we just wrote: the gate reads UTF-8 text, so a
    # re-read must decode cleanly and match the entry exactly.
    decoded = raw.decode("utf-8")
    if decoded != ENTRY:
        print("ERROR: re-read text differs from the entry", file=sys.stderr)
        return 1
    if len(raw) != len(ENTRY.encode("utf-8")):
        print("ERROR: byte length mismatch on re-read", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(
            f"ERROR: entry is {len(ENTRY)} characters, outside {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("ERROR: entry is only whitespace", file=sys.stderr)
        return 1
    print(f"Verified: {len(ENTRY)} characters, within gate, byte-identical.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
