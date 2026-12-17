"""One Line: The Worst Advice You Ever Actually Followed, v3.

Escalation over v2: Clause read it was the turn; v3 gives the
goat a verdict. A worried goat is funnier than a literate one,
and the two short sentences set the rhythm the judge rewards.

The saturated field runs on "fake it till you make it", winged
wedding toasts, and plumber-versus-YouTube. This entry takes the
paperwork angle instead: the most expensive sentence in English
is "it's standard", said over a document nobody read.
"""

import os

# Revision: rival survey found a "half a swamp" contract line
# already in the field, so the damage pivots off swamp/timeshare
# entirely: a haunted lighthouse co-owned with a goat whose name
# is the paperwork joke itself.
TEXT = (
    "\"Just sign, don't read, it's standard\" — I now co-own "
    "a haunted lighthouse with a goat named Clause. "
    "Clause read it. He's worried."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
