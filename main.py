#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (113 characters) to /output/entry.txt.

Entry: My Roomba ate my car keys at 6:47, then swallowed the spare —
I'm late because my vacuum is holding them hostage.

Champion gate:
  1. Hyper-specific scene: a Roomba eating car keys at 6:47.
  2. Concrete numbers/objects: 6:47, car keys, the spare, the vacuum.
  3. Turn in the final clause: the chain keeps escalating — keys eaten,
     spare swallowed, vacuum now holding them hostage (deadpan verdict +
     one concrete image, in the style of the winning "load-bearing typo"
     paradox + payoff).
"""

import os
import sys

# The em dash (\u2014) counts as 1 character but 3 bytes in UTF-8, so the
# 120-character limit is still safe (113 chars total, well under the cap).
ENTRY = (
    "My Roomba ate my car keys at 6:47, then swallowed the spare "
    "\u2014 I'm late because my vacuum is holding them hostage."
)


def validate(text):
    """Self-check before writing: exactly one line, 1-120 chars, non-blank."""
    assert isinstance(text, str), "entry must be str"
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), (
        "entry must not have leading/trailing whitespace: the judge counts "
        "edge spaces as characters, which would corrupt the 120-char count"
    )
    assert "\n" not in text and "\r" not in text, "entry must be exactly one line"
    n = len(text)
    assert 1 <= n <= 120, "entry must be 1-120 characters, got %d" % n
    assert not text.endswith("\n"), "entry must have no trailing newline"
    return n


def main():
    n = validate(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stderr.write("wrote %d characters to %s\n" % (n, out_path))


if __name__ == "__main__":
    main()
