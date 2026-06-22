#!/usr/bin/env python3
"""Dialogue headshot portraits, FACE-MATCHED to the existing full-body char sprites.
Auto-discovers every char_*.png, crops the top square (head + upper torso) and
img2img-refines it at LOW denoise so the face stays identical to the in-game sprite,
just cleaned into a bust portrait. Output: char_<name>_portrait.png (plain bg).
Usage: python gen_portraits.py            -> all chars missing a portrait
       python gen_portraits.py maren,voss -> just those
       FORCE=1 python gen_portraits.py    -> regenerate even if portrait exists"""
import io, os, glob, random, sys, uuid, json, urllib.request
from PIL import Image
from generate import load_config, Comfy, PROJECT_ROOT

cfg = load_config()
DENOISE = float(os.environ.get("PORTRAIT_DENOISE", "0.32"))
FORCE = os.environ.get("FORCE", "") not in ("", "0")
CHAR = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Character")

QUAL = ("masterpiece, best quality, highly detailed, anime visual novel art, "
        "semi-realistic anime style, soft cinematic lighting, painterly rendering, ")
POS = QUAL + ("close-up bust portrait, head and shoulders, face focus, same character, "
              "same face, same outfit, looking at viewer, plain soft background")
NEG = (cfg["negative"] + ", full body, legs, feet, multiple views, multiple people, "
       "extra heads, bad face, asymmetric eyes")

# discover char sprites (skip enemies + already-made portraits)
sources = {}
for p in sorted(glob.glob(os.path.join(CHAR, "char_*_00001_.png"))):
    name = os.path.basename(p)[len("char_"):-len("_00001_.png")]
    sources[name] = p
if len(sys.argv) > 1:
    only = set(sys.argv[1].split(","))
    sources = {k: v for k, v in sources.items() if k in only}


def upload_bytes(host, data, fname):
    boundary = "----wotn" + uuid.uuid4().hex
    body = b""
    body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; "
             f"filename=\"{fname}\"\r\nContent-Type: image/png\r\n\r\n").encode()
    body += data + (f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\n"
                    f"true\r\n--{boundary}--\r\n").encode()
    req = urllib.request.Request(host.rstrip("/") + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        info = json.loads(r.read().decode("utf-8"))
    return info["name"] if info.get("subfolder", "") == "" else f"{info['subfolder']}/{info['name']}"


def head_square(src):
    """Tight head+shoulders square crop, centered horizontally, top-aligned."""
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    side = int(h * 0.46)            # head + shoulders, not the whole torso
    side = min(side, w)
    x0 = max(0, (w - side) // 2)
    crop = im.crop((x0, 0, x0 + side, side))
    bg = Image.new("RGB", (832, 832), (245, 245, 245))
    crop = crop.resize((832, 832))
    bg.paste(crop.convert("RGB"), (0, 0), crop.split()[3] if crop.mode == "RGBA" else None)
    out = io.BytesIO(); bg.save(out, "PNG"); return out.getvalue()


def graph(src_name):
    s = cfg["sampler"]
    return {
        "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": cfg["checkpoint"]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": POS}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": NEG}},
        "10": {"class_type": "LoadImage", "inputs": {"image": src_name}},
        "11": {"class_type": "VAEEncode", "inputs": {"pixels": ["10", 0], "vae": ["4", 2]}},
        "8": {"class_type": "KSampler", "inputs": {"model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0],
              "latent_image": ["11", 0], "seed": random.randint(0, 2**63 - 1), "steps": s["steps"], "cfg": s["cfg"],
              "sampler_name": s["sampler_name"], "scheduler": s["scheduler"], "denoise": DENOISE}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["4", 2]}},
        "12": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": "portrait_tmp"}},
    }


comfy = Comfy(cfg["comfy_host"])
print(f"denoise={DENOISE} force={FORCE} chars={len(sources)}")
for name, src in sources.items():
    out = os.path.join(CHAR, f"char_{name}_portrait.png")
    if os.path.isfile(out) and not FORCE:
        print(f"[{name}] skip (exists)"); continue
    up = upload_bytes(cfg["comfy_host"], head_square(src), f"portsrc_{name}.png")
    imgs = comfy.wait(comfy.queue(graph(up)))
    for img in imgs:
        d = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        Image.open(io.BytesIO(d)).convert("RGB").save(out)
        print(f"[{name}] saved -> {os.path.basename(out)}")
