#!/usr/bin/env python3
"""One-off: a cozy close-up kitchen stove (ocak) background with a kettle, for the teapot interaction.
Saves Assets/Sprite/Scene/Background/bg_stove_00001_.png."""
import os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT
OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background", "bg_stove_00001_.png")
W, H = 1216, 832
POS = ("masterpiece, best quality, highly detailed, painterly semi-realistic anime visual novel "
       "background, warm cozy close-up of a traditional kitchen stove, a copper kettle and a "
       "ceramic teapot on the cast-iron stovetop, gentle steam rising, soft firelight glow from "
       "the burner, tiled splashback, wooden shelf with jars and herbs above, warm amber lighting, "
       "inviting homey atmosphere, eye-level close view, no people, no characters")
def main():
    cfg = load_config()
    neg = cfg["negative"] + ", people, characters, person, hands, text, watermark, cluttered"
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    g = build_simple_graph(cfg, POS, "bg_stove", W, H, neg)
    print("generating stove bg ...")
    imgs = comfy.wait(comfy.queue(g))
    if not imgs: print("no image", file=sys.stderr); return 1
    im = imgs[0]
    data = comfy.view(im["filename"], im.get("subfolder",""), "output")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT,"wb").write(data)
    print("wrote", OUT)
    return 0
sys.exit(main())
