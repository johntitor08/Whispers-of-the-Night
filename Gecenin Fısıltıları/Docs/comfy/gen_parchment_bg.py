#!/usr/bin/env python3
"""Parchment BACKGROUND texture (warm, aged like _00003_, but full-frame — not a page/sheet shape)."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
name = "ui_parchment_bg"
W, H = 1456, 816
positive = ("a single flat sheet of clean aged parchment, top-down flat lay, paper fills the entire frame, "
            "uniform warm cream and pale tan tone, evenly lit, very faint subtle paper grain, "
            "clean empty surface, plain parchment background texture, soft even lighting, minimal aging")
negative = (cfg["negative"] + ", text, letters, words, writing, calligraphy, characters, person, people, "
            "hands, face, anime, illustration, drawing, food, dessert, pudding, cake, object, "
            "book, open book, closed book, two pages, double page, spine, book binding, fold, crease line, "
            "border, frame, ornament, decoration, vignette edges, rolled scroll, curled edges, multiple sheets, "
            "stain, stains, blot, blotch, ink stain, water stain, burn, burnt, scorch, dark spot, dark blob, "
            "hole, tear, splotch, discoloration, heavy aging, dirty")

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
