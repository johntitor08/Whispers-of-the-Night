#!/usr/bin/env python3
"""Cliffhanger finale cutscene: extreme close-up of glowing demonic red eyes (Red Saint / Awonade
awakening). Cinematic widescreen. Saves Assets/Sprite/Scene/Background/bg_finale_eyes_00001_.png."""
import os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT
OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background", "bg_finale_eyes_00001_.png")
W, H = 1536, 512
POS = ("masterpiece, best quality, highly detailed anime illustration, extreme close-up of a pair of "
       "glowing demonic red eyes with vertical slit pupils, intense crimson glow, fine red veins in the "
       "iris, sharp black sclera markings, wisps of dark orange flame rising from the eyelashes, strands "
       "of pale blonde hair falling over the brow, ominous menacing expression, dark shadowy face, "
       "dramatic rim lighting, cinematic widescreen composition, deep blacks and burning red palette, "
       "foreboding, awakening of a calamity")
def main():
    cfg = load_config()
    neg = cfg["negative"] + ", full face, full body, two people, text, watermark, bright daylight, cute, smiling"
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    g = build_simple_graph(cfg, POS, "bg_finale_eyes", W, H, neg)
    print("generating finale eyes ...")
    imgs = comfy.wait(comfy.queue(g))
    if not imgs: print("no image", file=sys.stderr); return 1
    im = imgs[0]; data = comfy.view(im["filename"], im.get("subfolder",""), "output")
    os.makedirs(os.path.dirname(OUT), exist_ok=True); open(OUT,"wb").write(data)
    print("wrote", OUT); return 0
sys.exit(main())
