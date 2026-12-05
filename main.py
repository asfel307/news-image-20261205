#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261205.

Copies the pre-rendered entry.png (built at build time by render.py)
into $MAKEFUN_OUTPUT_DIR/entry.png.

Standard library only. No network, no image rendering, no subprocess.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out_dir / "entry.png")


if __name__ == "__main__":
    main()
