"""One Line, No Mercy: Roast Your Codebase entry.

Writes one roast line to /output/entry.txt: the temporary CSV parser
that quietly became payroll infrastructure. 119 characters, inside
the 180-character gate; see CANDIDATES.md for the local judging that
picked it over six rivals.
"""

import os
import sys

MAX_CHARS = 180

ENTRY = (
    "Our 'temporary' CSV parser from 2021 now runs payroll and billing, "
    "and nobody alive knows why column 7 is load-bearing."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
