#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting.

Writes one voicemail greeting, as if recorded by a cat, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "You've reached Miso. I'm asleep in your clean laundry — leave a message after the beep, I'll ignore it at 4 a.m."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
