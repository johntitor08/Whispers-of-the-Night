#!/usr/bin/env python3
"""
Object visuals for quest objectives that have no character/item art (abstract
"examine the place" / find-object steps). Background removed with rembg, saved to
Assets/Sprite/Icon/QuestObjects/<name>.png.

Usage: python gen_quest_objects.py        # all
       python gen_quest_objects.py trail
"""
import argparse, os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon", "QuestObjects")
SIZE = 768
PRE = ("fantasy RPG game object icon, single centered object, highly detailed, "
       "painterly semi-realistic, soft rim lighting, rich colors, ")
SUF = ", centered, isolated single object, plain flat neutral background, no text, no border"

JOBS = [
    ("obj_trail", "a faint winding trail of muddy footprints and disturbed earth on the ground, tracking marks"),
    ("obj_symbol", "a glowing pale-blue arcane rune sigil carved into a weathered stone slab, mystical magic symbol"),
    ("obj_interact_glow", "a soft glowing golden sparkling magical orb of light, a radiant quest interaction marker, gentle glowing particles"),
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
    ap.add_argument("--no-rembg", action="store_true")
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
            if a.no_rembg:
                ok += 1
                continue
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
