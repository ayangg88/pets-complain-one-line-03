"""One-line pet complaint for the make.fun bounty.

The cat's verdict on the feeding routine, written out to the entry file
so the judge can read exactly one line of grievance.
"""

import os

LINE = (
    "You fill my bowl, I eat half, you bin the rest and refill it. "
    "I am not picky. I am quality control."
)


def main():
    """Validate the line against the 1-140 character gate, then save it
    to /output/entry.txt with no trailing newline, so the file holds
    exactly one line of complaint and nothing else."""
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
