#!/usr/bin/env python3
"""
Regenerate the paper-document item icons (recipe page, Corvin's document, the
missing contract) as clean OPAQUE aged parchment with handwriting - replacing the
old near-black, see-through outline versions.

Writes straight over the existing Assets/Sprite/Icon/*.png files so the ItemData
icon references (GUIDs) stay intact. No rembg: the paper must stay opaque.

Usage: python gen_documents.py                 # all three
       python gen_documents.py --only recipe   # one
"""
import argparse, os, sys
from generate import Comfy, build_simple_graph, load_config, PROJECT_ROOT

ICON = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Icon")
SIZE = 1024

PRE = ("fantasy RPG item icon, a single sheet of aged parchment paper laid flat, "
       "top-down flat-lay view, warm cream and tan opaque aged paper filling the frame, "
       "neat rows of handwritten brown-ink cursive script, brightly and evenly lit, "
       "soft warm daylight, painterly semi-realistic, crisp high detail, ")
SUF = (", single centered sheet of paper, plain soft neutral studio background, "
       "opaque paper, clearly readable document, well lit, no hands")

# Custom negative: keep handwriting (drop 'text' from the base negative) and hard-push
# away the old failure modes - darkness, transparency, the stray hand and apple.
NEG = ("dark, black background, near-black, low light, dim, shadowy, night scene, "
       "hand, hands, fingers, arm, holding, fruit, apple, food item, person, character, "
       "transparent, cut-out, glowing outline, neon edges, only outlines, empty page, "
       "lowres, blurry, out of focus, jpeg artifacts, watermark, signature stamp, "
       "deformed, worst quality, low quality, cluttered composition, messy background")

JOBS = [
    # (existing target filename, theme)
    ("item_recipe_page_00001_.png",
     "a handwritten cooking recipe, a title line at the top, a short list of ingredients "
     "and steps, a tiny ink sketch of an apple pie doodled in one corner"),
    ("item_corvin_document_00001_.png",
     "a formal handwritten official letter, a heading, several paragraphs of ink script, "
     "a signature and a small dark wax seal at the lower right"),
    ("item_missing_contract_00001_.png",
     "a formal handwritten contract page, numbered clauses in ink, a broken deep-red wax "
     "seal at the bottom, one slightly torn and creased paper edge"),
]


def key(fn):
    return fn.replace("item_", "").replace("_00001_.png", "")


def main():
    cfg = load_config()
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    a = ap.parse_args()
    only = {n.strip() for n in a.only.split(",") if n.strip()}
    comfy = Comfy(a.host)
    ok = fail = 0
    for fn, theme in JOBS:
        if only and key(fn) not in only:
            continue
        graph = build_simple_graph(cfg, PRE + theme + SUF, "won_doc_tmp", SIZE, SIZE, NEG)
        try:
            print(f"generating {fn} ...")
            imgs = comfy.wait(comfy.queue(graph))
            data = comfy.view(imgs[0]["filename"], imgs[0].get("subfolder", ""), "output")
            with open(os.path.join(ICON, fn), "wb") as fh:
                fh.write(data)
            print(f"  ok  {fn}")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL {fn}: {e}", file=sys.stderr)
            fail += 1
    print(f"Done. ok={ok} fail={fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
