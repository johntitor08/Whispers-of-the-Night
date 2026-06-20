#!/usr/bin/env python3
"""
Whispers of the Night - quest icon generator.

Generates one themed icon per Ashenveil quest (QuestData.icon), background removed
with rembg, saved as transparent PNGs into Assets/Resources/QuestIcons/<questID>.png
so AshenveilQuestFactory can Resources.Load them by quest id at runtime.

Usage:
  python gen_quest_icons.py
  python gen_quest_icons.py --only q01_bir_fincan_huzur
  python gen_quest_icons.py --no-rembg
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
    ("q01_bir_fincan_huzur", "a steaming porcelain cup of warm apple tea, cozy and inviting"),
    ("q02_hala_duman", "a small abandoned village cottage with thin smoke still rising, embers"),
    ("q03_kirik_muhur", "a broken cracked red wax seal split in two on parchment"),
    ("q04_yasli_adamin_itirafi", "an old folded confession letter with a feather quill and ink"),
    ("q05_acik_el", "broken rusty iron shackles with a snapped chain, freedom"),
    ("q06_tarif_defteri", "an open handwritten recipe book with herbs and an apple"),
    ("q07_corvinin_borcu", "a rolled debt ledger contract scroll sealed with dark wax"),
    ("q08_defterdeki_sesler", "a dark leather ledger book emitting a faint eerie blue glow"),
    ("q09_bekleyis", "a glowing brass lantern at night, single warm light in darkness"),
    ("q10_acik_hesap", "two crossed daggers over a torn dark contract, confrontation"),
    ("q11_fincan_basinda", "two warm teacups side by side, peaceful morning, soft light"),
    ("q_sg01_the_debt_that_breathes", "a shadowy contract scroll with three names, dark ominous aura"),
    ("q_ba01_the_reversal_clause", "an arcane archival file folder stamped with a glowing reversal sigil"),
    ("q_fe01_the_originating_record", "a glowing faceted crystal data shard, cyan arcane energy"),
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
    ap = argparse.ArgumentParser(description="Generate quest icons.")
    ap.add_argument("--only", default="", help="comma-separated quest ids")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--keep-raw", action="store_true")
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
            print(f"generating {qid} ({SIZE}x{SIZE}) ...")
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
            if not args.keep_raw and raw_path and os.path.exists(raw_path):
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
