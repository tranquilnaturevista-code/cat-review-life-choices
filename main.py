#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices - entry program.

Writes one line, in the cat's own voice, reviewing its human's life
choices to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local
testing).

Candidates considered, judged against the brief (a cat's review of its
human's life choices first; the cat's priorities and disdain colouring
the career, hours, money and relationships; comic timing in where the
sentence stops; originality, no stock cat memes; economy of words):

1. "He spends his sunniest years saving for retirement, as if sunbeams
   accept deposits."
   - Tight and the money-versus-sunbeam clash is fresh, but the cat is
     only implied by the sunbeams; the voice could be a human aphorism.
2. "His five-year plan has no mention of lunch, sunlight, or me, which
   tells you everything about the plan."
   - The escalating list of cat priorities lands on "me", but the
     closing phrase is a stock shrug and the career angle stays vague.
3. "She keeps choosing people who do not feed her, jobs that do not let
   her sleep, and alarms that insult us both."
   - Genuine cat logic (people judged by feeding) and it covers
     relationships, work and hours, but three parallel clauses spend
     words the chosen line does not need.
4. "He chose a partner who sneezes at me, a sofa I may not scratch, and
   a job that steals the warm half of the day. Bold."
   - The one-word verdict has good timing, yet the list setup is long
     and the allergic-partner grievance is well-trodden.
5. "My human works sixty hours a week to retire somewhere sunny; I am
   already lying in it."
   - Chosen. "My human" puts the cat in charge from the first two
     words, and the verdict is pure feline accounting: the human trades
     sixty hours a week (career, hours and money in one figure) for a
     sunny retirement the cat has already achieved for free. The
     semicolon sets the trap and the sentence stops exactly on the
     smug payoff, "already lying in it". No stock memes (no can
     opener, no 3 a.m. zoomies, no knocked glass), and at 86
     characters every word earns its place.

The program validates the line against the competition gate first:
UTF-8 text, 1-199 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "My human works sixty hours a week to retire somewhere sunny; "
    "I am already lying in it."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print(
            "gate failure: entry has leading or trailing whitespace",
            file=sys.stderr,
        )
        sys.exit(1)
    if not 1 <= len(text) <= 199:
        print(
            "gate failure: entry is %d characters, gate needs 1-199"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    # Resolve relative OUTPUT_DIR values against the current directory
    # so the written path is unambiguous in logs and error messages.
    raw_out_dir = os.environ.get("OUTPUT_DIR", "/output").strip()
    if not raw_out_dir:
        print("gate failure: OUTPUT_DIR is set but empty", file=sys.stderr)
        sys.exit(1)
    out_dir = os.path.abspath(raw_out_dir)
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError as exc:
        print("failed to write %s: %s" % (path, exc), file=sys.stderr)
        sys.exit(1)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
