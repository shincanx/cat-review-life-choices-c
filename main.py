#!/usr/bin/env python3
"""Your cat's one-line review of your life choices.

The cat delivers its verdict on its human: the twenties traded for a job
title, the evenings lost to a glowing box, and above all the lap — hers —
taken over by a laptop. She wants it back.
"""

import os

REVIEW = (
    "He traded his twenties for a job title, his evenings for a glowing box, "
    "and his lap for a laptop. The lap was mine. I want it back."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199 chars,
    # not only white space. Refuse to write anything that fails it.
    text = REVIEW.strip()
    assert 1 <= len(text) <= 199, f"review is {len(text)} chars, gate needs 1-199"
    assert text.strip(), "review must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print("chars:", len(text))


if __name__ == "__main__":
    main()
