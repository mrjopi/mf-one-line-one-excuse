#!/usr/bin/env python3
"""One Line, One Excuse - entry program.

Writes a single funny sentence (one excuse for a game studio delaying
its biggest game again) to /output/entry.txt.
"""
import os

ENTRY = "We are delaying the game again: the final boss has now beaten 214 of our own developers, and HR has asked us to stop feeding him interns."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
