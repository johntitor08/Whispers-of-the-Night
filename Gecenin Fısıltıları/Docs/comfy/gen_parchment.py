#!/usr/bin/env python3
"""One-off: generate a blank aged-parchment book page for the ReadingPanel."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
name = "ui_book_parchment_page"
W, H = 1456, 816  # ~book panel aspect
positive = ("seamless flat parchment paper texture filling the entire frame edge to edge, perfectly flat, "
            "bright light cream and ivory tone, very bright and even, clean smooth surface, "
            "extremely faint paper grain, plain empty background texture, flat even studio lighting")
negative = (cfg["negative"] + ", text, letters, words, writing, calligraphy, characters, person, people, "
            "hands, face, anime, illustration, drawing, "
            "book, open book, closed book, two pages, double page, spine, book binding, fold, crease line, "
            "border, frame, ornament, decoration, vignette, dark edges, rolled scroll, curled edges, multiple sheets, "
            "rotated, tilted, angled, perspective, drop shadow, shadow, paper on desk, floating sheet, "
            "stain, stains, blot, blotch, ink stain, water stain, burn, burnt, scorch, dark spot, dark blob, "
            "hole, tear, splotch, discoloration, heavy aging, dirty, brown, sepia, low contrast")

out_dir = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "UI")
os.makedirs(out_dir, exist_ok=True)

comfy = Comfy(cfg["comfy_host"])
graph = build_simple_graph(cfg, positive, name, W, H, negative)
print(f"queueing {name} {W}x{H} ...")
imgs = comfy.wait(comfy.queue(graph))
for img in imgs:
    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
    p = os.path.join(out_dir, img["filename"])
    with open(p, "wb") as fh:
        fh.write(data)
    print("ok ->", p)
