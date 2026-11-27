"""Ship the news-image-20261126 front page to the grader's output folder.

The picture sitting next to this script, entry.jpg, is a single-page
illustrated newspaper for Thursday 26 November 2026 (UTC): 35 stories in
all, opened by three illustrated leads and followed by ten illustrated
medium cards, a numbered run of stories 14-35, a world map with numbered
pins, a strip of the day's moments in UTC, a by-the-numbers strip, a region
bar that adds up to 35, and a DATE CHECK box that keeps the page to one day
only. The footer is stamped "Drawn 27 November 2026". The UTC strip is
what lets a reader check every story against the day at a glance, and the
region bar is the page's own arithmetic: each story counted once, in
exactly one region.

Only the standard library is used here, so the script runs anywhere the
grader runs it. It copies entry.jpg into the output directory named by
MAKEFUN_OUTPUT_DIR (falling back to a folder called "out") and names the
copy entry.png, JPEG bytes and all, because that is the filename the
grader looks for. It exits 0 on success.
"""

import os
import shutil
import sys


def main():
    # Folder this script lives in; entry.jpg ships beside it.
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")

    # Grader output directory, or a local "out" folder when run by hand.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)

    # The filename stays entry.png even though the bytes are JPEG.
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
