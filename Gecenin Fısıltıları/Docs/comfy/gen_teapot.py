#!/usr/bin/env python3
"""
One-off: generate a teapot (çaydanlık) item icon, background removed (transparent),
into Assets/Sprite/Icon/item_teapot_00001_.png — matching the game's item-icon style.

Usage:  python gen_teapot.py   [--no-rembg]
"""

import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon", "item_teapot_00001_.png")
SIZE = 1024

POSITIVE = (
    "fantasy RPG item icon, single centered object emblem, game UI icon, highly detailed, "
    "painterly semi-realistic, soft rim lighting, rich saturated colors, an ornate cozy "
    "ceramic teapot, warm cream and red glaze with a subtle apple motif, gentle wisp of "
    "steam from the spout, polished handle and lid, centered, isolated single object, "
    "plain flat neutral background, no text, no border"
)


def remove_bg(src, dst):
    from rembg import remove
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(remove(data))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-rembg", action="store_true")
    args = ap.parse_args()

    cfg = load_config()
    neg = cfg["negative"] + ", multiple objects, cup, mug, text, watermark, hands, person"
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    graph = build_simple_graph(cfg, POSITIVE, "item_teapot_raw", SIZE, SIZE, neg)
    print("generating teapot icon ...")
    imgs = comfy.wait(comfy.queue(graph))
    if not imgs:
        print("no image returned", file=sys.stderr)
        return 1
    img = imgs[0]
    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    raw = OUT.replace(".png", "_raw.png")
    with open(raw, "wb") as f:
        f.write(data)
    if args.no_rembg:
        os.replace(raw, OUT)
    else:
        print("  rembg -> transparent")
        remove_bg(raw, OUT)
        if os.path.exists(raw):
            os.remove(raw)
    print(f"  wrote {OUT}")
    print("Switch to Unity to import.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
