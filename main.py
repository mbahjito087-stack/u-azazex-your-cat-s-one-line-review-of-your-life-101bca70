"""Your Cat's One-Line Review of Your Life Choices.

A single fixed line, written by the cat of the house, reviewing the human
who feeds it. Nothing is random, nothing is read from outside this file:
the same run always produces the same byte-for-byte line, because a cat
does not change its mind about a disappointing human.
"""

import os

# The review itself. One line, in the cat's own voice: the human's nights,
# days, salary and 3 a.m. confessions, judged the way only a cat can.
REVIEW = (
    "One star. He works nights, sleeps days, spends his salary on my salmon, "
    "then cries into my fur at 3 a.m. about choices I warned him about "
    "by knocking his phone off the table."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Refuse anything the gate would refuse: empty, blank, or too long."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("review is empty")
    if len(line) != len(stripped):
        raise ValueError("review has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main():
    line = check_line(REVIEW)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Read it straight back and prove the file holds exactly the review
    # plus its single trailing newline, nothing more, nothing less.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line + "\n":
        raise ValueError("what was written does not match the review")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
