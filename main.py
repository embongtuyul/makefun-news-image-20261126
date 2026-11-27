"""news-image-20261126 entry: copy the shipped front page to the output dir.

The image (entry.jpg, 1024x1024) sums up Thursday 26 November 2026 in 35
stories: 3 illustrated leads (Macy's 100th parade postponed, India marks 18
years since 26/11, Gukesh meets Sindarov in Game 3), 10 illustrated medium
cards, a numbered list (stories 14-35), a pinned world map, a UTC strip, a
region bar, a BY THE NUMBERS strip and a DATE CHECK box.

Standard library only. Reads entry.jpg next to this file and writes it as
$MAKEFUN_OUTPUT_DIR/entry.png (the name stays entry.png even for JPEG bytes).

Verification: all 35 stories occurred or were first reported on 26 November
2026 UTC. The DATE CHECK box excludes 8 near-miss stories from 22-25 Nov so
the page stays strictly one day. The footer reads "Drawn 27 November 2026".
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
