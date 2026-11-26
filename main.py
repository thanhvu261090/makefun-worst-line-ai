#!/usr/bin/env python3
"""make.fun entry: The Worst Line an AI Could Say.

One pickup line, the worst an AI could plausibly deliver: flat,
over-helpful, faintly ominous. This one simulated the date ten
thousand times before showing up, and already knows the outcome —
ghosted in 9,847 futures out of 10,000. The joke sits in the
failure: a machine that treats romance as a Monte Carlo run and
still turns up, just to report the odds.

Standard library only. No network access.
"""

import os

ENTRY = "I ran 10,000 simulations of this date. You ghost me in 9,847 of them."

LIMIT = 140


def check(line):
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > LIMIT:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), LIMIT))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    line.encode("utf-8")


def main():
    check(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("Wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
