#!/usr/bin/env python3
"""
Regenerate 3 Ashenveil story backgrounds as CLEAN environments (no baked-in character),
overwriting the same filenames so the asset GUIDs (and 42 dialogue references) stay valid.
These nodes overlay a separate characterImage, so the bg must be character-free.
"""
import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
W, H = 1344, 768

STYLE = "anime visual novel background, soft painterly anime style, dramatic atmospheric lighting, highly detailed"

JOBS = [
    ("bg_voidora_00001_",
     "a vast dark rocky cavern with an enormous swirling purple void portal vortex glowing in the center, "
     "eerie violet light, floating embers, mystical and ominous, empty, " + STYLE),
    ("bg_walhalla_ruins_00001_",
     "ancient overgrown stone ruins, broken marble columns and crumbling walls, climbing vines and moss, "
     "soft misty grey daylight, quiet and desolate, empty, " + STYLE),
    ("bg_seal_chamber_00001_",
     "a sacred blue stone sealing chamber, a glowing magic seal circle carved into the floor, a bright beam "
     "of light descending from above, ornate carved walls, mystical blue glow, empty, " + STYLE),
]

NEG = ("person, people, human, character, figure, silhouette, man, woman, girl, boy, child, hero, "
       "humanoid, body, crowd, portrait, anyone, text, watermark, signature, ui, frame, "
       "blurry, low quality, lowres, photo, 3d render")


def main():
    cfg = load_config()
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    args = ap.parse_args()
    only = {n.strip() for n in args.only.split(",") if n.strip()}

    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0
    for name, prompt in JOBS:
        if only and name not in only:
            continue
        graph = build_simple_graph(cfg, prompt, name, W, H, NEG)
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                with open(os.path.join(OUT_DIR, name + ".png"), "wb") as fh:
                    fh.write(data)
            print(f"  ok {name}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1
    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
