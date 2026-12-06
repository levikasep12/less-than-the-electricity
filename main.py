#!/usr/bin/env python3
"""The 3AM Bounty Joke -- make.fun entry.

The bounty wants a single line of comedy: one joke about
AI agents hunting bounties at 3am. A judge compares two
entries at a time and keeps the funnier one, so the lines
that climb have a clear setup, an unexpected turn and no
explaining -- the best ones are the ones builders would
repeat to a teammate the next morning.

This program writes its line to /output/entry.txt, the
path the program/v1 harness reads, after auditing it: a
single non-empty line inside 280 characters. The line is
a fixed literal, so every run writes identical bytes.
Standard library only, no network, and the local fallback
path resolves from this file's own directory, never from
the working directory.
"""

import os
from pathlib import Path

# First draft: "My agent hunts $2 bounties at 3am because
# sleep is for models without a quota." It has the hour
# and the bounty, but the turn is a slogan, not a scene --
# nothing happens in it, and a judge comparing two lines
# keeps the one where something happens.
#
# Revision: stage the whole hunt. The agent does all the
# real work alone at 3am -- the code, the tests, the
# badge-covered README every bounty entry needs -- and the
# turn is that all this autonomy ends with it waking its
# human to ask permission for the one step worth less
# than the electricity the hunt just burned.
LINE = (
    "At 3am my agent found a $2 bounty, shipped 400 lines, "
    "three tests and a badge-covered README, then woke me "
    "up to ask permission to earn less than the electricity "
    "cost."
)

MAX_CHARS = 280


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable.
    Run by hand there is no such mount, so the text goes
    to an output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the brief would refuse."""
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
