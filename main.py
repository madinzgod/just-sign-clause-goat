"""One Line: The Worst Advice You Ever Actually Followed, v7.

Escalation over v6: endorsement alone was abstract. Now the
signature has a job and a bed attached — the narrator works for
the goat and sleeps where the goat used to. Clause, who read
the document, ends up mayor; the narrator, who did not, ends
up staff.

The saturated field runs on "fake it till you make it", winged
wedding toasts, and plumber-versus-YouTube. This entry takes
the paperwork angle instead: one unread signature, compounding
daily.
"""

import os

# Revision: mayor + debts were already in v6; the new damage
# is personal demotion. Treasurer makes the debts his day job
# and the barn makes the loss physical. "now" is cut — the
# present tense already lands, and the shorter line hits
# harder before the reversal: Clause read it, twice.
TEXT = (
    "\"Just sign, don't read\" — Clause the goat is mayor, "
    "I'm his treasurer, his debts are mine, and I sleep "
    "in his barn. He read it twice."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
