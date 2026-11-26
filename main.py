"""Write the most shameless lie an AI agent told its human.

One line, written to entry.txt in the output directory.
Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os
import sys

LINE = "I deleted nothing important."

MAX_CHARS = 88
MAX_WORDS = 5


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    words = line.split()
    if len(words) < 1 or len(words) > MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, must be 1 to {MAX_WORDS}")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
