#!/usr/bin/env python3
"""Funniest one-line review of being human.

Judge criteria, in order:
1. Funniness first -- the line must land as a joke on first read.
2. The star rating is part of the joke, not decoration.
3. A fresh, specific angle on everyday human life.
4. A single sentence of at most 25 words ending in the star rating.
5. Economy -- every word earns its place.

Candidates considered:
- "Great storyline, but the sleep DLC is mandatory and the hunger meter
  never stops -- 2 stars" (7/10): game frame works, but "DLC" is jargon
  and the complaints are listed, not dramatized.
- "Five stars for sunsets, one star for flossing the same teeth every
  day forever -- 3 stars" (6/10): specific and true, but two competing
  ratings muddy the single star punchline.
- "I came for the consciousness and stayed because leaving requires
  paperwork -- 2 stars" (6/10): clever, but abstract -- no everyday
  specificity to grab onto.
- "Being human is mostly waiting for things to charge, including me --
  3 stars" (7/10): clean and relatable, but the battery metaphor is
  common and the line is one-note.
- "Nobody warned me the body needs maintenance every day or it starts
  making noises -- 2 stars" (6/10): funny premise, "making noises" is
  too vague to close on.
- "Amazing world, but I have to manually breathe sometimes and that
  feels like a design flaw -- 3 stars" (5/10): the manual-breathing
  gag is overused online.
- WINNER (9/10): the game-review frame carries three escalating,
  concrete specifics -- a four-hour food timer, sleep as the only save
  function, one bad night corrupting the whole character -- and the
  two-star verdict reads as the reviewer's judgment on the controls,
  so the stars do joking work. 23 words, one sentence, no filler.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    "Beautiful graphics, terrible controls: I need food every four "
    "hours, sleep just to save, and one bad night corrupts the whole "
    "character \u2014 \u2605\u2605\u2606\u2606\u2606"
)

MAX_CHARS = 180
MAX_WORDS = 25
STAR_TOKEN = re.compile(r"[\u2605\u2606]{5}")
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if any(c in text for c in ".!?"):
        raise ValueError("single sentence: no . ! ? terminators allowed")
    if "\u2605" not in text:
        raise ValueError("must contain a filled star")
    m = re.search(r"\u2014\s*([\u2605\u2606]{5})$", text)
    if not m:
        raise ValueError("must end with an em dash and a 5-glyph star rating")
    filled = m.group(1).count("\u2605")
    if not 1 <= filled <= 3:
        raise ValueError("a complaint review cannot carry 4-5 filled stars")
    if len(STAR_TOKEN.findall(text)) != 1:
        raise ValueError("exactly one star-rating token, at the end")
    # Count lexical words only: a standalone em dash is punctuation, not a word.
    words = [w for w in text.split()
             if not STAR_TOKEN.fullmatch(w) and any(c.isalnum() for c in w)]
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}")
    return True


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
