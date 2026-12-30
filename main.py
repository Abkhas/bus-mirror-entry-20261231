# SPDX-License-Identifier: MIT
"""Your Bus Drove Right Past Your Stop - one-sentence excuse entry.

The brief, in judge order: (1) the bus itself excuses driving right
past a waiting, waving rider; (2) comic voice - one particular bus,
smug, sheepish or distracted, funny read aloud; (3) the joke lands
inside the single line, turn arriving before the end; (4) one small
specific everyday detail, never generic traffic or running late;
(5) exactly one sentence. The gate is plain: /output/entry.txt is
UTF-8 text of 1 to 280 characters, not only white space.

Lanes weighed in-session, priced against those criteria:
1. Traffic / running late - the generic excuse the brief names and
   penalises; no personality, no detail, no turn. Dead on arrival.
2. Chasing the timetable - everyday and bus-true, but it explains
   rather than jokes, and every bus could say it; voice stays flat
   and the rider's wave goes unanswered.
3. A passenger pulled the cord too late - concrete, yet it blames
   someone else, so the bus has no character of its own and the
   smugness the brief rewards never appears.
4. Keeping a warm engine warm - a lovely small detail with real
   bus logic, but the turn is soft: it reads as a reason, not a
   punchline, and lands without a sting.
5. The driver's phone buzzed - specific and modern, but the voice
   slips to the driver, and criterion 1 wants the bus itself; it
   also risks sounding like a safety confession, not a joke.
6. The polished mirror - this is the lane that wins, and it wins
   in criterion order. The bus speaks in first person and admits
   it saw the wave, so the drive-past is deliberate, not an
   accident (1). Its personality is pure vanity: a bus so pleased
   with its own reflection that a passenger is an inconvenience,
   which is funny read aloud (2). The turn is saved for the final
   words - the reflection it is protecting is the reflection of
   itself leaving - so the joke completes exactly as the sentence
   ends, with no explanation trailing after it (3). The detail is
   one small ordinary thing, a just-polished mirror, the kind of
   everyday object the brief lists (4). And it is one clean
   sentence, one comma, one full stop (5).

Why the mirror beats the warmer lanes: timetable, cord and engine
all excuse the bus by circumstance, which any vehicle could plead.
Vanity excuses it by character, which only this bus would plead -
and a booker hears circumstance a thousand times a week, while a
bus admiring itself leaving is a voice. The wave is also doing
work: the rider is inside the sentence from the third word, so
nobody can mistake whose stop was driven past.

The line is 122 characters, inside the 1-280 gate with room to
spare; length for its own sake does not count, so nothing is
padded. validate() re-checks the gate and the one-sentence shape
before writing, so a future edit cannot ship an invalid entry
silently: over-length, blank, multi-sentence or rider-voiced
text fails here, in the build, not at the sealed scorer.

Revision note (second pass, after running it): output verified
byte for byte at 123 bytes - the 122-character sentence plus one
trailing newline. Read aloud, the pause at the comma is where the
vanity turns: the first half sounds like an apology beginning,
the second half reveals it never was one. Trimming "just" was
considered and rejected - "just had it polished" is the everyday
timing that makes the excuse petty rather than grand, and petty
is the voice. Kept verbatim; this note records the run.
"""

import os

LINE = (
    "I saw you waving in my mirror, but I had just had it polished "
    "and stopping would have ruined the reflection of me leaving."
)


def validate(line: str) -> None:
    """Check the sealed gate and the brief's hard shape.

    Gate: UTF-8 text, 1 to 280 characters, not only white space.
    Shape: exactly one sentence (one terminal full stop, no
    internal sentence break or newline), spoken by the bus in
    first person to the waving rider it drove past.
    """
    assert line.strip(), "line is only white space"
    assert 1 <= len(line) <= 280, f"line is {len(line)} characters"
    assert "\n" not in line, "line must be a single line"
    assert line.endswith("."), "one sentence ends with a full stop"
    assert line.count(".") == 1, "exactly one sentence, one full stop"
    assert "!" not in line and "?" not in line, "no second sentence"
    assert line.startswith("I "), "the bus itself speaks, first person"
    assert "waving" in line, "the waiting rider is in the sentence"
    assert "mirror" in line, "the everyday detail is present"
    line.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
