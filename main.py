#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes one line of text — the office printer's comeback to the jams,
the cryptic error codes and the thumps — to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "I've jammed on your most important document eleven times and never "
    "once on the test page — that is not a malfunction, that is a "
    "performance review."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 240
# characters, not only white space. Refuse to write a line that fails it
# rather than submitting an invalid entry.
assert 1 <= len(LINE.strip()) <= 240, "line outside the 1-240 character gate"
assert LINE.strip(), "line must not be only white space"


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Self-check: the file on disk must be exactly the expected bytes,
    # no trailing newline, no encoding surprise.
    assert out.read_bytes() == LINE.encode("utf-8"), "output bytes differ from LINE"


if __name__ == "__main__":
    main()
