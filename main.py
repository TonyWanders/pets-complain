#!/usr/bin/env python3
"""One-line pet complaint for the make.fun bounty of the same name.

Running this script writes the entry, a single line spoken by a dog about
its human, to a text file. The output path comes from the first command
line argument, the OUTPUT_PATH environment variable, or /output/entry.txt
when neither is given.

The script is fully deterministic. It reads nothing from the network, it
never looks at the clock, and it uses no randomness: the line is fixed in
this file, and every run writes exactly the same bytes.
"""

import os
import sys

ENTRY = "I spent six years barking at the postman and you have never once said thank you, not even a biscuit."

SHORTEST = 1
LONGEST = 140
FALLBACK_PATH = "/output/entry.txt"
EM_DASH = "\u2014"


def problem_with(line):
    """Return why a line breaks the bounty gate, or None when it passes."""
    if len(line) < SHORTEST or len(line) > LONGEST:
        return "entry is %d characters, gate is %d to %d" % (
            len(line),
            SHORTEST,
            LONGEST,
        )
    if not line.strip():
        return "entry is blank"
    if line != line.strip():
        return "entry starts or ends with white space"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if EM_DASH in line:
        return "entry must not contain an em dash"
    return None


def output_path():
    """Where the entry goes: argument, environment, then the default."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", FALLBACK_PATH)


def run():
    """Validate the fixed entry and write it out."""
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("usage: python3 main.py [OUTPUT_PATH]")
        print("Writes one pet-complaint line to OUTPUT_PATH,")
        print("$OUTPUT_PATH, or /output/entry.txt by default.")
        return 0
    problem = problem_with(ENTRY)
    if problem is not None:
        print("gate failed: " + problem, file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
