"""Entry for 'Your Houseplant Writes Your Performance Review'.

Writes one line, at most 200 characters, the annual performance review
a houseplant would file about its owner, to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt, per the bounty rules). Standard
library only, deterministic.
"""

import os
import sys

ENTRY = (
    "Achievement: bought a grow light in January, plugged it in in "
    "November. Four leaves died in the rollout. Rating: 2/5."
)

MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
