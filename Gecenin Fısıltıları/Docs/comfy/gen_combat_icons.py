#!/usr/bin/env python3
"""Combat UI icons (e.g. the Run/Flee action)."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
W = H = 1024
out_dir = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon")
os.makedirs(out_dir, exist_ok=True)
neg = (cfg["negative"] + ", text, letters, words, people photo, realistic human, multiple icons, "
       "cluttered, frame, border, background scene")

jobs = {
    "icon_combat_run2": ("a single centered minimalist game icon of a running figure silhouette in profile, "
                         "mid-stride with three short motion lines behind, solid gold silhouette, "
                         "flat plain dark brown background, no other shapes, no ui elements, no extra icons, "
                         "no frame, no border, simple clean emblem, symmetrical empty margins"),
}
comfy = Comfy(cfg["comfy_host"])
for name, prompt in jobs.items():
    print("queueing", name)
    imgs = comfy.wait(comfy.queue(build_simple_graph(cfg, prompt, name, W, H, neg)))
    for img in imgs:
        data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        p = os.path.join(out_dir, img["filename"])
        with open(p, "wb") as fh:
            fh.write(data)
        print("ok ->", p)
