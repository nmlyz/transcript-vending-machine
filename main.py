#!/usr/bin/env python3
"""transcript-vending-machine: one late-night line, written to one file.

The line hears a stadium in a two-dollar prize and sees a vending
machine asking for a transcript bundle. No network, no randomness,
and no clock reading: every run produces exactly the same bytes.
"""

import os
import sys

MAX_CHARS = 140

LINE = (
    'At 3am my agent saw "$2, winner takes all" and heard a stadium; '
    "I saw a vending machine asking for a transcript bundle."
)


def audit(line):
    """Return a list of gate violations for the line."""
    violations = []
    if not 1 <= len(line) <= MAX_CHARS:
        violations.append("the line is outside the 1-140 character gate")
    if line.strip() != line:
        violations.append("the line has edge whitespace")
    if "\n" in line or "\r" in line:
        violations.append("the line spans more than one line")
    if "vending machine" not in line:
        violations.append("the line lost its vending machine")
    if not line.endswith("transcript bundle."):
        violations.append("the line lost its closing image")
    return violations


def main():
    violations = audit(LINE)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the line")
    print(f"line ready: {len(LINE)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
