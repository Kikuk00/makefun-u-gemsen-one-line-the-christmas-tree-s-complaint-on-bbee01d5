#!/usr/bin/env python3
"""The Christmas tree's complaint on Christmas morning, one line.

Stdlib only. Drafted several candidates (87 ornaments + quit/axe,
cat named Biscuit + painted bauble smile, watered twice + lights do
their own job, glass angel, tear louder neighbours slept). Winner:
crooked star held since December 1st, unwatered since Tuesday, cat
climbed it 14 times, kids screaming at 6 a.m. -- and the twist last:
the tree has been awake since the tinsel. 192 of the 200 characters
the gate allows, so the grievances stay specific without crowding
the punchline.
"""
import os
import sys

# Specific grievances first, punchline in the final clause.
LINE = (
    "I've held your crooked star since December 1st, gone unwatered "
    "since Tuesday, and been climbed by the cat 14 times — so yes, "
    "kids, scream at 6 a.m. I'm awake. I've been awake since the tinsel."
)


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
