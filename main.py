#!/usr/bin/env python3
"""Drama Queen Houseplant — one line in the voice of a melodramatic houseplant."""

import os

LINE = "One drop of water yesterday, total silence today \u2014 I am not a houseplant, I am a tragedy in a terracotta pot, and my leaves are already writing their memoirs."


def main():
    print(LINE)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(script_dir, "output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
