#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt: the "employee who never sleeps" sales pitch
punctured by the reality — billed by the hour, hallucinating its
own invoice, and still needing a human to press Enter. One line,
122 characters, no setup, no second line needed. No network, no
dependencies, deterministic.
"""

import os
import sys

TEXT = (
    "Sold as the employee who never sleeps, it bills by the hour, "
    "hallucinates the invoice, and still needs you to press Enter."
)


def main() -> int:
    # The gate accepts 1-160 characters, non-blank only, so refuse to
    # write an invalid entry instead of shipping one.
    if not (1 <= len(TEXT) <= 160) or not TEXT.strip():
        print("error: entry text must be 1-160 non-blank characters", file=sys.stderr)
        return 1
    if "\n" in TEXT:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    # One sentence, not a setup: exactly one terminal stop, at the end.
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    # Read it back and refuse a corrupt write instead of shipping one:
    # the file on disk must be exactly the text we meant to enter.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != TEXT + "\n":
        print("error: entry.txt on disk does not match the entry text", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
