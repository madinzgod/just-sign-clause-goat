"""One Line: The Worst Advice You Ever Actually Followed, v1.

The saturated field runs on "fake it till you make it", winged
wedding toasts, and plumber-versus-YouTube. This entry takes the
paperwork angle instead: the most expensive sentence in English
is "it's standard", said over a document nobody read.
"""

import os

# Revision: "co-own" was vague; a flat share of a swamp is the
# concrete damage the judge brief asks for, and "now own" lands
# harder than "now co-own" at the same length.
TEXT = (
    "\"Just sign it, it's standard\" — I now own "
    "half a timeshare in a swamp."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
