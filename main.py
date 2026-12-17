#!/usr/bin/env python3
"""Smart Fridge, 2 AM — make.fun micro entry.

Writes one sentence — the message a smart fridge drops in the family
group chat after the fourth 2 AM door opening — to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
The sealed gate accepts UTF-8 text of 1 to 180 characters; the line
below is 143 characters and is verified by readback before exit 0.
"""

import os
import sys

# Cross-grade r1-r3 (Gemini): r2 fixed the punchline coda (twist word
# last, nothing after it); r3 replaced the willpower trope with a
# concrete smart-fridge action that costs the owner — the fridge puts
# a lock for itself on his grocery list. Premise (fourth opening,
# 2:07 AM) sits in the first clause; 143 characters, inside the
# 1-180 gate at 79%.
SETUP = (
    "Marcus, fourth time at 2:07 AM in my cold glow, negotiating with "
    "the shredded cheese, so I added one item to your grocery list: "
)
PUNCH = "a lock, for me."
LINE = SETUP + PUNCH


GATE_MIN = 1
GATE_MAX = 180


def write_entry(out_dir: str) -> str:
    """Write the line deterministically and return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    return path


def check_gate(path: str) -> None:
    """Read back and assert the sealed gate: UTF-8, 1-180 chars, one line."""
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert GATE_MIN <= len(written) <= GATE_MAX, f"gate: {len(written)} chars"
    assert "\n" not in written and written.strip(), "gate: must be one line"


def main() -> int:
    # Deterministic, stdlib only, no network or randomness: the same
    # bytes are written on every run. An empty env var falls back too.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    check_gate(write_entry(out_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
