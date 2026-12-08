#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line to entry.txt (one line, no trailing newline, UTF-8,
1-200 characters). In the grader sandbox the harness reads /output/entry.txt,
so write there when /output exists; otherwise write beside this script.
Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "I asked for bicycles. You clicked a bus. We need to talk, human."

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "entry.txt")]
    out_dir = "/output"
    if os.path.isdir(out_dir):
        targets.append(os.path.join(out_dir, "entry.txt"))
    for path in targets:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()
