#!/usr/bin/env python3
"""Generic Ashenveil village NPCs — for the 'talk to N villagers' quest steps
(q03 needs 3 distinct ones) and to populate the village. Full-body 832x1216,
transparent via rembg, in the game's semi-realistic anime-VN style, humble
medieval/Anatolian peasant look. Output: Assets/Sprite/Scene/Character/npc_villager_*.png
Usage: python gen_villagers.py            # all
       python gen_villagers.py woman_old  # one"""
import os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT
from generate_enemies import remove_bg

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Character")
W, H = 832, 1216
QUAL = ("masterpiece, best quality, highly detailed, anime visual novel art, "
        "semi-realistic anime style, soft cinematic lighting, painterly rendering, ")
SHARED = (", humble medieval Anatolian-influenced village peasant, simple worn handmade clothes, "
          "muted earthy desaturated palette, single character, full body, standing, "
          "looking at viewer, plain flat background")
GIRL = "1girl, "
BOY = "1boy, adult man, male focus, masculine, "
NEG_W = "1boy, man, male, beard, "
NEG_M = "1girl, woman, female, breasts, feminine, makeup, "

VILLAGERS = {
    "woman_young": (GIRL, "young village woman early 20s, brown hair in a loose braid, "
                    "plain linen dress with apron, simple headscarf, gentle tired smile", NEG_W),
    "man_middle":  (BOY,  "middle-aged village farmer 45, weathered tanned face, short brown beard, "
                    "rough tunic and trousers, rope belt, sturdy build, calloused hands", NEG_M),
    "woman_old":   (GIRL, "old village woman 70, grey hair under a kerchief, layered wool shawl, "
                    "long skirt, kindly deeply wrinkled face, slightly hunched posture", NEG_W),
    "man_young":   (BOY,  "young village laborer early 20s, short dark hair, simple coarse shirt with "
                    "rolled sleeves, suspenders, earnest open expression", NEG_M),
    "girl_child":  (GIRL, "young village girl about 10 years old, simple pinafore dress, two short braids, "
                    "curious shy expression, small child", NEG_W),
    "man_elder":   (BOY,  "elderly village elder man 68, long white beard, wooden walking cane, "
                    "long patched coat, dignified weary stoic expression", NEG_M),
}
if len(sys.argv) > 1:
    only = set(sys.argv[1].split(","))
    VILLAGERS = {k: v for k, v in VILLAGERS.items() if k in only}


def main():
    cfg = load_config()
    comfy = Comfy(cfg["comfy_host"])
    os.makedirs(OUT, exist_ok=True)
    for name, (lead, desc, neg_extra) in VILLAGERS.items():
        pos = lead + QUAL + desc + SHARED
        neg = neg_extra + cfg["negative"]
        graph = build_simple_graph(cfg, pos, f"npc_villager_{name}_raw", W, H, neg)
        print(f"generating npc_villager_{name} ...")
        imgs = comfy.wait(comfy.queue(graph))
        raw = None
        for img in imgs:
            data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
            raw = os.path.join(OUT, img["filename"])
            with open(raw, "wb") as fh:
                fh.write(data)
        dst = os.path.join(OUT, f"npc_villager_{name}.png")
        remove_bg(raw, dst)
        if raw and os.path.exists(raw):
            os.remove(raw)
        print(f"  ok -> npc_villager_{name}.png (transparent)")
    print("Done. Reimport in Unity.")


if __name__ == "__main__":
    main()
