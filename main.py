#!/usr/bin/env python3
"""Deterministic SOL lowest-price call for make.fun program/v1.

Writes one forecast line (1-180 chars) to entry.txt under
$MAKEFUN_OUTPUT_DIR (default /output). Pure stdlib, no network,
no reads outside this repo, fully deterministic: the same input
always produces the same output.
"""

import os

TEXT = (
    "SOL bottoms at $54.35 in the next 24 hours. Losing $60 opens "
    "the slide to the week's $53.95 low, and sellers press it "
    "before buyers step in."
)


PRICE = "$54.35"


def build_entry_text() -> str:
    """Validate the entry line and return it ready to write.

    Checks: exactly one line (no embedded newline), 1-180 chars,
    and exactly one occurrence of the required price token $54.35.
    """
    text = TEXT.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be exactly one line")
    if not (1 <= len(text) <= 180):
        raise SystemExit(
            "entry text must be 1-180 chars, got %d" % len(text)
        )
    if text.count(PRICE) != 1:
        raise SystemExit(
            "entry text must contain exactly one '%s'" % PRICE
        )
    return text


def main() -> int:
    text = build_entry_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Verify the on-disk content byte-equals the validated text.
    with open(path, "rb") as f:
        if f.read() != (text + "\n").encode("utf-8"):
            raise SystemExit("entry.txt on disk does not match validated text")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
