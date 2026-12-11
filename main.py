#!/usr/bin/env python3
"""Write one funny, original one-line excuse for being late.

The program writes exactly one line of text (max 120 characters) to
/output/entry.txt: three unreliable witnesses, then the confession.
Deterministic: the same line on every run.
"""

import os
from pathlib import Path

EXCUSE = (
    "My phone died, my watch lied, and the sun looked guilty, "
    "so I trusted none of them and slept in."
)


def main() -> None:
    # Gate: the entry must be exactly one line of 1-120 characters.
    assert 1 <= len(EXCUSE) <= 120, "excuse must be 1-120 characters"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
