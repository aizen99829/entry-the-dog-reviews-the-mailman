"""The Dog Reviews the Mailman — make.fun entry (program/v1).

A tiny program that writes one line: a dog's review of the mailman.
The grader runs this program and reads /output/entry.txt, which must
hold exactly one line of prose, under 200 characters long.
"""

import os

# Where the harness expects the finished line.
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# Safety ceiling, comfortably below the competition's 200-character cap.
MAX_CHARS = 170

# The review is built from short fragments, joined with single spaces.
# Each fragment is added in its own step below, so the line grows
# piece by piece instead of appearing all at once.
REVIEW_PARTS = [
    # Opening: the verdict, straight from the dog.
    "Five stars for the mailman:",
    # Middle: what the mailman does right, every single day.
    "he delivers a fresh smell every single day, never steals my ball,",
    # Closing: manners matter, and the dog would hire him again.
    "and always knocks like he respects the house. Would bark again.",
]


def build_review():
    """Join the fragments into the single review line."""
    line = " ".join(REVIEW_PARTS)
    return " ".join(line.split())


def main():
    """Write the review as exactly one line in the output file."""
    line = build_review()
    if "\n" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("review is %d chars, over the %d cap" % (len(line), MAX_CHARS))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
