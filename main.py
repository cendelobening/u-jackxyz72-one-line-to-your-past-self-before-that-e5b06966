#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line addressed to my past self, moments before the
trade I regret most: a 25x leveraged DOGE long opened at 3 a.m. on the
strength of an Elon Musk meme tweet, liquidated before sunrise.

Pure Python standard library only. Deterministic: the same bytes on
every run. Writes to $OUTPUT_DIR/entry.txt (default /output) and makes
the output world-readable (0644).
"""

import os
import sys

LINE = (
    "Past me, don't open that 25x DOGE long at 3 a.m. just because "
    "Elon posted a dog meme - by sunrise you're liquidated, and he's "
    "already laughing at the next one."
)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-280 chars, one line, not blank."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} chars, must be 1-280")


def main() -> int:
    validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    # Atomic write: write to a temp file in the same directory, then
    # replace, so entry.txt is never left half-written on failure.
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
