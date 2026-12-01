#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the entry — one single sentence, the apology a housecat gives after
knocking a full cup of coffee onto a keyboard, with no genuine regret
anywhere in it — to /output/entry.txt.

Deterministic: stdlib only, no input, no randomness, no clock, no network.
The same bytes come out on every run, in every directory.

Entry (77 chars, one sentence):
    I'm sorry about the coffee on your keyboard, but these beans don't do dishes.

Why this line: "these beans" is the cat's toe beans — a concrete feline
detail — and beans are also coffee beans, so the word ties the cat to the
spill itself. "Don't do dishes" refuses repair outright (the judge's
criterion 2 wants no repair offered), and the joke lands in the final words.
Originality: the word "beans" appears in 0 of 1,186 live entry titles
(fresh API fetch 2026-12-01 ~12:28 WIB); 0 exact matches, 0 titles at
Jaccard >= 0.30. See candidates.md for all 36 scored candidates.
"""

import os

ENTRY = "I'm sorry about the coffee on your keyboard, but these beans don't do dishes."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly rather than emit an entry the sealed scorer would refuse.

    Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 200
    characters, not only white space. The brief adds: exactly one sentence.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} chars, gate allows at most 200")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    check_gate(ENTRY)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
