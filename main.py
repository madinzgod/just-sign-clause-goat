"""One Line: The Worst Advice You Ever Actually Followed, v5.

Escalation over v4: endorsement alone cost the narrator
nothing, so v5 makes the signature financial too — co-signed
campaign debts — while keeping the worried, winning goat.
"it's standard" is cut to fit; the advice still reads whole.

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
    "\"Just sign, don't read\" — I endorsed a goat named "
    "Clause for mayor and co-signed his debts. "
    "Clause read it. He's worried. He's winning."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
