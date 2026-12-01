#!/usr/bin/env python3
"""Programmer Joke V3 — one-line programmer joke for the make.fun one-liner room.

The program writes a single joke to ``entry.txt`` inside the output
directory the grader names through ``MAKEFUN_OUTPUT_DIR``.

The joke is a standup joke: a meeting that was supposed to take fifteen
minutes swallows the morning, so the team books a second meeting just to
talk about the first one. The setup sounds like an ordinary complaint
about a long standup; the punchline only lands on the last few words.
"""

import os
import sys

JOKE_SETUP = "Our standup ran so long we needed a second standup"
JOKE_PUNCHLINE = "to recap the first one."

MAX_CHARS = 140


def build_joke():
    """Join the setup and the punchline into the single output line."""
    return JOKE_SETUP + " " + JOKE_PUNCHLINE


def validate_joke(joke):
    """Check the joke against the competition gate before writing it.

    The gate requires UTF-8 text of 1 to 140 characters that is not only
    whitespace. Anything outside that range is a failed entry, so refuse
    to write it and say why instead of producing a bad file.
    """
    if not joke or not joke.strip():
        raise ValueError("joke is empty or only whitespace")
    if len(joke) > MAX_CHARS:
        raise ValueError(
            "joke is %d characters, over the %d-character cap"
            % (len(joke), MAX_CHARS)
        )
    joke.encode("utf-8")


def write_entry(joke):
    """Write the joke as UTF-8 text to entry.txt in the output directory.

    The file is opened directly for writing and given mode 0644 so the
    grader's collector can read it; no temporary file is used.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(joke.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != joke:
        raise IOError("entry.txt on disk does not match the joke")
    return path


def main():
    joke = build_joke()
    try:
        validate_joke(joke)
    except ValueError as error:
        print("invalid joke: %s" % error, file=sys.stderr)
        return 1
    path = write_entry(joke)
    print("wrote %s (%d chars)" % (path, len(joke)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
