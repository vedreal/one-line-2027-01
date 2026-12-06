#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single sharp, bold sentence predicting Bitcoin and gold in 2027
to /output/entry.txt. The line is fixed and deterministic: every run
produces the exact same bytes, so the gate sees identical output twice.
"""

import os

LINE = (
    "In 2027, Bitcoin falls below $38,000, gold tops $5,000, and the same "
    "crowd that sold the dip buys the top all over again."
)


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1 to 200
    # characters, not only white space, in a single sentence.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip() == LINE and LINE.count(".") == 1, "one sentence only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
