#!/usr/bin/env python3
"""Quality-pass: regenerate the two off-canon character sprites.
- Harwick rendered as a young WOMAN (canon: 52yo heavy male miller).
- Corvin missing his canon jacket/vest/elder-badge and rendered in an off-style.
Overwrites the existing char_<name>_00001_.png so GUIDs/import settings stay valid.
Reuses generate.py (build_simple_graph) + rembg for a transparent PNG."""
import os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT
from generate_enemies import remove_bg

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Character")
W, H = 832, 1216
QUAL = ("masterpiece, best quality, highly detailed, anime visual novel art, "
        "semi-realistic anime style, soft cinematic lighting, painterly rendering, ")
MALE = "1boy, adult man, male focus, masculine, "
NEG_MALE = "1girl, woman, female, breasts, feminine, young, youthful, makeup, "

JOBS = [
    {
        "out": "char_harwick_00001_.png",
        "pos": MALE + QUAL + ("middle-aged miller man 52 years old, slightly heavy stocky build, "
              "reddish greying hair, short stubble beard, weathered face, beige and olive-green work clothes, "
              "rolled sleeves, faint flour dust on clothes and hair, defensive averted nervous gaze, "
              "single character, full body, standing, looking away, plain flat background"),
        "neg_extra": NEG_MALE,
    },
    {
        "out": "char_corvin_00001_.png",
        "pos": MALE + QUAL + ("old man 72 years old, tall but stooped posture, broad slumped shoulders, "
              "large rough worker hands, thick down-turned eyebrows, tired dark brown evasive eyes, "
              "untidy short white beard, weathered face, dark brown wool jacket over an old shirt, "
              "buttoned worn vest under the jacket, small faded round elder badge on the chest, "
              "earthy low-saturation tones, single character, full body, standing, looking at viewer, plain flat background"),
        "neg_extra": NEG_MALE + "shirtless, no jacket, ",
    },
]


def main():
    cfg = load_config()
    only = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
    comfy = Comfy(cfg["comfy_host"])
    for job in JOBS:
        stem = job["out"].replace(".png", "")
        if only and stem.split("_")[1] not in only:
            continue
        neg = job["neg_extra"] + cfg["negative"]
        graph = build_simple_graph(cfg, job["pos"], stem + "_raw", W, H, neg)
        print(f"generating {job['out']} ...")
        imgs = comfy.wait(comfy.queue(graph))
        raw = None
        for img in imgs:
            data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
            raw = os.path.join(OUT, img["filename"])
            with open(raw, "wb") as fh:
                fh.write(data)
        dst = os.path.join(OUT, job["out"])
        remove_bg(raw, dst)
        if raw and os.path.exists(raw):
            os.remove(raw)
        print(f"  ok -> {job['out']} (transparent, overwrote)")
    print("Done. Reimport in Unity.")


if __name__ == "__main__":
    main()
