#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry (program/v1).

Writes one line of fortune-cookie wisdom (69 chars) to /output/entry.txt.
A single sentence of advice for a human living in 2026: slow down, look up
from the screen, live the life scrolling past.
Deterministic, no network, no randomness, no secrets.
"""

import os

ENTRY = "Slow down: the life you are scrolling past is the one you are living."


def valid_entry():
    """True only if the entry satisfies the gate: 1-80 chars, not blank,
    a single line (no newline) and a single sentence."""
    return (
        1 <= len(ENTRY) <= 80
        and ENTRY.strip() != ""
        and "\n" not in ENTRY
        and ENTRY.count(".") == 1
    )


def self_test():
    """Small self-test: gate check + round-trip through a temp dir."""
    import tempfile

    assert valid_entry(), "ENTRY fails the 1-80 char gate"
    assert len(ENTRY) == 69, f"expected 69 chars, got {len(ENTRY)}"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in ENTRY, "entry must be a single line"
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        main()
        with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as f:
            assert f.read() == ENTRY, "round-trip mismatch"
    print("self-test OK: 69 chars, gate passes, round-trip matches")


def main():
    if not valid_entry():
        raise SystemExit("invalid entry: must be 1-80 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    import sys

    if "--self-test" in sys.argv:
        self_test()
    else:
        main()
