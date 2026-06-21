#!/usr/bin/env python3
"""
Anime-style combat arena backgrounds to replace the realistic-fantasy ChatGPT arenas
(bgs[] 32-37) so they match the game's soft anime VN art. 16:9, opaque.
"""
import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
W, H = 1344, 768

STYLE = ("anime visual novel battle background, soft painterly anime style, dramatic lighting, "
         "wide open arena ground in the foreground, atmospheric, highly detailed, no people, no text")

JOBS = [
    ("arena_ice_anime", "a frozen mountain fortress arena, icy blue ruins, snow, glaciers, pale cold light, " + STYLE),
    ("arena_lava_anime", "a volcanic arena, glowing lava rivers, dark molten rock, fiery red-orange glow, erupting volcano behind, " + STYLE),
    ("arena_desert_anime", "a sun-scorched desert ruins arena, golden sand, ancient sandstone temple, warm sunset glow, " + STYLE),
    ("arena_forest_anime", "a lush jungle temple arena, overgrown mossy stone ruins, waterfalls, green misty light, " + STYLE),
    ("arena_cave_anime", "a dark crystal cavern arena, glowing blue crystals, rocky walls, torchlight, shadowy depths, " + STYLE),
    ("arena_dungeon_anime", "a grand dark dungeon hall arena, stone gothic pillars, iron braziers with fire, gloomy torchlit, " + STYLE),
]

NEG = ("people, person, character, fighters, text, watermark, signature, ui, frame, border, "
       "photo, realistic, 3d render, photorealistic, blurry, low quality, lowres")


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
    for name, prompt in JOBS:
        if only and name not in only:
            continue
        graph = build_simple_graph(cfg, prompt, name, W, H, NEG)
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                with open(os.path.join(OUT_DIR, name + ".png"), "wb") as fh:
                    fh.write(data)
            print(f"  ok {name}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1
    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
