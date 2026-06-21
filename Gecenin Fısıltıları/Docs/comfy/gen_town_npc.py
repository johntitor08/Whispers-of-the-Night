#!/usr/bin/env python3
"""
Town-square villager for the NPCRoutine system (present by day, gone at night).
Full-body character, background removed -> transparent PNG into the scene character folder.
"""
import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Character")
W, H = 832, 1216

JOBS = [
    ("npc_town_villager",
     "anime visual novel character, full body, a friendly elderly Anatolian village merchant man, "
     "warm traditional Ottoman vest, sash and felt cap, short grey beard, kind gentle smile, holding a "
     "small woven basket, standing relaxed, facing the viewer, soft painterly anime style, highly detailed, "
     "clean, isolated, plain flat background"),
]

NEG = "multiple people, crowd, text, watermark, signature, blurry, low quality, lowres, cropped, weapon, armor, modern clothing"


def remove_bg(src_png, dst_png):
    from rembg import remove
    with open(src_png, "rb") as f:
        data = f.read()
    with open(dst_png, "wb") as f:
        f.write(remove(data))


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
        graph = build_simple_graph(cfg, prompt, name + "_raw", W, H, NEG)
        try:
            print(f"generating {name} ...")
            imgs = comfy.wait(comfy.queue(graph))
            raw = None
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                raw = os.path.join(OUT_DIR, img["filename"])
                with open(raw, "wb") as fh:
                    fh.write(data)
            dst = os.path.join(OUT_DIR, name + ".png")
            remove_bg(raw, dst)
            if raw and os.path.exists(raw):
                os.remove(raw)
            print(f"  ok {name}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {name}: {e}", file=sys.stderr)
            fail += 1
    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
