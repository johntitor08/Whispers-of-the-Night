#!/usr/bin/env python3
"""
Whispers of the Night - map location marker icons.

One unique themed marker per quest-travel location (the q02-q11 map icons were all
clones of the Town marker). Background removed with rembg, saved as transparent PNGs
into Assets/Sprite/Icon/MapMarkers/marker_<location>.png. A Unity-side script then
assigns each to the matching SceneEvent map-icon child Image.

Usage:
  python gen_map_markers.py
  python gen_map_markers.py --only blacksmith_home
  python gen_map_markers.py --no-rembg
"""

import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon", "MapMarkers")
SIZE = 512

PREFIX = (
    "fantasy RPG world-map location marker icon, single centered emblem of a place, "
    "clean game UI map pin, highly detailed, painterly semi-realistic, soft rim lighting, "
    "rich saturated colors, "
)
SUFFIX = ", centered, isolated single emblem, plain flat neutral background, no text, no border"

# key matches the bg location name without the 'bg_' prefix (travelToLocation = bg_<key>)
JOBS = [
    ("blacksmith_home", "a blacksmith's anvil with a hammer resting on it, glowing orange forge embers"),
    ("baker_home", "a golden braided loaf of bread beside a wheat sheaf, warm tones"),
    ("healer_home", "a stone mortar and pestle with fresh green healing herbs"),
    ("village_fields", "a sunlit golden wheat farmland field under a bright sky"),
    ("village_square", "an ornate weathered stone village fountain with flowing water"),
    ("barn", "a rustic red wooden barn with a stack of hay bales"),
    ("village_mill", "a wooden watermill water wheel beside a stream"),
    ("cave", "a dark jagged rocky cave entrance in a hillside, faint cold blue glow"),
    ("church_ruins", "a ruined gothic stone chapel archway overgrown with ivy"),
    ("village_gate", "a wooden village gate set in a stone wall with a hanging lantern at night"),
    ("voss_stall", "a merchant market stall with a striped awning and wooden crates of goods"),
    ("voss_warehouse", "a large grim stone warehouse building with a big iron-banded door"),
    ("maren_kitchen", "a cozy stone hearth with a hanging copper kettle, warm firelight"),
    ("apple_garden", "a lush apple tree heavy with bright red apples"),
    ("forest", "a cluster of tall lush green woodland trees with a wild red-apple tree among them"),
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
    ap = argparse.ArgumentParser(description="Generate map location markers.")
    ap.add_argument("--only", default="", help="comma-separated location keys")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--keep-raw", action="store_true")
    ap.add_argument("--no-rembg", action="store_true")
    args = ap.parse_args()

    only = {n.strip() for n in args.only.split(",") if n.strip()}
    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0

    for key, theme in JOBS:
        if only and key not in only:
            continue
        positive = PREFIX + theme + SUFFIX
        graph = build_simple_graph(cfg, positive, "marker_" + key + "_raw", SIZE, SIZE, cfg["negative"])
        try:
            print(f"generating marker_{key} ({SIZE}x{SIZE}) ...")
            imgs = comfy.wait(comfy.queue(graph))
            raw_path = None
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                raw_path = os.path.join(OUT_DIR, img["filename"])
                with open(raw_path, "wb") as fh:
                    fh.write(data)

            if args.no_rembg:
                ok += 1
                continue

            dst = os.path.join(OUT_DIR, "marker_" + key + ".png")
            remove_bg(raw_path, dst)
            if not args.keep_raw and raw_path and os.path.exists(raw_path):
                os.remove(raw_path)
            print(f"  ok marker_{key}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {key}: {e}", file=sys.stderr)
            fail += 1

    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
