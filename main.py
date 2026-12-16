#!/usr/bin/env python3
"""Write the missed-9-AM-call excuse to entry.txt.

The line: Join was clicked at 8:59, the laptop picked that
moment to update itself, and its "4 minutes remaining"
estimate stretched to 19 minutes. Short enough to send
as-is, specific enough to sting, and clear of the worn
alarm-clock / traffic / overslept standards.
"""

import os
import sys
from pathlib import Path

EXCUSE = (
    "Sorry — I clicked Join at 8:59 and my laptop chose that "
    "second for updates: '4 minutes remaining' for 19 minutes."
)
GATE_MAX = 120


def output_dir(argv):
    """--out-dir wins, then $MAKEFUN_OUTPUT_DIR, else /output."""
    if "--out-dir" in argv:
        return Path(argv[argv.index("--out-dir") + 1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate(text):
    """Gate mirror: 1-120 chars, one line, not only whitespace."""
    if not text.strip():
        raise SystemExit("excuse is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    if len(text) > GATE_MAX:
        raise SystemExit(f"excuse is {len(text)} chars, gate is {GATE_MAX}")
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    folder = output_dir(argv)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(EXCUSE), encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
