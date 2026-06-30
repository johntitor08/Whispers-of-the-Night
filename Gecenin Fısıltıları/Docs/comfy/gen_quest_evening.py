#!/usr/bin/env python3
"""Evening (akşam) img2img variants of the quest-location backgrounds.
Keeps each map's composition, shifts only the lighting to dusk. Source = the
existing morning background; output = <name>_evening.png next to it.
Run:  python gen_quest_evening.py            (all)
      python gen_quest_evening.py bg_forest  (one)
"""
import os, random, sys
from generate import load_config, Comfy, PROJECT_ROOT
# reuse the proven upload + graph helpers from the phase script
from gen_phases_img2img import upload_image, graph, QUAL, OUT

cfg = load_config()

# evening preset (matches gen_phases_img2img.py): dusk lighting, denoise 0.4
LIGHT = ("late evening dusk, deep amber and rose sunset glow, warm low light, long shadows, "
         "lamps and lit windows starting to glow, calm fading daylight")
DENOISE = 0.4
EXTRA_NEG = "midday, bright daylight, harsh sun, blue noon sky, overexposed"

# quest-location name -> source png (relative to project root)
BG = "Assets/Sprite/Scene/Background"
LOCATIONS = {
    "bg_apple_garden":        f"{BG}/bg_apple_garden.png",
    "bg_maren_kitchen":       f"{BG}/bg_maren_kitchen.png",
    "bg_blacksmith_home":     f"{BG}/bg_blacksmith_home.png",
    "bg_baker_home":          f"{BG}/bg_baker_home.png",
    "bg_healer_home":         f"{BG}/bg_healer_home.png",
    "bg_village_fields":      f"{BG}/bg_village_fields.png",
    "bg_village_square":      f"{BG}/bg_village_square.png",
    "bg_barn":                f"{BG}/bg_barn.png",
    "bg_village_mill":        f"{BG}/bg_village_mill.png",
    "bg_cave":                f"{BG}/bg_cave.png",
    "bg_church_ruins":        f"{BG}/bg_church_ruins.png",
    "bg_village_gate":        f"{BG}/bg_village_gate.png",
    "bg_voss_stall":          f"{BG}/bg_voss_stall_00001_.png",
    "bg_voss_warehouse":      f"{BG}/bg_voss_warehouse_00001_.png",
    "bg_templeborn_archives": f"{BG}/bg_templeborn_archives_00001_.png",
    "bg_forest":              f"{BG}/bg_forest.png",
}

if len(sys.argv) > 1:
    only = set(sys.argv[1].split(","))
    LOCATIONS = {k: v for k, v in LOCATIONS.items() if k in only}

comfy = Comfy(cfg["comfy_host"])
ok = fail = 0
for name, rel in LOCATIONS.items():
    src = os.path.join(PROJECT_ROOT, rel)
    if not os.path.isfile(src):
        print("MISSING source:", src); fail += 1; continue
    try:
        up = upload_image(cfg["comfy_host"], src)
        out_prefix = f"{name}_evening"
        imgs = comfy.wait(comfy.queue(graph(up, QUAL + LIGHT, out_prefix, DENOISE, EXTRA_NEG)))
        for img in imgs:
            d = comfy.view(img["filename"], img.get("subfolder", ""), "output")
            with open(os.path.join(OUT, img["filename"]), "wb") as fh:
                fh.write(d)
            print(f"[{name}] ok -> {img['filename']}")
        ok += 1
    except Exception as e:
        print(f"[{name}] FAIL: {e}", file=sys.stderr); fail += 1
print(f"Done. ok={ok} fail={fail}")
sys.exit(1 if fail else 0)
