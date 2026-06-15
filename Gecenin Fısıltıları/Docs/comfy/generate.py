#!/usr/bin/env python3
"""
Whispers of the Night - ComfyUI batch image generator.

Drives a local ComfyUI server over its HTTP API to (re)generate the game's
characters / backgrounds / items from the prompt lists in Docs/, and downloads
each result straight into the matching Assets/ folder with the project's naming
convention (e.g. bg_dry_well_00001_.png).

No third-party packages required - Python 3.8+ standard library only.

Prompts come from:
  Docs/prompts_characters.txt  (one positive prompt per line)
  Docs/prompts_backgrounds.txt
  Docs/prompts_items.txt
Names come from the matching section of:
  Docs/prompts_filename_order.txt   (line N of prompts == name N of section)

Two generation modes:
  --mode simple   (default) builds a clean txt2img graph in code from config.json
                  (checkpoint + sampler + size). Reliable, no extra custom nodes.
  --mode api      loads an API-format workflow JSON (config.categories[*].workflow_api)
                  exported from your real ComfyUI workflow and only patches the
                  positive prompt, the SaveImage filename, and the seeds. Use this
                  to keep FaceDetailer / LoRAs / any custom nodes intact.

Examples:
  python generate.py --category background
  python generate.py --category all --missing
  python generate.py --category character --only char_voss,char_maren
  python generate.py --category background --mode api
  python generate.py --category item --dry-run
  python generate.py --category background --host http://127.0.0.1:8188
"""

import argparse
import json
import os
import random
import sys
import time
import uuid
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))  # the Unity project folder


# --------------------------------------------------------------------------- IO

def load_config():
    with open(os.path.join(HERE, "config.json"), "r", encoding="utf-8") as f:
        return json.load(f)


def read_prompts(path):
    """Return the non-empty, stripped lines of a prompt file."""
    with open(path, "r", encoding="utf-8") as f:
        return [ln.strip() for ln in f if ln.strip()]


def read_names(order_path, section):
    """Parse prompts_filename_order.txt; return the ordered names of one section.

    File looks like:
        === character ===
        01\tchar_maren
        02\tchar_corvin
        === background ===
        01\tbg_redsky_burning
        ...
    """
    names, current = [], None
    with open(order_path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("===") and line.endswith("==="):
                current = line.strip("= ").strip()
                continue
            if current != section:
                continue
            # "01\tchar_maren" or "01  char_maren"
            parts = line.replace("\t", " ").split(None, 1)
            names.append(parts[1].strip() if len(parts) == 2 else parts[0].strip())
    return names


def build_items(cfg, category):
    """Zip prompts with names for a category -> [(name, prompt), ...]."""
    c = cfg["categories"][category]
    prompts = read_prompts(os.path.join(HERE, c["prompts"]))
    names = read_names(os.path.join(HERE, cfg["filename_order"]), c["order_section"])
    if len(prompts) != len(names):
        print(f"WARNING [{category}]: {len(prompts)} prompts but {len(names)} names; "
              f"pairing the first {min(len(prompts), len(names))}.", file=sys.stderr)
    return list(zip(names, prompts))


# ----------------------------------------------------------------- graph builders

def build_simple_graph(cfg, prompt, name, width, height):
    """A clean txt2img API graph from config (no custom nodes)."""
    s = cfg["sampler"]
    return {
        "4": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": cfg["checkpoint"]}},
        "5": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["4", 1], "text": prompt}},
        "6": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["4", 1], "text": cfg["negative"]}},
        "7": {"class_type": "EmptyLatentImage",
              "inputs": {"width": width, "height": height, "batch_size": 1}},
        "8": {"class_type": "KSampler",
              "inputs": {"model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0],
                         "latent_image": ["7", 0], "seed": random.randint(0, 2**63 - 1),
                         "steps": s["steps"], "cfg": s["cfg"],
                         "sampler_name": s["sampler_name"], "scheduler": s["scheduler"],
                         "denoise": s["denoise"]}},
        "9": {"class_type": "VAEDecode",
              "inputs": {"samples": ["8", 0], "vae": ["4", 2]}},
        "10": {"class_type": "SaveImage",
               "inputs": {"images": ["9", 0], "filename_prefix": name}},
    }


# class types that only exist to feed prompts / preview in the UI graph and must
# not survive into an automated run.
_STRIP_TYPES = ("PreviewImage", "Image Comparer (rgthree)", "SaveImageWebsocket")
_INSPIRE_HINT = ("Inspire", "LoadPromptsFromFile", "UnzipPrompt")


def patch_api_graph(graph, prompt, name):
    """Patch an API-format workflow: set the positive prompt + every SaveImage
    filename, randomize seeds, and drop UI-only / prompt-loader nodes."""
    graph = json.loads(json.dumps(graph))  # deep copy

    # drop Inspire prompt-loaders and preview/compare nodes
    for nid in list(graph.keys()):
        ct = graph[nid].get("class_type", "")
        if ct in _STRIP_TYPES or any(h in ct for h in _INSPIRE_HINT):
            del graph[nid]

    # find the positive CLIPTextEncode = the node feeding a sampler's "positive"
    positive_ids = set()
    for node in graph.values():
        ins = node.get("inputs", {})
        for key in ("positive",):
            ref = ins.get(key)
            if isinstance(ref, list) and len(ref) == 2 and str(ref[0]) in graph:
                positive_ids.add(str(ref[0]))

    for nid, node in graph.items():
        ct = node.get("class_type", "")
        ins = node.setdefault("inputs", {})
        if ct == "CLIPTextEncode" and (nid in positive_ids or "text" in ins):
            if nid in positive_ids:
                ins["text"] = prompt
        if ct == "SaveImage":
            ins["filename_prefix"] = name
        if ct in ("KSampler", "KSamplerAdvanced", "FaceDetailer", "SamplerCustom"):
            if "seed" in ins or ct != "SamplerCustom":
                ins["seed"] = random.randint(0, 2**63 - 1)
            if "noise_seed" in ins:
                ins["noise_seed"] = random.randint(0, 2**63 - 1)

    # if no node was confidently identified as positive, fall back: any
    # CLIPTextEncode whose text != negative gets the prompt.
    if not positive_ids:
        for node in graph.values():
            if node.get("class_type") == "CLIPTextEncode":
                node["inputs"]["text"] = prompt
                break
    return graph


def load_api_workflow(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "nodes" in data and "last_node_id" in data:
        raise SystemExit(
            f"{os.path.basename(path)} is a UI workflow, not API format.\n"
            "In ComfyUI: Settings > enable 'Dev mode', then menu > "
            "'Save (API Format)', and point config.workflow_api at that file.")
    return data


# --------------------------------------------------------------------- comfy api

class Comfy:
    def __init__(self, host):
        self.host = host.rstrip("/")
        self.cid = uuid.uuid4().hex

    def _req(self, path, data=None):
        url = f"{self.host}{path}"
        if data is not None:
            body = json.dumps(data).encode("utf-8")
            req = urllib.request.Request(url, data=body,
                                         headers={"Content-Type": "application/json"})
        else:
            req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))

    def queue(self, graph):
        return self._req("/prompt", {"prompt": graph, "client_id": self.cid})["prompt_id"]

    def history(self, pid):
        return self._req(f"/history/{pid}")

    def view(self, filename, subfolder, ftype):
        q = urllib.parse.urlencode({"filename": filename, "subfolder": subfolder, "type": ftype})
        with urllib.request.urlopen(f"{self.host}/view?{q}", timeout=60) as r:
            return r.read()

    def wait(self, pid, timeout=600):
        start = time.time()
        while time.time() - start < timeout:
            hist = self.history(pid)
            if pid in hist:
                entry = hist[pid]
                status = entry.get("status", {})
                if status.get("status_str") == "error":
                    raise RuntimeError(f"ComfyUI reported an error for {pid}: "
                                       f"{json.dumps(status)[:400]}")
                outputs = entry.get("outputs", {})
                imgs = []
                for node_out in outputs.values():
                    for img in node_out.get("images", []):
                        if img.get("type") == "output":
                            imgs.append(img)
                if imgs:
                    return imgs
            time.sleep(1.5)
        raise TimeoutError(f"timed out waiting for {pid}")


# --------------------------------------------------------------------------- main

def main():
    cfg = load_config()
    ap = argparse.ArgumentParser(description="Batch-generate WoN art via ComfyUI.")
    ap.add_argument("--category", required=True,
                    choices=list(cfg["categories"].keys()) + ["all"])
    ap.add_argument("--mode", choices=["simple", "api"], default="simple")
    ap.add_argument("--only", default="", help="comma-separated names to (re)generate")
    ap.add_argument("--missing", action="store_true",
                    help="skip names that already have a file in the out folder")
    ap.add_argument("--limit", type=int, default=0, help="cap how many to generate")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--dry-run", action="store_true", help="print the plan, generate nothing")
    args = ap.parse_args()

    only = {n.strip() for n in args.only.split(",") if n.strip()}
    categories = list(cfg["categories"].keys()) if args.category == "all" else [args.category]
    comfy = Comfy(args.host)

    total_ok = total_skip = total_fail = 0
    for category in categories:
        ccfg = cfg["categories"][category]
        out_dir = os.path.join(PROJECT_ROOT, ccfg["out"])
        os.makedirs(out_dir, exist_ok=True)
        items = build_items(cfg, category)

        api_graph = None
        if args.mode == "api":
            wf = os.path.join(HERE, ccfg["workflow_api"])
            if not os.path.exists(wf):
                print(f"SKIP [{category}]: api mode needs {ccfg['workflow_api']} "
                      f"(export it from ComfyUI as API format). See README.", file=sys.stderr)
                continue
            api_graph = load_api_workflow(wf)

        print(f"\n=== {category}  ({len(items)} prompts -> {ccfg['out']}) ===")
        done_in_cat = 0
        for name, prompt in items:
            if only and name not in only:
                continue
            if args.missing and _already_present(out_dir, name):
                print(f"  skip  {name} (exists)")
                total_skip += 1
                continue
            if args.limit and done_in_cat >= args.limit:
                break

            if args.dry_run:
                print(f"  plan  {name}  <- {prompt[:60]}...")
                done_in_cat += 1
                continue

            if args.mode == "simple":
                graph = build_simple_graph(cfg, prompt, name, ccfg["width"], ccfg["height"])
            else:
                graph = patch_api_graph(api_graph, prompt, name)

            try:
                pid = comfy.queue(graph)
                imgs = comfy.wait(pid)
                for img in imgs:
                    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                    dest = os.path.join(out_dir, img["filename"])
                    with open(dest, "wb") as fh:
                        fh.write(data)
                    print(f"  ok    {img['filename']}")
                total_ok += 1
                done_in_cat += 1
            except urllib.error.URLError as e:
                print(f"  FAIL  {name}: cannot reach ComfyUI at {args.host} ({e}). "
                      f"Is the server running?", file=sys.stderr)
                total_fail += 1
                return 2
            except Exception as e:  # noqa: BLE001 - report and continue the batch
                print(f"  FAIL  {name}: {e}", file=sys.stderr)
                total_fail += 1

    print(f"\nDone. ok={total_ok} skipped={total_skip} failed={total_fail}")
    if total_ok:
        print("New PNGs are in the Assets/ folders - switch to Unity to let it import them.\n"
              "If they import as plain textures, set Texture Type = Sprite (2D and UI) to match.")
    return 1 if total_fail else 0


def _already_present(out_dir, name):
    """True if any file in out_dir starts with the SaveImage prefix (ComfyUI
    appends a _00001_ counter, so we match by prefix)."""
    if not os.path.isdir(out_dir):
        return False
    return any(f.startswith(name) and f.lower().endswith(".png") for f in os.listdir(out_dir))


if __name__ == "__main__":
    sys.exit(main())
