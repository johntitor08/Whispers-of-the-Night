#!/usr/bin/env python3
"""
Story-appropriate background for the origin-story climax "reading" narration
nodes (ba_reading_scene, sg_three_readings) that were sitting on the generic
bg26_morning: the moment the proto-script / crystal array is read and activates.
16:9, written to Assets/Sprite/Scene/Background/bg_proto_reading.png.
"""
import os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
W, H = 1456, 816

PROMPT = (
    "anime visual novel background, empty dark ancient stone temple chamber interior, "
    "a ring of four tall crystal pedestals each holding a glowing blue crystal, lines "
    "of glowing cyan arcane proto-script and runes floating in the air, a resonating "
    "magic circle array glowing on the empty stone floor, wisps of pale energy, cold "
    "mystical blue-cyan light, shafts of light, soft painterly anime style, dramatic "
    "cinematic lighting, atmospheric, highly detailed, scenery only, unpopulated"
)

NEG = (
    "person, people, human, figure, silhouette, man, woman, boy, girl, character, "
    "hooded figure, cloak, standing figure, crowd, body, portrait, "
    + "lowres, blurry, out of focus, jpeg artifacts, watermark, signature, text, logo, "
    "deformed, worst quality, low quality, cluttered composition"
)


def main():
    cfg = load_config()
    comfy = Comfy(cfg["comfy_host"])
    os.makedirs(OUT, exist_ok=True)
    graph = build_simple_graph(cfg, PROMPT, "bg_proto_reading", W, H, NEG)
    print("generating bg_proto_reading ...")
    imgs = comfy.wait(comfy.queue(graph))
    for img in imgs:
        data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        with open(os.path.join(OUT, "bg_proto_reading.png"), "wb") as fh:
            fh.write(data)
    print("  ok  bg_proto_reading.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
