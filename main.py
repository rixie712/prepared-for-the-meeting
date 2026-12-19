"""Missed-meeting excuse entry, revised after team review.

The joke is preparation eating the event itself: a spoken, believable
sentence a real employee could say to a boss, inside 20 words.
"""

import os

LINE = (
    "Sorry, I was preparing so hard for this meeting that I forgot "
    "to attend the actual meeting."
)


def main() -> None:
    # Guard after re-reading the rules: one sentence, at most 20 words.
    assert LINE.count(".") == 1 and len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
