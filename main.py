#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes the houseplant's one-line note to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os
from pathlib import Path

TEXT = (
    "no worries, you remembered your ex's birthday on the 14th, "
    "i've just been sitting here in dry soil since the 3rd."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 200


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
