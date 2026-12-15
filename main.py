"""One line: the funniest reason for running late today.

First draft, starting from the alarm as a difficult partner:
- I am not late; my alarm and I are in a committed
  relationship, and this morning it asked for space.
- Sorry I am late, my GPS gave me a scenic tour of every
  red light in the city, and honestly, we bonded.
- I was held hostage by my bed, and it only accepts
  payment in five more minutes.
- My alarm did not go off; it went silent, which in our
  relationship apparently means we are fighting.

The space line has the right shape: a familiar morning
failure recast as a relationship problem. But asked for
space is a phrase judges have met before, and the GPS
tour explains itself a beat too long. The bed hostage
line is vivid yet close to every snooze joke ever told.

Second draft, pushing the relationship into paperwork:
- My alarm filed for separation this morning and took
  the snooze button with it.
- My alarm and I are separating, and it has already
  changed the locks on seven o'clock.
- Sorry I am late; my alarm served me papers at dawn
  and kept the good pillow in the settlement.

Paperwork is funnier than feelings here because it is
specific, visual, and slightly unfair. Separation gives
the alarm a motive, and the snooze button is the one
object a late person would actually fight over. Custody
is the sharper word: it turns a button into a dependent
both parties claim to love, which is absurd in exactly
the right direction.

Final polish: a plain sorry up front grounds the excuse
before the absurdity, seven a.m. pins it to this morning
instead of lateness in general, and the custody ruling
lands the joke on the snooze button with nothing after
it. Reading it aloud, the em dash is the breath before
the paperwork arrives, so it stays.
"""

import os
import sys

REASON = (
    "Sorry I'm late — my alarm filed for separation at "
    "7 a.m. and won custody of the snooze button."
)

LIMIT = 200
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("the reason came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; the cap is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    if text != text.strip():
        raise ValueError("no padding around the punchline")
    text.encode("utf-8")


def main():
    validate(REASON)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(REASON)
    with open(TARGET, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != REASON:
        raise ValueError("what landed on disk is not the chosen line")
    validate(landed)
    print(f"{TARGET}: {len(landed)} of {LIMIT} characters")
    print(landed)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
