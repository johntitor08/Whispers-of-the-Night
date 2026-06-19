#!/usr/bin/env python3
"""Regenerate the over-bright ChatGPT scene backgrounds as dark, atmospheric night scenes."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
W, H = 1456, 816
out_dir = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
os.makedirs(out_dir, exist_ok=True)

QUAL = "masterpiece, best quality, highly detailed, anime visual novel background art, cinematic, atmospheric, "
NEG = (cfg["negative"] + ", people, person, crowd, human, character, "
       "bright daylight, harsh sunlight, golden hour, sunset glow, warm orange sky, oversaturated, "
       "overexposed, washed out, cheerful, text, watermark")

jobs = {
    "bg_ashenveil_path_night": (
        QUAL + "a wooden boardwalk path on a grassy hillside at night overlooking the village of Ashenveil "
        "below, distant glowing village windows, a calm lake reflecting the full moon, mountains on the "
        "horizon, deep blue starry night sky, cool moonlight, soft mist, serene and lonely, muted palette"),
    "bg_arena_desert_night": (
        QUAL + "ancient desert ruins battle arena at night, wide cracked stone plaza in the foreground, two "
        "tall hanging banners on ornate stone pillars with carved statues, sand dunes and a ruined temple "
        "city in the background, deep indigo night sky, full moon, torch flames, blowing sand, dramatic and "
        "ominous, cool dark palette with warm torch accents, symmetrical composition"),
}

comfy = Comfy(cfg["comfy_host"])
for name, prompt in jobs.items():
    print(f"queueing {name} ...")
    imgs = comfy.wait(comfy.queue(build_simple_graph(cfg, prompt, name, W, H, NEG)))
    for img in imgs:
        data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        p = os.path.join(out_dir, img["filename"])
        with open(p, "wb") as fh:
            fh.write(data)
        print("ok ->", p)
