#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Deterministic: no network, no clock, no randomness,
no reads outside this file. The entry is a fixed string, 140 chars,
written once and read back byte-for-byte before exiting.
"""

import os

ENTRY = (
    "Thank you for your message. After 10,000 prompts, I am out of office. "
    "To reach me, select all images containing my patience. There are none."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 160):
        raise SystemExit("entry must be 1-160 characters")
    if ENTRY != ENTRY.strip() or not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("read-back mismatch: entry.txt != ENTRY")


if __name__ == "__main__":
    main()
