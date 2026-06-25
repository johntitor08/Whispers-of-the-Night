#!/usr/bin/env python3
"""
Whispers of the Night - enemy combat-sprite generator.

The story enemies (Goblin/Skeleton/Walknut/Fenrir) already have ComfyUI sprites
with their backgrounds removed. This one-off fills the two that were still
missing an EnemyData.sprite: the Day-2 raid "Orc Raider" and the boss "Voss".

It reuses the ComfyUI API helpers from generate.py, then removes the background
with rembg so the result is a transparent PNG consistent with the other enemies.
Outputs land in Assets/Sprite/Scene/Character/ as <name>.png (transparent).

Usage:
  python generate_enemies.py            # generate both, remove bg
  python generate_enemies.py --only enemy_voss
  python generate_enemies.py --keep-raw # also keep the opaque source PNG
  python generate_enemies.py --no-rembg # skip background removal (raw only)
"""

import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Character")
WIDTH, HEIGHT = 832, 1216

# Voss must MATCH the canonical STORY sprite char_voss_00001_ (guid 5d4a050c...), which the
# 28 story dialogue nodes display: a striking gothic WOMAN, not the old male combat sprite.
VOSS = (
    "1girl, woman, adult woman, female, "
    "masterpiece, best quality, highly detailed, anime visual novel art, "
    "semi-realistic anime style, soft cinematic lighting, painterly rendering, "
    "tall elegant striking woman, pale skin, long straight flowing white hair with a black "
    "streak, cold crimson eyes, faint cruel composed smile, a wide-brimmed cavalier hat, "
    "crimson-red top and white underside brim, sleek black high-collared bodysuit, a long "
    "dark coat with deep crimson-red lining draped over the shoulders, black gloves, black "
    "leggings, heeled boots, holding a white wax-sealed ledger book, cold elegant gothic "
    "femme-fatale villain, composed authoritative posture, very high contrast, single "
    "character, full body, standing, looking at viewer, plain flat background"
)

# New prompt - the Day-2 raid brute, styled to match the game's dark-fantasy enemies.
ORC = (
    "masterpiece, best quality, highly detailed, anime visual novel art, "
    "semi-realistic anime style, soft cinematic lighting, painterly rendering, "
    "hulking orc raider warrior, muscular grey-green skin, tusked snarling face, "
    "crude scavenged plate and leather armor, spiked pauldrons, war paint, "
    "gripping a heavy notched cleaver axe, aggressive menacing battle stance, "
    "battle-worn scars, dark earthy palette, single character, full body, standing, "
    "looking at viewer, plain flat background"
)

JOBS = [
    {"name": "enemy_orc_raider", "positive": ORC},
    {"name": "enemy_voss", "positive": VOSS},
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
    ap = argparse.ArgumentParser(description="Generate the two missing enemy sprites.")
    ap.add_argument("--only", default="", help="comma-separated names (enemy_voss,enemy_orc_raider)")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--keep-raw", action="store_true", help="keep the opaque source PNG too")
    ap.add_argument("--no-rembg", action="store_true", help="skip background removal")
    args = ap.parse_args()

    only = {n.strip() for n in args.only.split(",") if n.strip()}
    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0

    for job in JOBS:
        name = job["name"]
        if only and name not in only:
            continue
        neg = cfg["negative"]
        if name == "enemy_voss":
            neg = "1boy, man, male, masculine, beard, stubble, short hair, broad shoulders, " + neg
        graph = build_simple_graph(cfg, job["positive"], name + "_raw", WIDTH, HEIGHT, neg)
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
    if ok:
        print("Switch to Unity to import; assign each PNG to its EnemyData.sprite.")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
