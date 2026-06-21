#!/usr/bin/env python3
"""
Regenerate the Templeborn Archives background (Maren's day2+ scene background)
WITH a clear flat foreground floor, so the dialogue character stands grounded
instead of floating over the old misty/desk-blocked foreground.

Overwrites Assets/Sprite/Scene/Background/bg_templeborn_archives_00001_.png in place,
so the existing scenario DialogueNode sprite reference stays valid.
"""

import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background",
                   "bg_templeborn_archives_00001_.png")
WIDTH, HEIGHT = 1216, 832

POSITIVE = (
    "masterpiece, best quality, highly detailed, painterly semi-realistic anime "
    "visual novel background, soft cinematic candle lighting, grand gothic templeborn "
    "archive hall interior, tall dark carved wood bookshelves lining the side walls, "
    "a tall arched stained glass window glowing softly at the far back, ornate stone "
    "columns, warm reverent sacred atmosphere, deep one-point perspective, "
    "wide open polished stone tile floor filling the entire foreground, clear flat empty "
    "ground in front, unobstructed foreground floor, eye-level view, "
    "empty room, no people, no characters"
)


def main():
    cfg = load_config()
    neg = cfg["negative"] + (
        ", fog, mist, smoke, haze, clouds on floor, clutter in foreground, "
        "large desk in center foreground, table blocking the floor, lectern in front, "
        "people, characters, person, figure, watermark, text"
    )
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    graph = build_simple_graph(cfg, POSITIVE, "bg_templeborn_archives_regen", WIDTH, HEIGHT, neg)
    print("generating Templeborn Archives bg (with floor) ...")
    imgs = comfy.wait(comfy.queue(graph))
    if not imgs:
        print("no image returned", file=sys.stderr)
        return 1
    img = imgs[0]
    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    print(f"  overwrote {OUT}")
    print("Switch to Unity to reimport.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
