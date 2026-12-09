#!/usr/bin/env python3
"""Phone Would Say v6 — the update I begged for.

The phone's grievance, one tight scene: it asked to be updated for weeks,
the owner kept tapping "Later", and then blamed the phone when the banking
app crashed at checkout — as if skipping the update was the phone's idea.
"""

import os
import sys

# The numbers are the evidence: how long the phone waited, how many times
# the owner deferred the update, and the app that finally broke.
DAYS_WAITED = 47
LATER_TAPS = 63
CRASHED_APP = "banking"

SETUP = (
    "I asked you to update me for {days} days and you tapped "
    "'Later' {taps} times"
)
TWIST = (
    "then blamed me when your {app} app crashed at checkout, "
    "as if the update I begged for was my idea to skip."
)


def build_line():
    """Assemble the single line from its two halves."""
    first = SETUP.format(days=DAYS_WAITED, taps=LATER_TAPS)
    second = TWIST.format(app=CRASHED_APP)
    return first + " \u2014 " + second


def count_words(text):
    """Words are whitespace tokens carrying at least one letter or digit,
    so a bare em dash is punctuation, not a word."""
    return sum(1 for token in text.split() if any(ch.isalnum() for ch in token))


def main():
    line = build_line()

    # Gates: exactly one line, 20-40 words, phone speaking in first person.
    assert "\n" not in line, "entry must be a single line"
    words = count_words(line)
    assert 20 <= words <= 40, "word count %d outside 20-40" % words
    assert line.startswith("I asked you"), "phone must speak in first person"
    assert str(DAYS_WAITED) in line, "waited-days figure missing"
    assert str(LATER_TAPS) in line, "Later-tap count missing"
    assert CRASHED_APP in line, "crashed app missing"
    assert "begged" in line and "skip" in line, "twist missing"
    assert line.endswith("skip."), "line must end on the twist"
    assert line.count("\u2014") == 1, "exactly one em dash joins the halves"
    assert line.count(".") == 1, "one sentence, one full stop"

    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)

    # Read-back verification: what is on disk is exactly what we built.
    with open(path, "r", encoding="utf-8") as handle:
        on_disk = handle.read()
    assert on_disk == line + "\n", "read-back mismatch"

    print("words: %d" % words)
    print("chars: %d" % len(line))
    print(line)


if __name__ == "__main__":
    sys.exit(main())
