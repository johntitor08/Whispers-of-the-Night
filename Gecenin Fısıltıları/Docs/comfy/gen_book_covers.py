#!/usr/bin/env python3
"""One-off: generate matching book-cover icons for the three History of Ashenveil volumes."""
import os
from generate import load_config, build_simple_graph, Comfy, PROJECT_ROOT

cfg = load_config()
W = H = 1024
out_dir = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon")
os.makedirs(out_dir, exist_ok=True)

common = ("a single closed ancient book seen from the front, ornate tooled leather cover, embossed metal emblem, "
          "fantasy tome, game item icon, centered, plain dark neutral background, soft rim light, highly detailed")
neg = (cfg["negative"] + ", text, letters, words, title, numbers, people, person, hands, face, "
       "open book, pages visible, multiple books, stack of books, bookshelf, cluttered")

books = {
    "item_book_ash_and_veil":   "ash grey and pale bone-white leather, a translucent veil of cloth draped over the cover, "
                                "faded silver emblem of a covered flame",
    "item_book_garden_of_shadows": "dark green and black leather, twisting shadow vines and thorns across the cover, "
                                "embossed emblem of a thorned garden gate",
    "item_book_gate_of_voidora": "deep void-purple and black leather, a glowing circular portal-gate emblem, "
                                "wisps of dark energy curling from the edges",
}

comfy = Comfy(cfg["comfy_host"])
for name, theme in books.items():
    prompt = f"{common}, {theme}"
    print(f"queueing {name} ...")
    imgs = comfy.wait(comfy.queue(build_simple_graph(cfg, prompt, name, W, H, neg)))
    for img in imgs:
        data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        p = os.path.join(out_dir, img["filename"])
        with open(p, "wb") as fh:
            fh.write(data)
        print("ok ->", p)
