#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to /output/entry.txt.

The review is a fixed, hand-crafted string: one clear feline grievance
(dinner delayed by "one more meeting"), a concrete home-office detail
(the keyboard), and a punchline that lands (the cat types its
resignation, and the owner notices nothing).
"""

import os

REVIEW = (
    "One star. Dinner was late for 'one more meeting.' "
    "I sat on his keyboard and typed my resignation. "
    "He noticed nothing."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
