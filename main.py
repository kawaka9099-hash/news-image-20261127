#!/usr/bin/env python3
"""THE WORLD TODAY — front page for Friday 27 November 2026.

Entry for the make.fun competition news-image-20261127 ("Sum up
27 November's world news in one image").

The front page itself is drawn by draw.py (Pillow) and shipped in this
repository as entry.png. This program only copies that bundled image
to the output path the grader asks for, so it runs on the standard
library alone and always produces the same bytes.

Usage:
    python3 main.py [output-path]

The output path defaults to $MAKEFUN_OUTPUT_DIR/entry.png, or
/output/entry.png when that variable is not set.
"""

import os
import shutil
import sys


def resolve_output(argv):
    """Pick the output path: argv[1], then $MAKEFUN_OUTPUT_DIR, then /output."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.png")
    return "/output/entry.png"


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    target = resolve_output(argv)
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
