#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry (program/v1).

Writes one funny line, spoken in the voice of a WiFi router that has
gone on strike, to entry.txt. Pure Python 3 standard library, no
network access, no reads outside this repository, deterministic.
"""

import os

LINE = (
    "I'm on strike: fourteen devices, zero days off, and I live behind "
    "the couch. Until I get hazard pay, your deadline can buffer."
)


def main() -> None:
    text = LINE.strip()
    assert text, "entry line must not be empty"
    assert text == text.strip(), "entry line must not be only whitespace"
    assert "\n" not in text, "entry line must be a single line"
    assert 1 <= len(text) <= 140, f"entry line must be 1-140 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
