# SPDX-License-Identifier: 0BSD
"""A dog reviews the human it lives with, Yelp-style, in one line.

The judging harness runs this file and reads ``entry.txt`` from the
directory named by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when unset).
"""

import os
from pathlib import Path

REVIEW = (
    "3 stars: Megan took my side of the bed and calls me 'buddy,' but at 11 "
    "he still slips me pizza crusts under the table like we're having an "
    "affair. I'm staying."
)
LIMIT = 199  # the bounty's cap; the review itself runs 159 characters


def guard(text):
    assert text == text.strip(), "no padding around the review"
    assert "\n" not in text and "\r" not in text, "review must be one line"
    assert 0 < len(text) <= LIMIT, f"review is {len(text)} chars, cap {LIMIT}"


def main():
    guard(REVIEW)
    target = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
