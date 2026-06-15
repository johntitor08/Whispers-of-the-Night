#!/usr/bin/env python3
"""
Whispers of the Night - ComfyUI batch image generator.

Drives a local ComfyUI server over its HTTP API to (re)generate the game's art
and downloads each result straight into the matching Assets/ folder with the
project's naming convention.

Sources:
  * Flat lists  (--category background|character|item) from the prompts_*.txt
    files paired with prompts_filename_order.txt.
  * Scene library (--category scene) parsed from ComfyUI_Scene_Prompts.md into
    scene_prompts.json - the art-directed, per-scene/per-character prompts with
    their own per-prompt negatives (Day-1 Serena scenes, every NPC, origin-arc
    plates, etc.). Characters -> 832x1216, backgrounds -> 1216x832, written to
    Assets/Sprite/Scene/Generated/ so nothing curated gets overwritten.

No third-party packages required - Python 3.8+ standard library only.

Two generation modes (flat categories only): --mode simple (default, builds a
clean txt2img graph from config) or --mode api (loads an API-format workflow
export to keep FaceDetailer etc.). Scene mode always uses the simple graph
because each entry carries its own negative and per-type size.

Examples:
  python generate.py --category scene                 # the whole scene library
  python generate.py --category scene --reparse       # re-read the .md first
  python generate.py --category scene --only scene_1_bg,maren_char
  python generate.py --category background --missing
  python generate.py --category all                   # background + character + item
  python generate.py --category character --mode api
  python generate.py --category scene --dry-run
"""

import argparse
import json
import os
import random
import subprocess
import sys
import time
import uuid
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))  # the Unity project folder
FLAT = ("background", "character", "item")


# --------------------------------------------------------------------------- IO

def load_config():
    with open(os.path.join(HERE, "config.json"), "r", encoding="utf-8") as f:
        return json.load(f)


def read_prompts(path):
    with open(path, "r", encoding="utf-8") as f:
        return [ln.strip() for ln in f if ln.strip()]


def read_names(order_path, section):
    """Ordered names of one '=== section ===' of prompts_filename_order.txt."""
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
            parts = line.replace("\t", " ").split(None, 1)
            names.append(parts[1].strip() if len(parts) == 2 else parts[0].strip())
    return names


# ------------------------------------------------------------------ job collection

def collect_jobs(cfg, category, reparse=False):
    """Return [ {name, positive, negative, width, height, out_dir}, ... ]."""
    if category == "scene":
        return _scene_jobs(cfg, reparse)

    c = cfg["categories"][category]
    prompts = read_prompts(os.path.join(HERE, c["prompts"]))
    names = read_names(os.path.join(HERE, cfg["filename_order"]), c["order_section"])
    if len(prompts) != len(names):
        print(f"WARNING [{category}]: {len(prompts)} prompts vs {len(names)} names; "
              f"pairing first {min(len(prompts), len(names))}.", file=sys.stderr)
    out_dir = os.path.join(PROJECT_ROOT, c["out"])
    return [{"name": nm, "positive": pr, "negative": cfg["negative"],
             "width": c["width"], "height": c["height"], "out_dir": out_dir}
            for nm, pr in zip(names, prompts)]


def _scene_jobs(cfg, reparse):
    s = cfg["scene"]
    json_path = os.path.join(HERE, s["json"])
    if reparse or not os.path.exists(json_path):
        parser = os.path.join(HERE, "parse_scene_prompts.py")
        print(f"  (parsing {os.path.basename(s['source_md'])} -> {s['json']})")
        subprocess.run([sys.executable, parser], check=True)
    with open(json_path, "r", encoding="utf-8") as f:
        entries = json.load(f)
    jobs = []
    for e in entries:
        t = s[e["type"]]            # "character" / "background" block
        jobs.append({"name": e["name"], "positive": e["positive"],
                     "negative": e["negative"], "width": t["width"],
                     "height": t["height"], "out_dir": os.path.join(PROJECT_ROOT, t["out"])})
    return jobs


# ----------------------------------------------------------------- graph builders

def build_simple_graph(cfg, prompt, name, width, height, negative=None):
    s = cfg["sampler"]
    return {
        "4": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": cfg["checkpoint"]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": prompt}},
        "6": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["4", 1], "text": negative if negative else cfg["negative"]}},
        "7": {"class_type": "EmptyLatentImage",
              "inputs": {"width": width, "height": height, "batch_size": 1}},
        "8": {"class_type": "KSampler",
              "inputs": {"model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0],
                         "latent_image": ["7", 0], "seed": random.randint(0, 2**63 - 1),
                         "steps": s["steps"], "cfg": s["cfg"],
                         "sampler_name": s["sampler_name"], "scheduler": s["scheduler"],
                         "denoise": s["denoise"]}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["4", 2]}},
        "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": name}},
    }


_STRIP_TYPES = ("PreviewImage", "Image Comparer (rgthree)", "SaveImageWebsocket")
_INSPIRE_HINT = ("Inspire", "LoadPromptsFromFile", "UnzipPrompt")


def patch_api_graph(graph, prompt, name):
    graph = json.loads(json.dumps(graph))
    for nid in list(graph.keys()):
        ct = graph[nid].get("class_type", "")
        if ct in _STRIP_TYPES or any(h in ct for h in _INSPIRE_HINT):
            del graph[nid]
    positive_ids = set()
    for node in graph.values():
        ref = node.get("inputs", {}).get("positive")
        if isinstance(ref, list) and len(ref) == 2 and str(ref[0]) in graph:
            positive_ids.add(str(ref[0]))
    for nid, node in graph.items():
        ct = node.get("class_type", "")
        ins = node.setdefault("inputs", {})
        if ct == "CLIPTextEncode" and nid in positive_ids:
            ins["text"] = prompt
        if ct == "SaveImage":
            ins["filename_prefix"] = name
        if ct in ("KSampler", "KSamplerAdvanced", "FaceDetailer"):
            ins["seed"] = random.randint(0, 2**63 - 1)
            if "noise_seed" in ins:
                ins["noise_seed"] = random.randint(0, 2**63 - 1)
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
            "In ComfyUI: Settings > 'Dev mode', then menu > 'Save (API Format)'.")
    return data


# --------------------------------------------------------------------- comfy api

class Comfy:
    def __init__(self, host):
        self.host = host.rstrip("/")
        self.cid = uuid.uuid4().hex

    def _req(self, path, data=None):
        url = f"{self.host}{path}"
        if data is not None:
            req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"),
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
                if entry.get("status", {}).get("status_str") == "error":
                    raise RuntimeError(f"ComfyUI error: {json.dumps(entry['status'])[:400]}")
                imgs = [img for out in entry.get("outputs", {}).values()
                        for img in out.get("images", []) if img.get("type") == "output"]
                if imgs:
                    return imgs
            time.sleep(1.5)
        raise TimeoutError(f"timed out waiting for {pid}")


def _present(out_dir, name):
    if not os.path.isdir(out_dir):
        return False
    return any(f.startswith(name) and f.lower().endswith(".png") for f in os.listdir(out_dir))


# --------------------------------------------------------------------------- main

def main():
    cfg = load_config()
    ap = argparse.ArgumentParser(description="Batch-generate WoN art via ComfyUI.")
    ap.add_argument("--category", required=True, choices=list(FLAT) + ["scene", "all"])
    ap.add_argument("--mode", choices=["simple", "api"], default="simple")
    ap.add_argument("--only", default="", help="comma-separated names to (re)generate")
    ap.add_argument("--missing", action="store_true", help="skip names already on disk")
    ap.add_argument("--limit", type=int, default=0, help="cap how many to generate per category")
    ap.add_argument("--reparse", action="store_true", help="(scene) re-parse the .md first")
    ap.add_argument("--host", default=os.environ.get("COMFY_HOST", cfg["comfy_host"]))
    ap.add_argument("--dry-run", action="store_true", help="print the plan, generate nothing")
    args = ap.parse_args()

    only = {n.strip() for n in args.only.split(",") if n.strip()}
    categories = list(FLAT) if args.category == "all" else [args.category]
    comfy = Comfy(args.host)
    ok = skip = fail = 0

    for category in categories:
        jobs = collect_jobs(cfg, category, args.reparse)

        api_graph = None
        use_api = args.mode == "api" and category in FLAT
        if args.mode == "api" and category == "scene":
            print("note: scene mode always uses the simple graph (per-entry negatives).")
        if use_api:
            wf = os.path.join(HERE, cfg["categories"][category]["workflow_api"])
            if not os.path.exists(wf):
                print(f"SKIP [{category}]: api mode needs {os.path.basename(wf)} "
                      f"(export API format from ComfyUI).", file=sys.stderr)
                continue
            api_graph = load_api_workflow(wf)

        print(f"\n=== {category}  ({len(jobs)} prompts) ===")
        done = 0
        for job in jobs:
            name = job["name"]
            if only and name not in only:
                continue
            if args.missing and _present(job["out_dir"], name):
                print(f"  skip  {name} (exists)")
                skip += 1
                continue
            if args.limit and done >= args.limit:
                break
            if args.dry_run:
                rel = os.path.relpath(job["out_dir"], PROJECT_ROOT)
                print(f"  plan  {name} -> {rel}  ({job['width']}x{job['height']})")
                done += 1
                continue

            if use_api:
                graph = patch_api_graph(api_graph, job["positive"], name)
            else:
                graph = build_simple_graph(cfg, job["positive"], name,
                                           job["width"], job["height"], job["negative"])
            try:
                os.makedirs(job["out_dir"], exist_ok=True)
                imgs = comfy.wait(comfy.queue(graph))
                for img in imgs:
                    data = comfy.view(img["filename"], img.get("subfolder", ""), "output")
                    with open(os.path.join(job["out_dir"], img["filename"]), "wb") as fh:
                        fh.write(data)
                    print(f"  ok    {img['filename']}")
                ok += 1
                done += 1
            except urllib.error.URLError as e:
                print(f"  FAIL  {name}: cannot reach ComfyUI at {args.host} ({e}). "
                      f"Is the server running?", file=sys.stderr)
                return 2
            except Exception as e:  # noqa: BLE001 - report and keep going
                print(f"  FAIL  {name}: {e}", file=sys.stderr)
                fail += 1

    print(f"\nDone. ok={ok} skipped={skip} failed={fail}")
    if ok:
        print("New PNGs are under Assets/ - switch to Unity to import them "
              "(set Texture Type = Sprite if they import as plain textures).")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
