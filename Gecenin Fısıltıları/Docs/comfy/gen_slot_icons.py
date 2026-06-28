#!/usr/bin/env python3
"""
Equipment-slot empty placeholder silhouettes (EquipmentSlotUI.emptySprite), shown in
empty gear slots so the player sees what goes where. rembg transparent, saved to
Assets/Sprite/Icon/Slots/slot_<type>.png.

Usage: python gen_slot_icons.py
"""
import argparse, os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon", "Slots")
SIZE = 256
PRE = ("minimal clean equipment slot placeholder icon, single centered object silhouette, "
       "soft muted desaturated gray, flat simple game UI icon, subtle, ")
SUF = ", centered, isolated single object, plain flat neutral background, no text, no border"

JOBS = [
    ("slot_helmet", "a knight's helmet"),
    ("slot_shield", "a round wooden and iron shield"),
    ("slot_armor", "a chest body armor breastplate / tunic"),
    ("slot_boots", "a pair of leather boots"),
    ("slot_weapon", "a sword"),
    ("slot_accessory", "a ring with a gemstone"),
]


def remove_bg(src, dst):
    from rembg import remove
    with open(src, "rb") as f:
        d = f.read()
    with open(dst, "wb") as f:
        f.write(remove(d))


def main():
    cfg = load_config()
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    a = ap.parse_args()
    only = {n.strip() for n in a.only.split(",") if n.strip()}
    comfy = Comfy(a.host)
    os.makedirs(OUT, exist_ok=True)
    ok = fail = 0
    for name, theme in JOBS:
        if only and name not in only:
            continue
        graph = build_simple_graph(cfg, PRE + theme + SUF, name + "_raw", SIZE, SIZE, cfg["negative"])
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            raw = None
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                raw = os.path.join(OUT, img["filename"])
                with open(raw, "wb") as fh:
                    fh.write(data)
            remove_bg(raw, os.path.join(OUT, name + ".png"))
            if raw and os.path.exists(raw):
                os.remove(raw)
            print(f"  ok {name}.png")
            ok += 1
        except Exception as e:
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1
    print(f"Done. ok={ok} fail={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
