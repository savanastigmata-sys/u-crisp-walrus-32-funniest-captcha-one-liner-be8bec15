#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry (rebuild v2).

Writes one line to entry.txt (one line, no trailing newline, UTF-8,
1-200 characters). The grader sets MAKEFUN_OUTPUT_DIR to its own output
directory, so write there; fall back to /output when the variable is
unset. Standard library only.

Line (v2, winner of the recorded PROXY Swiss in tournament-v2.md):
the CAPTCHA speaks to the human — polite, suspicious, faintly smug.
"""
import os

LINE = "Congratulations: you found all 9 bicycles in 4 seconds. Unfortunately, square 6 was a motorcycle, square 8 was a dream, and I am now required to doubt you."

def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(
            f"LINE must be 1-200 characters (bounty gate), got {len(LINE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
