#!/usr/bin/env python3
"""
Whispers of the Night - shadow enemy sprite generator.

Generates the three Ashenveil quest enemies that had no EnemyData/sprite yet:
shadow_lurker (q02 weak), shadow_guard (q05/q10 mid) and cursed_guard (q07).
Reuses the ComfyUI API helpers from generate.py, removes the background with
rembg so each result is a transparent PNG consistent with the other enemies.
Outputs land in Assets/Sprite/Scene/Character/ as enemy_<name>.png (transparent).

Usage:
  python gen_shadow_enemies.py
  python gen_shadow_enemies.py --only enemy_cursed_guard
  python gen_shadow_enemies.py --no-rembg
"""

import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Character")
WIDTH, HEIGHT = 832, 1216

PREFIX = (
    "masterpiece, best quality, highly detailed, anime visual novel art, "
    "semi-realistic anime style, soft cinematic lighting, painterly rendering, "
)
SUFFIX = (
    ", single character, full body, standing, looking at viewer, plain flat background"
)

SHADOW_LURKER = PREFIX + (
    "a gaunt lurking shadow wraith, emaciated humanoid wrapped in tattered black rags, "
    "hollow glowing pale eyes, hunched sneaking predatory pose, wisps of dark smoke "
    "trailing from its limbs, clawed grasping hands, eerie and unsettling, "
    "dark desaturated palette"
) + SUFFIX

SHADOW_GUARD = PREFIX + (
    "a towering shadow guardian soldier, spectral armored warrior clad in black spiked "
    "plate wreathed in living shadow, glowing cold eyes beneath a horned helm, gripping "
    "a long dark halberd, disciplined imposing guard stance, ominous dark-violet aura"
) + SUFFIX

CURSED_GUARD = PREFIX + (
    "a cursed undead guardian knight, decayed corrupted full plate armor cracked and "
    "rusted, skeletal face inside a battered helm, sickly green-black cursed aura and "
    "chains, wielding a notched broadsword and a broken shield, menacing relentless "
    "posture, grim dark-fantasy"
) + SUFFIX

JOBS = [
    {"name": "enemy_shadow_lurker", "positive": SHADOW_LURKER},
    {"name": "enemy_shadow_guard", "positive": SHADOW_GUARD},
    {"name": "enemy_cursed_guard", "positive": CURSED_GUARD},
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
    ap = argparse.ArgumentParser(description="Generate the three shadow enemy sprites.")
    ap.add_argument("--only", default="", help="comma-separated names")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--keep-raw", action="store_true")
    ap.add_argument("--no-rembg", action="store_true")
    args = ap.parse_args()

    only = {n.strip() for n in args.only.split(",") if n.strip()}
    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0

    for job in JOBS:
        name = job["name"]
        if only and name not in only:
            continue
        graph = build_simple_graph(cfg, job["positive"], name + "_raw", WIDTH, HEIGHT, cfg["negative"])
        try:
            print(f"generating {name} ({WIDTH}x{HEIGHT}) ...")
            imgs = comfy.wait(comfy.queue(graph))
            raw_path = None
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                raw_path = os.path.join(OUT_DIR, img["filename"])
                with open(raw_path, "wb") as fh:
                    fh.write(data)
                print(f"  raw   {img['filename']}")

            if args.no_rembg:
                ok += 1
                continue

            dst = os.path.join(OUT_DIR, name + ".png")
            print(f"  rembg -> {name}.png")
            remove_bg(raw_path, dst)
            if not args.keep_raw and raw_path and os.path.exists(raw_path):
                os.remove(raw_path)
            print(f"  ok    {name}.png (transparent)")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL  {name}: {e}", file=sys.stderr)
            fail += 1

    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
