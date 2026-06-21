#!/usr/bin/env python3
"""
Night-variant backgrounds for the two hub locations (town + home), matching the
existing warm "_morning" art. 16:9, opaque (no rembg) → Assets/Sprite/Scene/Background/.
"""
import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
W, H = 1344, 768

JOBS = [
    ("bgp_town_night",
     "anime visual novel background, traditional Anatolian Ottoman village street at night, "
     "two-story wooden buildings with warm glowing windows, lit hanging street lanterns, a central "
     "stone clock tower, cobblestone path, potted flowers, deep blue starry night sky, crescent moon, "
     "soft moonlight, cozy warm lamp glow, atmospheric, soft painterly anime style, highly detailed"),
    ("bgp_home_night",
     "anime visual novel background, cozy small bedroom at night, neat bed with soft blanket, wooden "
     "furniture and cabinets, a bedside lamp casting warm glow, window showing a dark night sky with "
     "moonlight and stars, dim warm cozy interior, soft painterly anime style, highly detailed"),
]

NEG = "people, person, character, text, watermark, signature, blurry, low quality, lowres, daytime, bright sunlight"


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
                dst = os.path.join(OUT_DIR, name + ".png")
                with open(dst, "wb") as fh:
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
