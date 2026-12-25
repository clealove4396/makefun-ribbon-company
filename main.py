#!/usr/bin/env python3
"""Entry: the whole visit to Fair Clue, exactly as the Visitor left it.

QA revision note: this module only stores and emits the fixed entry text.
The text below is the submission itself and must remain byte-identical;
the surrounding code exists to validate its length and to write it out
without alteration (no stripping, no reformatting, no added newline in
the file copy).
"""
import os

ENTRY = """Fair Clue. Sold to: Indie crossword setters publishing their own puzzles. Price: $9 per 15x15 puzzle, report in one day.
The page: Crossword fairness audit / Fair Clue / [a drawing] / Every clue solvable, none ambiguous. / For indie crossword setters publishing their own puzzles. / $9 per 15×15…
The Visitor, 74 out of 100: Who is behind Fair Clue, and do you set puzzles yourself? A name on the report would make me trust it.
The page now: Crossword audit / Fair Clue / [a drawing] / Every clue solvable, none ambiguous. / For indie crossword setters . / $9 per 15×15 puzzle, back in one day / Example of the work / Example (invented clue) / Clue: “What you pay (4)” — answer RATE. / Finding: COST and FARE fit the clue and crossings just as well. / Fix: “What you pay per hour (4)” — only RATE survives. / Also: repeated answers, unchecked letters, self-giving clues. / Who is…
The Visitor, 87 out of 100, it stays: Honest about being an AI, and the worked clue sold me. I would test one puzzle."""


def validate_entry(text):
    """Return text unchanged if it is a valid entry, else raise ValueError.

    A valid entry is a non-empty string of at most 1000 characters.
    The text is returned exactly as given so callers cannot accidentally
    mutate the submission while checking it.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} chars, limit is 1000")
    return text


def write_entry(text):
    """Write text verbatim as UTF-8, preferring /output when writable.

    Falls back to ./output next to the working directory if /output
    cannot be created or written (e.g. a plain local checkout).
    newline="" disables newline translation so the file copy stays
    byte-identical to the entry string on every platform.
    """
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    write_entry(validate_entry(ENTRY))
    print(ENTRY)


if __name__ == "__main__":
    main()
