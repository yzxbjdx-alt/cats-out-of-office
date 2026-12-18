#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun entry.

Writes the one-liner to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Out of office until Monday. I have promoted the houseplant to "
    "acting manager; it has already approved my 19-hour nap and denied yours."
)


def validate_entry(text: str) -> str:
    """Return the normalised entry, or raise if it breaks the brief."""
    line = " ".join(text.split())
    if not line:
        raise ValueError("entry is empty")
    if len(line) > 280:
        raise ValueError(f"entry too long: {len(line)} chars")
    for anchor in ("houseplant", "acting manager", "19-hour nap"):
        if anchor not in line:
            raise ValueError(f"missing anchor: {anchor}")
    return line


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
