#!/usr/bin/env python3
"""
Generate the story-quest location backgrounds (Ashenveil q01-q11 narrative places
that had no dedicated art). Full opaque backgrounds (no rembg), each with a clear
foreground floor so dialogue characters stand grounded. Output to
Assets/Sprite/Scene/Background/bg_<name>.png.
"""
import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
WIDTH, HEIGHT = 1216, 832

PREFIX = (
    "masterpiece, best quality, highly detailed, painterly semi-realistic anime "
    "visual novel background, soft cinematic lighting, "
)
SUFFIX = (
    ", wide open flat foreground floor or ground to stand on, eye-level view, "
    "empty scene, no people, no characters"
)

JOBS = [
    ("bg_maren_kitchen", "a cozy rustic cottage kitchen, a stone hearth fireplace with a hanging copper kettle and a pot of brewing apple tea, wooden shelves with herbs and jars, warm firelight, wooden plank floor"),
    ("bg_apple_garden", "a peaceful cottage garden with a large apple tree heavy with red apples, a low wooden fence, flower beds, a stone path, soft daylight, grassy ground"),
    ("bg_blacksmith_home", "a humble blacksmith's home interior, a small brick forge and an anvil, hammers and tongs on the wall, a worktable, dim warm light, stone floor"),
    ("bg_baker_home", "a village baker's home interior, a large brick bread oven, loaves of bread on a wooden rack, flour sacks, warm light, wooden floor"),
    ("bg_healer_home", "a village healer's home interior, hanging bundles of dried herbs, shelves of remedy bottles, mortar and pestle on a table, soft candlelight, wooden floor"),
    ("bg_village_fields", "rural village outskirts, open farmland fields of wheat, a dirt path, distant cottages and rolling hills, soft overcast daylight, grassy ground"),
    ("bg_village_square", "a small medieval village square, an old weathered stone fountain in the center, timber-framed houses around, cobblestone ground"),
    ("bg_barn", "an old wooden barn interior, stacked hay bales and wooden crates, a packed-dirt floor, soft light through the planks, rustic"),
    ("bg_village_mill", "a village watermill beside a stream, a large wooden water wheel, a stone and timber building, grassy bank, soft daylight, a ground path"),
    ("bg_cave", "a dark damp rocky cave interior, jagged stone walls, faint cold blue light, scattered boulders, a flat stone floor, ominous"),
    ("bg_church_ruins", "an old ruined stone chapel interior, crumbling arches and broken pillars, overgrown ivy, shattered stained glass window, moody light, cracked stone floor"),
    ("bg_village_gate", "a medieval village entrance gate at night, a wooden gate in a stone wall, a dirt road leading in, a hanging lantern, moonlight, ground road"),
    ("bg_forest", "a sunlit woodland forest clearing, tall trees and wild apple trees heavy with red apples, dappled golden light through leaves, a soft grassy mossy forest floor, a winding dirt path, peaceful"),
]


def main():
    cfg = load_config()
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    args = ap.parse_args()
    only = {n.strip() for n in args.only.split(",") if n.strip()}

    neg = cfg["negative"] + ", people, characters, person, figure, crowd, watermark, text"
    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0

    for name, theme in JOBS:
        if only and name not in only:
            continue
        positive = PREFIX + theme + SUFFIX
        graph = build_simple_graph(cfg, positive, name + "_regen", WIDTH, HEIGHT, neg)
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            if not imgs:
                print(f"  no image for {name}", file=sys.stderr)
                fail += 1
                continue
            img = imgs[0]
            data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
            dst = os.path.join(OUT_DIR, name + ".png")
            with open(dst, "wb") as f:
                f.write(data)
            print(f"  ok {name}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1

    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
