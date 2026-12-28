#!/usr/bin/env python3
# An entry for The Whole Poster competition: a passerby's single-scene view through a darning-shop window, reading its poster text and catching sight who was hired.
"""The Whole Poster - Shop Window Stories entry."""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def story():
    NL = "\n"

    lines = [
        # One scene through glass all at once (criterion 3). Poster read directly,
        # not quoted as dialogue. Trade words ground it in darning (criterion 2).
        "Stop here and the first thing catches your eye: a heel",
        "stretched across the pane like a drum,",

        "Turn every sock round — no seam left un-sewn.",
        "Matching thread. Taut stitch. \u00a37 flat.",
        "'Walk softer for a week, or your money back.'",

        # Shop on door + who was hired (criteria 1, 5)
        """Mae's Darning & Needle keeps the door chained from the inside,"""
    ]

    lines.append("and you hear Eli at his table -- he's got the")
    lines.append("£7 / MDN-312")
    return NL.join(lines) + NL


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = story()
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
