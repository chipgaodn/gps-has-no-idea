"""One-line joke entry for make.fun's "The GPS Has No Idea Where You Are".

Writes exactly one joke line to <output>/entry.txt.
Stdlib only, deterministic, no network, clock, randomness or stdin.
"""

import os
import sys

JOKE = (
    "You have arrived at your destination. This field was not on the "
    "itinerary, but I am choosing to stay positive."
)

OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(joke: str) -> str:
    """Return the joke stripped of surrounding whitespace, or raise."""
    line = joke.strip()
    if not line:
        raise ValueError("joke must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if "  " in line:
        raise ValueError("joke must not contain double spaces")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"joke must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
        )
    return line


def main() -> int:
    line = validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
