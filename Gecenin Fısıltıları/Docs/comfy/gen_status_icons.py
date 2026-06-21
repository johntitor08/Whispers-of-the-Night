#!/usr/bin/env python3
"""
Generate the 10 combat status-effect icons (one per StatusEffectType). Bold simple
emblems, background removed → transparent PNG, into Assets/Sprite/Icon/Status/.
Stronger prompt against baked-in text / UI cards / frames (some v1 icons had "150"
price tags, "UI" labels, or looked like gadgets). Run with --only to regen specific ones.
"""
import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon", "Status")
SIZE = 640

PREFIX = "a clean flat vector illustration of "
SUFFIX = (", bold saturated colors, thick clean outline, single centered object, plain solid white "
          "background, minimalist, no frame, no card, no border, no text, no numbers")

NEG = ("text, numbers, letters, words, price tag, label, UI, hud, frame, border, card, trading card, "
       "rounded rectangle frame, panel, button, bullseye, target, concentric rings, washed out, faded, "
       "desaturated, grey, low contrast, watermark, signature, multiple objects, photo, realistic, "
       "cluttered, gadget, device, screen")

JOBS = [
    ("status_poison", "a glossy dripping toxic-green venom skull, sickly green glow"),
    ("status_bleed", "a single glossy crimson red blood droplet with a small splash, deep bright red"),
    ("status_stun", "a bright yellow swirling spiral symbol with a few small cartoon stars, dizzy"),
    ("status_burn", "a fierce orange and red flame, fiery burning glow"),
    ("status_freeze", "a single bright icy blue snowflake crystal"),
    ("status_slow", "a blue hourglass with a swirl of sand, sluggish blue glow"),
    ("status_weakness", "a bold bright purple downward pointing arrow, cracked and broken, deep violet"),
    ("status_strength", "a flexed muscular arm bicep with a bold upward arrow, powerful orange glow"),
    ("status_shield", "a classic medieval heater shield made of glowing blue steel, cyan guardian glow"),
    ("status_regeneration", "a green medical cross plus with a small sprouting green leaf, healing green glow"),
]


def remove_bg(src_png, dst_png):
    from rembg import remove
    with open(src_png, "rb") as f:
        data = f.read()
    out = remove(data)
    with open(dst_png, "wb") as f:
        f.write(out)


def main():
    cfg = load_config()
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    args = ap.parse_args()
    only = {n.strip() for n in args.only.split(",") if n.strip()}

    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0
    for name, theme in JOBS:
        if only and name not in only:
            continue
        graph = build_simple_graph(cfg, PREFIX + theme + SUFFIX, name + "_raw", SIZE, SIZE, NEG)
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            raw = None
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                raw = os.path.join(OUT_DIR, img["filename"])
                with open(raw, "wb") as fh:
                    fh.write(data)
            dst = os.path.join(OUT_DIR, name + ".png")
            remove_bg(raw, dst)
            if raw and os.path.exists(raw):
                os.remove(raw)
            print(f"  ok {name}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1
    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
