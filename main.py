#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner -- make.fun bounty entry.

Writes one short line to /output/entry.txt: the funniest text a grandpa
would send, at most 200 characters.

The line:
    Grandma hid my hearing aids again, so I just nod at everyone now,
    and honestly we have never got on better.

Why it works, word by word:
  * "again" does the heavy lifting up front -- this is not an incident,
    it is a long marriage with a running bit, and the reader is dropped
    straight into the family group chat.
  * "so I just nod at everyone now" is the small confusion made into a
    policy: a grandpa solution that is lazy, cheerful and completely
    unworkable, delivered as if it were common sense.
  * The twist lands last, where a punchline belongs: the hearing loss
    that should be the problem turns out to be the secret of the
    marriage. "Honestly" is the confiding grandpa aside, and "never
    got on better" reframes every nod as accidental harmony.
  * Nothing is explained and nothing pads. There is no setup about age,
    no joke-shop wording, and no length for its own sake -- it reads
    like a message typed with one finger and sent without rereading.
"""

import os
import string
import sys

# The entry. One line, printable ASCII, well under the 200-char gate.
ENTRY = (
    "Grandma hid my hearing aids again, so I just nod at everyone now, "
    "and honestly we have never got on better."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Fail loudly if the line would not pass the gate or reads badly."""
    assert isinstance(text, str) and text, "entry must be non-empty text"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    # One line only: no newline, carriage return or tab anywhere.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "\t" not in text, "entry must not contain tabs"
    # Printable ASCII only, so the UTF-8 gate can never trip on encoding.
    printable = set(string.printable) - set("\t\n\r\x0b\x0c")
    assert all(ch in printable and 32 <= ord(ch) <= 126 for ch in text), (
        "entry must be printable ASCII"
    )
    # Tidy spacing: no leading/trailing space, no double spaces.
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    # Punctuation craft: one calm sentence, no stuttered marks ("..",
    # ",,", "!!") and no space before a comma or full stop -- a grandpa
    # text is casual, but it is not careless. Exactly one sentence-
    # ending full stop, at the very end, keeps the punchline landing
    # as a single breath rather than a run of fragments.
    for mark in (".", ",", "!", "?", ";", ":"):
        assert mark * 2 not in text, f"entry must not contain double punctuation {mark * 2!r}"
        assert f" {mark}" not in text, f"entry must not have a space before {mark!r}"
    assert text.endswith(".") and text.count(".") == 1, (
        "entry must be one sentence ending in a single full stop"
    )
    # Word-count bounds: long enough to set up the twist, short enough
    # to read as a text rather than a story. Guards against a future
    # edit quietly bloating (or gutting) the joke while staying
    # under the character gate.
    words = text.split()
    assert 8 <= len(words) <= 35, f"entry is {len(words)} words, want 8-35 for a one-liner"
    assert all(word.strip(".,!?;:") for word in words), "entry must not contain bare punctuation words"
    # It must survive a UTF-8 round trip byte for byte.
    assert text.encode("utf-8").decode("utf-8") == text


def main() -> int:
    check_entry(ENTRY)

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Write exactly the line -- no trailing newline to argue about.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Round-trip: read it back and prove the file holds the same line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == ENTRY, "read-back does not match the entry"
    check_entry(written)

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}:")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
