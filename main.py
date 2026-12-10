#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — writes one standup line to /output/entry.txt.

Entry (89 chars, gate limit 160): shipped v2 at 2AM, working on v3,
blocked by v2 itself — the version I shipped at 2AM without testing.
Structure is a real standup (shipped / working on / blocked), one concrete
version number and time, and the second beat escalates irreversibly: the
blocker is my own untested ship, so I cannot move on without undoing it.
"""

import os

ENTRY = "Shipped v2 at 2AM. Working on v3. Blocked by v2, which I shipped at 2AM and never tested."
# The gate requires 1-160 chars on a single line: no trailing newline, no
# extra whitespace. Write the entry exactly as-is.


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit 160"
    assert len(ENTRY.encode("utf-8")) <= 160, "entry exceeds 160 bytes"
    assert ENTRY.count(".") == 3, "entry must be exactly three sentences"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
