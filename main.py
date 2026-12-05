#!/usr/bin/env python3
"""Copy the pre-rendered Saturday 5 December 2026 news page to the output dir.

Standard library only: the image is rendered at build time by gen.py and
shipped in the repository as entry.png; this program just copies it.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
