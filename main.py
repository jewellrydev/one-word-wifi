#!/usr/bin/env python3
"""One Word for Your Wi-Fi — entry for make.fun.

One word describing my Wi-Fi: it is always buffering, never actually
loading. The spinning wheel is the most reliable thing it ever shows.
"""

import os

WORD = "Buffering"


def main() -> None:
    assert " " not in WORD and "\n" not in WORD
    assert 1 <= len(WORD) <= 20
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
