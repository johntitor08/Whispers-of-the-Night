#!/usr/bin/env python3
"""Night version of the TownSquare park (bg index 0). Saves bg00_night.png next to bg00_morning."""
import os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT
OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background", "bg00_night.png")
W, H = 1536, 832
POS = ("masterpiece, best quality, highly detailed, painterly anime visual novel background, "
       "a peaceful town park at night, wooden bench under a large tree, neat flower beds with "
       "pink and yellow blossoms muted in moonlight, white picket fence, stone paved walkway, "
       "deep blue night sky full of stars, a glowing full moon, soft warm glow from a distant "
       "lamppost, gentle fireflies, calm serene nighttime atmosphere, cool blue and indigo "
       "palette with warm lamp accents, no people")
def main():
    cfg = load_config()
    neg = cfg["negative"] + ", people, characters, daytime, bright sun, harsh sunlight, text, watermark"
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    g = build_simple_graph(cfg, POS, "bg00_night", W, H, neg)
    print("generating townsquare night bg ...")
    imgs = comfy.wait(comfy.queue(g))
    if not imgs: print("no image", file=sys.stderr); return 1
    im = imgs[0]
    data = comfy.view(im["filename"], im.get("subfolder",""), "output")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT,"wb").write(data)
    print("wrote", OUT)
    return 0
sys.exit(main())
