#!/usr/bin/env python3
"""
Diversions / minigames HUD icon glyph (the IconPanel button that opens the
Diversions panel). A pair of dice emblem matching the game's gold UI glyphs.
rembg transparent, saved to Assets/Sprite/Icon/Indicators/ui_diversions.png.

Usage: python gen_diversions_icon.py
"""
import argparse, os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon", "Indicators")
SIZE = 512
PRE = ("clean simple game UI icon glyph, single centered emblem, flat vector style, "
       "bold clear silhouette, crisp, ")
SUF = ", centered, isolated, plain flat neutral background, no text, no border"

JOBS = [
    ("ui_diversions", "a pair of game dice emblem, warm gold and cream, leisure and "
                      "games motif, fantasy RPG diversions icon"),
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
