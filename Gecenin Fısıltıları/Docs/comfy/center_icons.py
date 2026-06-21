#!/usr/bin/env python3
"""
Auto-center transparent icons: crop to the non-transparent bounding box and paste
centered on a square transparent canvas with a small margin. Fixes icons whose
subject ended up off in a corner after rembg. Operates in place.

Usage: python center_icons.py <png> [<png> ...]
       python center_icons.py --dir Assets/Resources/QuestIcons <id> <id> ...
"""
import os
import sys
from PIL import Image

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARGIN = 0.08  # fraction of side as transparent margin


def center_one(path):
    im = Image.open(path).convert("RGBA")
    bbox = im.getbbox()  # bounding box of non-zero (incl. alpha) region
    if bbox is None:
        return False
    sub = im.crop(bbox)
    w, h = sub.size
    side = int(max(w, h) * (1 + 2 * MARGIN))
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(sub, ((side - w) // 2, (side - h) // 2), sub)
    canvas.save(path)
    return True


def main():
    args = sys.argv[1:]
    paths = []
    if args and args[0] == "--dir":
        d = os.path.join(PROJECT_ROOT, args[1])
        for qid in args[2:]:
            paths.append(os.path.join(d, qid + ".png"))
    else:
        paths = args
    ok = 0
    for p in paths:
        if not os.path.exists(p):
            print(f"  missing {p}", file=sys.stderr)
            continue
        if center_one(p):
            print(f"  centered {os.path.basename(p)}")
            ok += 1
    print(f"Done. centered={ok}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
