#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for "The Dog Reviews the Mailman" (make.fun).

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt. Pure standard library; no network, no input.
"""

import os
import sys

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 \u2014 Different man, same uniform, thinks the hat "
    "fools me. I ID by smell, Kevin. I noticed. I always notice."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> int:
    text = LINE
    # Gate self-check: UTF-8 text of 1..MAX_CHARS characters, not blank.
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        print("entry text fails the gate", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
