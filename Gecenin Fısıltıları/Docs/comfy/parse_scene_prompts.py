#!/usr/bin/env python3
"""
Parse Docs/ComfyUI_Scene_Prompts.md into a flat, generation-ready list.

The markdown is an art-directed library: every ``` fenced block is a positive
prompt that starts with a placeholder (`<QUALITY PREFIX>` for characters or
`<QUALITY PREFIX (backgrounds)>` for backgrounds), each followed by a
`**Negative:** ` line. The shared building blocks live under "## 0".

Output: scene_prompts.json next to this script -
  [ { "name", "type": "character"|"background", "positive", "negative" }, ... ]
with the placeholders already substituted. generate.py --category scene consumes it.

Run:  python parse_scene_prompts.py        (writes scene_prompts.json + prints a summary)
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MD = os.path.join(HERE, "..", "ComfyUI_Scene_Prompts.md")
OUT_JSON = os.path.join(HERE, "scene_prompts.json")


def slug(text, maxlen=54):
    text = text.split("—")[0] if "—" in text else text     # drop trailing " — *Maren*"
    text = re.sub(r"\([^)]*\)", "", text)                   # drop parentheticals
    text = re.sub(r"[*`\"']", "", text)                     # markdown emphasis chars
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "_", text).strip("_")
    return text[:maxlen].strip("_")


def parse(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    char_prefix = bg_prefix = shared_neg = ""
    entries = []
    used_names = {}

    heading = ""          # nearest ## / ### heading text (for naming)
    pending_label = ""    # last bold "**...:**" label before a fence
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # headings (### preferred over ##; ignore # PART titles for naming)
        if stripped.startswith("### "):
            heading = stripped[4:].strip()
        elif stripped.startswith("## "):
            heading = stripped[3:].strip()

        # remember the most recent bold label (Character / Background / Positive / QUALITY...)
        if stripped.startswith("**"):
            pending_label = stripped

        # fenced code block -> a prompt or a building block
        if stripped.startswith("```"):
            block, i = read_fence(lines, i)
            content = " ".join(p.strip() for p in block).strip()
            content = re.sub(r"\s+", " ", content)
            label_l = pending_label.lower()

            # Only the three definition blocks under "## 0" are building blocks.
            # Match by label START so a "**Negative:** `<SHARED NEGATIVE>, ...`"
            # line (which merely contains the words) is never mistaken for one.
            if label_l.startswith("**quality prefix") and "background" in label_l:
                bg_prefix = content
            elif label_l.startswith("**quality prefix"):
                char_prefix = content
            elif label_l.startswith("**shared negative"):
                shared_neg = content
            else:
                # a real positive prompt
                is_bg = "<quality prefix (backgrounds)>" in content.lower()
                etype = "background" if is_bg else "character"
                positive = substitute(content, char_prefix, bg_prefix, shared_neg)
                negative = find_negative(lines, i, shared_neg, char_prefix, bg_prefix)
                base = slug(heading) or "scene"
                suffix = "bg" if is_bg else "char"
                name = unique(f"{base}_{suffix}", used_names)
                entries.append({"name": name, "type": etype,
                                "positive": positive, "negative": negative})
            pending_label = ""
            continue
        i += 1

    if not (char_prefix and bg_prefix and shared_neg):
        print("WARNING: could not capture all building blocks "
              f"(char={bool(char_prefix)} bg={bool(bg_prefix)} neg={bool(shared_neg)})",
              file=sys.stderr)
    return entries


def read_fence(lines, i):
    """lines[i] opens a ``` fence; return (inner_lines, index_after_close)."""
    block = []
    i += 1
    while i < len(lines) and not lines[i].strip().startswith("```"):
        block.append(lines[i])
        i += 1
    return block, i + 1  # skip closing fence


def find_negative(lines, start, shared_neg, char_prefix, bg_prefix):
    """Scan forward a few lines for the bold Negative line that follows a prompt."""
    for j in range(start, min(start + 4, len(lines))):
        s = lines[j].strip()
        if s.lower().startswith("**negative:**"):
            m = re.search(r"`([^`]*)`", s)
            if m:
                return substitute(m.group(1), char_prefix, bg_prefix, shared_neg)
            return shared_neg
        if s.startswith("```"):  # next prompt began first
            break
    return shared_neg


def substitute(text, char_prefix, bg_prefix, shared_neg):
    text = text.replace("<QUALITY PREFIX (backgrounds)>", bg_prefix)
    text = text.replace("<QUALITY PREFIX>", char_prefix)
    text = text.replace("<SHARED NEGATIVE>", shared_neg)
    return re.sub(r"\s+", " ", text).strip().strip(",").strip()


def unique(name, used):
    if name not in used:
        used[name] = 1
        return name
    used[name] += 1
    return f"{name}_{used[name]}"


def main():
    md = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_MD
    md = os.path.abspath(md)
    if not os.path.exists(md):
        sys.exit(f"not found: {md}")
    entries = parse(md)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=1)
    chars = sum(1 for e in entries if e["type"] == "character")
    bgs = sum(1 for e in entries if e["type"] == "background")
    print(f"parsed {len(entries)} prompts ({chars} character, {bgs} background)")
    print(f"wrote {OUT_JSON}")
    print("first 6:")
    for e in entries[:6]:
        print(f"  [{e['type'][:4]}] {e['name']}: {e['positive'][:60]}...")


if __name__ == "__main__":
    main()
