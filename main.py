#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the entry — one single sentence, a housecat's shameless apology for
knocking a full cup of coffee onto a keyboard — to /output/entry.txt.
Stdlib only, no dependencies.
"""

import os

ENTRY = (
    "Sorry about the coffee on your keyboard, but the cup was parked exactly "
    "where my tail sweeps when I settle on the warm keys, so call it my "
    "five-star review of your desk layout."
)


def main() -> None:
    # Sealed-gate guard: entry must be 1-200 chars, one line, one sentence.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
