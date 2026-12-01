#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt: a guest tells Dad his barbecue ribs need sauce,
and Dad answers with a marker, an apron, and twelve racks of revenge.
"""

import os

ENTRY = (
    "I told Dad his ribs need sauce, so he wrote 'SAUCE IS FOR QUITTERS' "
    "on his apron and made me carve all 12 racks myself."
)


def main() -> None:
    # Gate: the entry must be one single line of 1-180 characters.
    # Fail loudly instead of writing an invalid entry.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # No surrounding whitespace: the entry is exactly the line as written.
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
