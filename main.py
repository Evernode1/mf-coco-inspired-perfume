#!/usr/bin/env python3
"""Entry for make.fun bounty u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# An original inspired-by blend from the public notes, beginner-simple.

ENTRY = "Inspired-by blend (10 ml): in a dark glass bottle add 6 ml perfumer's alcohol, then 18 drops bergamot, 10 Sicilian orange, 14 May rose, 8 jasmine, 6 lychee, 10 patchouli, 5 vetiver, 6 vanilla and 8 white musk oils. Cap, roll gently (never shake), rest 7 days in a dark cupboard, rolling daily. Top up with 2 ml distilled water, rest 48 hours, then decant into a spray bottle. Patch-test first; keep off broken skin and out of sunlight."
MAX_CHARS = 800

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
