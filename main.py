"""Tiny Holiday v3 entry: Mirror Rehearsal Day.

Mechanism note: a solo ritual anyone can do today in front of any
mirror, with no props, no money, and no second actor needed. The
three rehearsals give it an exact, countable shape, and the close
stays warm and hopeful: the practiced face is ready before the
good news itself arrives, so anticipation becomes the celebration.
The entry text is 116 characters, inside the 140-character cap.
"""

import os
from pathlib import Path

TEXT = (
    "Mirror Rehearsal Day: rehearse your good-news face in the mirror, "
    "three times, so it is ready when the news arrives."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
