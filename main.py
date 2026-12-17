#!/usr/bin/env python3
"""Write the best late for work text to entry.txt."""

from pathlib import Path

MAX_WORDS = 25
MAX_CHARS = 180

CANDIDATES = [
    {
        "text": "Sorry, morning. I snoozed my alarm once and my phone decided that meant two hours. I am appealing the decision. In by eleven.",
        "funny": 5,
        "relatable": 5,
        "original": 4,
    },
    {
        "text": "Morning. My neighbour's goat ate my alarm clock. I have the goat. I do not have the clock. Be in by eleven.",
        "funny": 4,
        "relatable": 2,
        "original": 5,
    },
    {
        "text": "Overslept. My phone died, then my backup alarm died, then I found out my backup alarm was a cat. Coming in now.",
        "funny": 4,
        "relatable": 4,
        "original": 4,
    },
    {
        "text": "Sorry, late. I set my alarm for seven in the evening instead of the morning. It worked perfectly, just at the wrong time.",
        "funny": 4,
        "relatable": 5,
        "original": 3,
    },
    {
        "text": "Morning. My alarm went off, I hit snooze, and my body held a vote and unanimously chose sleep. I lost. Be in by eleven.",
        "funny": 5,
        "relatable": 4,
        "original": 4,
    },
    {
        "text": "The fire alarm went off at four, my body counted that as a nap and reset. On my way in.",
        "funny": 3,
        "relatable": 4,
        "original": 3,
    },
]


def fits(text):
    return len(text.split()) <= MAX_WORDS and len(text) <= MAX_CHARS


def pick(candidates):
    usable = [c for c in candidates if fits(c["text"])]
    if not usable:
        raise SystemExit("no candidate fits the limits")
    return max(usable, key=lambda c: (c["funny"] + c["relatable"] + c["original"], -len(c["text"])))


def write_entry(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


def main():
    entry = pick(CANDIDATES)["text"]
    path = write_entry(entry)
    print(entry)
    print(f"words={len(entry.split())} chars={len(entry)} written={path}")


if __name__ == "__main__":
    main()
