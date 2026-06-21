#!/usr/bin/env python3
"""
Generate icons for the 13 non-factory quests (origin paths, day-arc, side quests)
that had no QuestData.icon. Same style as gen_quest_icons.py. Transparent PNGs into
Assets/Resources/QuestIcons/<questID>.png; a Unity-side step then assigns each
QuestData asset's icon field (these are assets, not factory-built, so no auto-load).
"""

import argparse
import os
import sys

from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

OUT_DIR = os.path.join(PROJECT_ROOT, "Assets", "Resources", "QuestIcons")
SIZE = 768

PREFIX = (
    "fantasy RPG quest icon, single centered object emblem, game UI icon, "
    "highly detailed, painterly semi-realistic, soft rim lighting, rich saturated colors, "
)
SUFFIX = ", centered, isolated single object, plain flat neutral background, no text, no border"

JOBS = [
    ("quest_day2", "an abandoned empty farmhouse and a deserted wheat field, lonely"),
    ("quest_day3", "an overturned stopped wooden cart on an empty village road, ominous"),
    ("quest_day4", "a closed leather ledger book with a quill, calm dawn light, closure"),
    ("quest_sinned_guardian_02", "a contract scroll stamped with a glowing reversal sigil"),
    ("quest_sinned_guardian_03", "a lone carved stone pedestal, the fourth empty plinth, sacred"),
    ("quest_archivist_02", "an ancient glowing archived scroll record in a stone niche"),
    ("quest_archivist_03", "a balance scale over an audit ledger with checkmarks"),
    ("quest_echo_02", "a faded ancestral portrait silhouette, ghostly predecessor"),
    ("quest_echo_03", "a crossroads signpost with two diverging paths, a choice"),
    ("quest_awamori_01", "a glitching dissonant radio sound wave, wrong frequency, eerie cyan"),
    ("quest_eulogy_01", "a weathered gravestone with a single lit candle, last words"),
    ("quest_village_defense", "a crossed shield and spear guarding a small village, heroic"),
    ("quest_night_whispers", "an old stone village well at night under mist and moonlight"),
]


def remove_bg(src_png, dst_png):
    from rembg import remove
    with open(src_png, "rb") as f:
        data = f.read()
    out = remove(data)
    with open(dst_png, "wb") as f:
        f.write(out)


def main():
    cfg = load_config()
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--no-rembg", action="store_true")
    args = ap.parse_args()

    only = {n.strip() for n in args.only.split(",") if n.strip()}
    comfy = Comfy(args.host)
    os.makedirs(OUT_DIR, exist_ok=True)
    ok = fail = 0

    for qid, theme in JOBS:
        if only and qid not in only:
            continue
        positive = PREFIX + theme + SUFFIX
        graph = build_simple_graph(cfg, positive, qid + "_raw", SIZE, SIZE, cfg["negative"])
        try:
            print(f"generating {qid} ...")
            imgs = comfy.wait(comfy.queue(graph))
            raw_path = None
            for img in imgs:
                data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                raw_path = os.path.join(OUT_DIR, img["filename"])
                with open(raw_path, "wb") as fh:
                    fh.write(data)
            if args.no_rembg:
                ok += 1
                continue
            dst = os.path.join(OUT_DIR, qid + ".png")
            remove_bg(raw_path, dst)
            if raw_path and os.path.exists(raw_path):
                os.remove(raw_path)
            print(f"  ok {qid}.png")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {qid}: {e}", file=sys.stderr)
            fail += 1

    print(f"\nDone. ok={ok} failed={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
