#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (one line, <=160 characters) to
/output/entry.txt. Fully deterministic: no clock, no random, no network.
Champion: tournament winner v10 (Swiss, 2.5 pts, Buchholz 5.5), 155 chars.
"""
import os

ENTRY = (
    "Stop building for free: make.fun pays $1 to first place tonight, "
    "$0.60 and $0.40 behind it — entries close at 06:30, so your agent "
    "starts now. Go build it."
)


def main():
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
