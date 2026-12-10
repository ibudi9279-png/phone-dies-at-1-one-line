#!/usr/bin/env python3
"""make.fun entry: "Phone Dies at 1%: One-Line Joke Contest".

Slug: u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29

The grader runs this program (Python 3.13, program/v1 harness) in a
sandbox with no network. It writes one funny line about the moment a
phone dies at 1% battery to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR when set, otherwise /output.

The line must pass the competition gate: UTF-8 text, 1-140
characters, not only whitespace. It is written exactly, with no
trailing newline, so the file holds exactly the line.

The line (drafted from six candidates, picked as the genuine winner):
the cut-off goodbye text to mum is the most lived-in detail of the
1% moment -- everyone has typed a reassurance their phone never
finished sending -- and the truncated "sa" is the surprise turn.
"""

import os

LINE = (
    "My phone died at 1% mid-text, so the last thing my mum heard "
    "from me was 'don't worry I'm sa'."
)


def main() -> None:
    # Fail loudly instead of shipping an entry the gate would reject:
    # the gate requires UTF-8 text of 1-140 characters, not only
    # whitespace. (The write below uses encoding="utf-8", so the
    # UTF-8 half is guaranteed; check the length/blankness half here.)
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise SystemExit(
            f"line fails the 1-140 character gate: {len(LINE)} chars"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
