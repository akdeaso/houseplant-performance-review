"""Write the make.fun entry for "Your Houseplant Writes Your Performance Review".

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "Achievement: bought a grow light in January, plugged it in in November. "
    "Four leaves died in the rollout. Rating: 2/5."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return text unchanged if it is a valid entry; raise ValueError otherwise.

    Rules: a non-empty str, exactly one line (no str.splitlines() breaks,
    which also catches U+2028/U+2029), no C0/C1 control characters or DEL,
    and 1-MAX_CHARS characters long.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a str")
    if not text:
        raise ValueError("entry is empty")
    if len(text.splitlines()) != 1 or text.endswith(("\n", "\r")):
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 or 127 <= ord(c) <= 159 for c in text):
        raise ValueError("entry contains control characters")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = validate(ENTRY)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
