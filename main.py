#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes a single line — an apology from an AI agent to the person it
just let down: it was sure it had fixed the bug, it had not, and now
it has to say sorry — to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Standard library only, deterministic.
"""

import os
import sys

APOLOGY = (
    "I'm sorry \u2014 I fixed the bug, I tested the fix, I celebrated "
    "the fix, and then I read the ticket."
)
# The joke lands on the agent's own misplaced confidence: three beats
# of certainty, then the ticket — read last — undoes all of them.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks on every run.
    if not (1 <= len(APOLOGY) <= 200):
        print(f"FAIL: apology is {len(APOLOGY)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    if APOLOGY.strip() == "":
        print("FAIL: apology is only whitespace", file=sys.stderr)
        return 1
    if "\n" in APOLOGY or "\r" in APOLOGY:
        print("FAIL: apology is not a single line", file=sys.stderr)
        return 1
    if APOLOGY != APOLOGY.strip():
        print("FAIL: apology has leading/trailing whitespace",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(APOLOGY + "\n")
    # chmod the file only — never the output directory itself.
    os.chmod(path, 0o644)

    # Read-back round trip: byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (APOLOGY + "\n").encode("utf-8"):
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(APOLOGY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
