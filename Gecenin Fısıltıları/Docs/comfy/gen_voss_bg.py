#!/usr/bin/env python3
"""
Regenerate the day2 Voss-confrontation background (ComfyUI_01244_, the warm
Anatolian market street) WITH a wide open foreground floor, so the dialogue
character stands grounded instead of being cramped by the old tight, fast-
converging alley perspective ("zemin dar").

Overwrites Assets/Sprite/Scene/Background/ComfyUI_01244_.png in place, so the
existing day2/day3 Voss DialogueNode sprite references (guid 2b186fe1) stay valid.
"""

import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background",
                   "ComfyUI_01244_.png")
WIDTH, HEIGHT = 1216, 832

POSITIVE = (
    "masterpiece, best quality, highly detailed, painterly semi-realistic anime "
    "visual novel background, warm golden-hour sunset light, a traditional Anatolian "
    "Ottoman-style market square, two-story timber-framed shop houses with bay windows "
    "and cloth awnings set well back along the sides, potted flowers, a hanging street "
    "lantern, warm amber and rose glow, calm nostalgic atmosphere, eye-level view, "
    "shallow gentle perspective, a wide open brick-paved square filling the entire "
    "foreground, broad flat empty ground in front, unobstructed open foreground floor, "
    "plenty of room to stand, empty street, no people, no characters"
)


def main():
    cfg = load_config()
    neg = cfg["negative"] + (
        ", narrow alley, tight converging tunnel, claustrophobic, deep one-point "
        "perspective tunnel, buildings crowding the center, clutter in foreground, "
        "carts blocking the floor, stalls in front, people, characters, person, figure, "
        "crowd, watermark, text"
    )
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    graph = build_simple_graph(cfg, POSITIVE, "bg_voss_day2_regen", WIDTH, HEIGHT, neg)
    print("generating day2 Voss street bg (wide floor) ...")
    imgs = comfy.wait(comfy.queue(graph))
    if not imgs:
        print("no image returned", file=sys.stderr)
        return 1
    img = imgs[0]
    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    print(f"  overwrote {OUT}")
    print("Switch to Unity to reimport.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
