#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse.

Writes a single original excuse line to /output/entry.txt.
Gate: UTF-8 text, 1 to 120 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "A goose snatched my badge at the gate and security spent twenty minutes "
    "deciding if I actually work here."
)


def check_gate(text: str) -> None:
    """Enforce the contest gate: 1-120 chars, not only whitespace, one line."""
    if not text or text.strip() == "":
        sys.exit("gate failed: entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        sys.exit("gate failed: entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("gate failed: entry is not a single line")
    if len(text) > 120:
        sys.exit(f"gate failed: entry is {len(text)} chars, cap is 120")
    print(f"gate ok: {len(text)} chars, single line")


def main() -> None:
    check_gate(ENTRY)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(output_path, encoding="utf-8") as f:
        written = f.read()
    check_gate(written)
    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()
