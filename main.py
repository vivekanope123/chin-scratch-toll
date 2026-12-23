"""Funniest excuse for being late: cat sat on your shoes, <160 chars.

Judge weighs funniest on-subject excuse first, then laugh, then how
specifically cat-hostage it feels, concrete detail (warm shoes,
unblinking stare, missed meeting), and naturalness to a boss,
teacher or friend. Gate is 1-159 characters.

Drafts scored on (laugh, cat-hostage specific, natural). The winner
turns the standoff into a toll booth: one chin scratch per shoe,
paid in full. The stare is the concrete detail, the toll is the
twist, and it still reads as a text you would actually send.
"""
import os
from pathlib import Path

# (laugh, cat-hostage, natural, line)
DRAFTS = [
    (9, 9, 9, "Sorry I'm late — my cat sat on both shoes, stared "
              "me down, and charged one chin scratch per shoe as "
              "toll. I paid in full."),
    (8, 9, 8, "My cat claimed my shoes as a heated throne; moving "
              "her took a treaty, two treats, and signing away the "
              "good chair."),
    (8, 8, 8, "Sorry, the cat sat on my shoes and purred at "
              "exactly the volume that makes leaving feel like a "
              "crime."),
    (7, 8, 9, "Running late: my cat is asleep on both shoes, "
              "they're warm now, and legally that makes them hers "
              "until she wakes up."),
]


def entry():
    return max(DRAFTS)[3]


if __name__ == "__main__":
    line = entry()
    assert "\n" not in line and 1 <= len(line) + 1 <= 159, len(line) + 1
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
