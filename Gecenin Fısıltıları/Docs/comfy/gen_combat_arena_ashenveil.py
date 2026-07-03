#!/usr/bin/env python3
"""
Ashenveil-themed combat arena backgrounds to replace the old realistic ChatGPT
cave arena (CombatBgMap sprite) with something that matches the game's warm
anime town + "Whispers of the Night" mood. 16:9, written to
Assets/Sprite/Scene/Background/ so we can pick one and wire it into the prefab.

Usage: python gen_combat_arena_ashenveil.py            # all options
       python gen_combat_arena_ashenveil.py --only nightsquare
"""
import argparse, os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
W, H = 1456, 816

STYLE = ("anime visual novel battle background, soft painterly anime style, warm "
         "storybook Ottoman-Anatolian town, half-timbered wood-and-plaster houses, "
         "cobblestone ground, wide open foreground plaza to fight in, atmospheric, "
         "cinematic dramatic lighting, highly detailed, empty scene, no people, no text")

JOBS = [
    ("combat_arena_nightsquare",
     "the town square at night under a large full moon, glowing warm lanterns and "
     "hanging lamps, deep blue night sky with stars, faint mist, moonlit cobblestones, "),
    ("combat_arena_courtyard",
     "a moonlit stone courtyard between the town houses at night, a dry fountain in the "
     "distance, warm lantern light and cool blue moonlight, long shadows, quiet and eerie, "),
    ("combat_arena_dusk_street",
     "a wide town street at deep dusk, dramatic orange-and-purple twilight sky, lit street "
     "lamps, empty market stalls, cobblestone road stretching to a clock tower, "),
]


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
        graph = build_simple_graph(cfg, theme + STYLE, name, W, H, cfg["negative"])
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                # save under a stable name (strip Comfy's _00001_ suffix churn)
                with open(os.path.join(OUT, name + ".png"), "wb") as fh:
                    fh.write(data)
            print(f"  ok  {name}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1
    print(f"Done. ok={ok} fail={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
