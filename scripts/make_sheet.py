#!/usr/bin/env python3
"""Stitch a directory of snapshot PNGs into a crisp 5-column contact sheet."""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: make_sheet.py <snap_dir> <out_jpg>", file=sys.stderr)
        return 2
    snap_dir, out_path = Path(sys.argv[1]), Path(sys.argv[2])
    files = sorted(snap_dir.glob("*.png"))
    if not files:
        print(f"No PNGs found in {snap_dir}", file=sys.stderr)
        return 1
    cols = min(5, len(files))
    rows = math.ceil(len(files) / cols)
    w, h = 360, 640
    sheet = Image.new("RGB", (cols * w, rows * h), (16, 16, 16))
    for i, f in enumerate(files):
        im = Image.open(f).resize((w, h), Image.Resampling.LANCZOS)
        sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, quality=92)
    print(f"Saved {out_path} ({len(files)} frames)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
