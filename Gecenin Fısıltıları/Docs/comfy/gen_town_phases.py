#!/usr/bin/env python3
"""Time-of-day variants of the Ashenveil town square (morning/noon/evening/night)."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
W, H = 1456, 816
out_dir = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
os.makedirs(out_dir, exist_ok=True)

BASE = ("masterpiece, best quality, highly detailed anime visual novel background, Ashenveil town square, "
        "narrow cobblestone street, two-story timber and white plaster houses, wrought-iron street lamps, "
        "a small clock tower at the far end, flower pots along the walls, quiet and empty, atmospheric, ")
NEG = (cfg["negative"] + ", people, person, crowd, human, character, text, watermark, oversaturated")

phases = {
    "bg_town_morning": BASE + "early morning, soft golden dawn light, gentle warm glow, light mist, calm",
    "bg_town_noon":    BASE + "midday, clear soft daylight, balanced neutral light, mild shadows",
    "bg_town_evening": BASE + "evening dusk, warm amber and rose sunset light, long shadows, lamps starting to glow",
    "bg_town_night":   BASE + "deep night, dark blue sky, full moon, glowing warm lanterns, wet cobblestone reflections, moody",
}
comfy = Comfy(cfg["comfy_host"])
for name, prompt in phases.items():
    print("queueing", name)
    imgs = comfy.wait(comfy.queue(build_simple_graph(cfg, prompt, name, W, H, NEG)))
    for img in imgs:
        data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        with open(os.path.join(out_dir, img["filename"]), "wb") as fh:
            fh.write(data)
        print("ok ->", img["filename"])
