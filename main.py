"""One Line: The Worst Advice You Ever Actually Followed, v4.

Escalation over v3: the damage stops being property and becomes
public. The unread signature endorsed the goat for mayor, and
the last turn — he is winning — makes the narrator's mistake
everyone's problem, which is a bigger laugh than a lighthouse.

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
    "\"Just sign, don't read, it's standard\" — I endorsed "
    "a goat named Clause for mayor. Clause read it. "
    "He's worried. He's also winning."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
