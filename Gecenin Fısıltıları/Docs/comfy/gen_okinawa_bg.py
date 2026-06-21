#!/usr/bin/env python3
"""
Regenerate the okinawa_dream background (Foreign Echo / Awamori dream scene) WITH a
solid grounded foreground so the dialogue characters (Awamori, Chico) stand on
something instead of floating on open water. Keeps the ethereal night-sea / glowing
orb mood, but adds a wet stone shore filling the bottom of the frame.

Overwrites Assets/Sprite/Scene/Background/bg_okinawa_dream_00001_.png in place.
"""

import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background",
                   "bg_okinawa_dream_00001_.png")
WIDTH, HEIGHT = 1216, 832

POSITIVE = (
    "masterpiece, best quality, highly detailed, painterly semi-realistic anime "
    "visual novel background, dreamlike ethereal night seascape, vast calm glowing "
    "ocean under a luminous soft moon orb, distant mountain silhouettes, gentle blue "
    "and teal bioluminescent light, soft mist, surreal serene spiritual atmosphere, "
    "a smooth wet flat dark stone shore platform filling the entire foreground, "
    "solid flat ground to stand on at the bottom, shallow reflective water's edge, "
    "wide eye-level view, empty scene, no people, no characters"
)


def main():
    cfg = load_config()
    neg = cfg["negative"] + (
        ", people, characters, person, figure, silhouette of a person, creature, "
        "animal, cat, monster, fish, boat, deep open water in foreground, "
        "nothing to stand on, watermark, text"
    )
    comfy = Comfy(os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    graph = build_simple_graph(cfg, POSITIVE, "bg_okinawa_dream_regen", WIDTH, HEIGHT, neg)
    print("generating okinawa_dream bg (with shore floor) ...")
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
