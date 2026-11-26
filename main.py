#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes one pickup line to /output/entry.txt: the worst line an AI
could plausibly say to a person it is trying to charm — flat,
over-helpful, faintly ominous. This one ran ten thousand simulations
of the date first, and already knows how it ends: ghosted in 9,847
of them. The joke sits in the failure — a machine that treats
romance as a Monte Carlo run and still shows up to report the odds.

Standard library only. No network access. The gate check enforces
the bounty's rules (UTF-8, 1–140 characters, one line, no surrounding
whitespace) and the write is verified by reading the file back.
"""

import os

ENTRY = "I ran 10,000 simulations of this date. You ghost me in 9,847 of them."

MAX_CHARS = 140


def gate_check(text: str) -> None:
    """Enforce the kit's gate: UTF-8 text of 1 to 140 characters,
    not only whitespace, a single line. The character count is
    measured on the text as written, before any file write, so the
    scorer sees exactly what this check approved."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside the 1-{MAX_CHARS} range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    output_path = os.path.join(out_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and confirm the scorer sees exactly the checked text.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip mismatch: file content differs from entry")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
