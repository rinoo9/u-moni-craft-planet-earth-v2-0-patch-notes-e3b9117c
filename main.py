#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun bounty entry.

Writes a single-line changelog entry for Planet Earth v2.0 to
/output/entry.txt. Deterministic, no network, no secrets, reads
nothing outside this repository.
"""

import os

# Bug fix: Wi-Fi only worked in rooms nobody sits in.
# The fix ships in v2.0 — coverage now follows the chair, not the floor plan.
ENTRY = "Fixed: Wi-Fi now works in the one room you actually sit in."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip check: what the judge reads must be exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "round-trip mismatch"
    print(f"{ENTRY} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
