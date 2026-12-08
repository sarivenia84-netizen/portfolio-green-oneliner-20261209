#!/usr/bin/env python3
"""make.fun competition entry: One Line When Your Portfolio Turns Green.

Writes the sentence below — the line a trader says the moment their crypto
portfolio finally turns green (76 characters, under the 160 limit) — to
/output/entry.txt, creating the output directory if it is missing.
MAKEFUN_OUTPUT_DIR overrides the output directory.
"""

import os

LINE = "Portfolio’s green. I just unclenched muscles I didn’t know had a cost basis."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
