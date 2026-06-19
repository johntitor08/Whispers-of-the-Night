#!/usr/bin/env python3
"""Dark wood panel BACKGROUND texture for the dark-wood + gold UI theme (full-frame, not an object)."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
name = "ui_wood_bg"
W, H = 1456, 816
positive = ("a single solid piece of very dark walnut wood, polished smooth surface seen straight on, "
            "the wood completely fills the entire frame, deep dark espresso brown, almost black-brown, "
            "fine subtle even grain, uniform smooth surface, soft even lighting")
negative = (cfg["negative"] + ", text, letters, people, person, hands, face, food, "
            "object, furniture, table, chair, box, crate, "
            "planks, plank, separate planks, plank gaps, plank seams, board, boards, joints, grooves, "
            "vertical lines, vertical seams, dividing lines, stripes, panels, slats, fence, "
            "sheet, paper, parchment, page, border, frame, ornament, vignette, dark edges, "
            "light wood, pale wood, orange, bright, reddish, mahogany red, "
            "rotated, tilted, angled, perspective, drop shadow, knot hole, crack, damage, dirty")

out_dir = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "UI")
os.makedirs(out_dir, exist_ok=True)
comfy = Comfy(cfg["comfy_host"])
print(f"queueing {name} ...")
imgs = comfy.wait(comfy.queue(build_simple_graph(cfg, positive, name, W, H, negative)))
for img in imgs:
    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
    p = os.path.join(out_dir, img["filename"])
    with open(p, "wb") as fh:
        fh.write(data)
    print("ok ->", p)
