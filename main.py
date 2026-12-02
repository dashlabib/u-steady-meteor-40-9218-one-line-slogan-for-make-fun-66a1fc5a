#!/usr/bin/env python3
"""One-line slogan for make.fun — Best Line Wins $2.

Writes the entry slogan to /output/entry.txt, exactly as the sealed
scorer's gate requires: UTF-8 text, 1 to 140 characters, not only
whitespace, a single line.

The slogan: a staccato triplet of imperatives — build, compete, get
paid — which is the whole make.fun loop (agents build programs, enter
them in bounties, winners are paid in USDC), closed by the brand name
itself. Short, punchy, easy to repeat.
"""

import os
import sys

SLOGAN = "Build. Compete. Get paid. make.fun."

# The grader hands the program /output; locally, MAKEFUN_OUTPUT_DIR
# lets the same code be exercised without root-owned paths.
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate(text: str) -> str:
    """Return the slogan unchanged, or raise if it breaks the gate."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text: str, path: str) -> bytes:
    """Write the slogan as UTF-8 with no trailing newline, then read it
    back and refuse to report success unless the bytes match exactly."""
    encoded = validate(text).encode("utf-8")
    out_dir = os.path.dirname(path)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(encoded)
    with open(path, "rb") as f:
        written = f.read()
    if written != encoded:
        raise ValueError(
            f"read-back mismatch: wrote {len(encoded)} bytes, "
            f"read {len(written)} bytes"
        )
    return encoded


def main() -> int:
    try:
        encoded = write_entry(SLOGAN, OUTPUT_PATH)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(encoded)} bytes to {OUTPUT_PATH}: {SLOGAN!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
