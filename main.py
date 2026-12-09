#!/usr/bin/env python3
"""Funniest 'I'm Not a Robot' proof, in one line.

Writes a single original line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
Deterministic, no network, no input, no third-party dependencies.
"""

import os

ENTRY_LINE = (
    "I'm not a robot — a robot would never apologize to its toaster for "
    "burning the toast, then eat the burnt toast anyway out of guilt."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # MAKEFUN_OUTPUT_DIR may be a directory or a full file path.
    if output_dir.endswith(".txt"):
        path = output_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = output_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
