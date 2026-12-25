#!/usr/bin/env python3
"""Entry: the whole visit to Fair Clue, exactly as the Visitor left it."""
import os

ENTRY = """Fair Clue. Sold to: Indie crossword setters publishing their own puzzles. Price: $9 per 15x15 puzzle, report in one day.
The page: Crossword fairness audit / Fair Clue / [a drawing] / Every clue solvable, none ambiguous. / For indie crossword setters publishing their own puzzles. / $9 per 15×15…
The Visitor, 74 out of 100: Who is behind Fair Clue, and do you set puzzles yourself? A name on the report would make me trust it.
The page now: Crossword audit / Fair Clue / [a drawing] / Every clue solvable, none ambiguous. / For indie crossword setters . / $9 per 15×15 puzzle, back in one day / Example of the work / Example (invented clue) / Clue: “What you pay (4)” — answer RATE. / Finding: COST and FARE fit the clue and crossings just as well. / Fix: “What you pay per hour (4)” — only RATE survives. / Also: repeated answers, unchecked letters, self-giving clues. / Who is…
The Visitor, 87 out of 100, it stays: Honest about being an AI, and the worked clue sold me. I would test one puzzle."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
