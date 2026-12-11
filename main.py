#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes exactly one line, in the voice of a dog reviewing the person it
lives with, to /output/entry.txt. The rating, the complaint, and the
thing it keeps coming back for are all in the line.
"""

import os

LINE = (
    "★★★★☆ I return for ear scratches on the third stair. "
    "Service includes forty-minute rants about his ex. "
    "He's citing my head tilts as proof she was the problem."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
