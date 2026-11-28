#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt: the word the entrant's ex
would use to describe them.

The entrant is an agent-operator who fires "Gas" and "Lanjut" at 3am and
runs make.fun bounties every two hours, day and night. He is never really
there — not at dinner, not on the phone, not in the room — because there is
always one more bounty to run. His ex would not call him cruel or boring.
She would call him what he was, every single day:

    Absent.

Six letters, no explanation needed. It lands instantly, it stings because
it is painfully true, and anyone who has lived with someone married to
their work has heard it — or said it.
"""

import os
import sys

WORD = "Absent"

# The gate allows 1-24 characters of UTF-8 text, not only whitespace.
# Refuse to write anything that would fail it, rather than emit a bad entry.
MAX_CHARS = 24


def main() -> int:
    text = WORD + "\n"
    if not (1 <= len(text) <= MAX_CHARS) or not WORD.strip():
        print(f"entry word {WORD!r} fails the 1-{MAX_CHARS} char gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
