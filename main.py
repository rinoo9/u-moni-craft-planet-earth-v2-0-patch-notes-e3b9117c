#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun bounty entry.

Writes a single-line changelog entry for Planet Earth v2.0 to
/output/entry.txt. Deterministic, no network, no secrets, reads
nothing outside this repository.
"""

import os

# Deprecation notice, filed against Mondays themselves: nobody likes
# them, everybody depends on them, so removal is delayed forever.
ENTRY = "Deprecated: Mondays. Removal delayed indefinitely due to user dependency."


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
