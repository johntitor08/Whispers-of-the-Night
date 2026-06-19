#!/usr/bin/env python3
"""img2img time-of-day variants: keep each location's composition, change only the lighting/phase.
Source = the existing background image; output = morning/noon/evening/night sprites."""
import json, os, random, sys, urllib.request, urllib.parse, uuid, mimetypes
from generate import load_config, Comfy, PROJECT_ROOT

cfg = load_config()
DENOISE = float(os.environ.get("PHASE_DENOISE", "0.45"))
OUT = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")
os.makedirs(OUT, exist_ok=True)

# phase -> (lighting prompt, denoise, extra negative)
PHASES = {
    "morning": ("early morning, soft pink and pale gold dawn light, gentle cool-warm glow, faint mist, fresh calm", 0.5, ""),
    "noon":    ("bright clear midday, blue sky, neutral white daylight, crisp soft shadows, vivid clean light", 0.55, "orange sky, sunset, dusk, dark"),
    "evening": ("late evening dusk, deep amber and rose sunset, long shadows, street lamps starting to glow", 0.4, ""),
    "night":   ("deep dark night, dark navy blue night sky, full moon and stars, only warm glowing lanterns and "
                "lit windows for light, dark shadows, wet cobblestone reflections, moody nocturnal", 0.72,
                "daylight, daytime, sunlight, sun, bright sky, blue sky, orange sky, sunset, overexposed"),
}
QUAL = "masterpiece, best quality, detailed anime visual novel background, atmospheric, same scene same composition, "
NEG = cfg["negative"] + ", people, person, crowd, human, character, text, watermark"

# locations: output_prefix -> source image (relative to project root)
LOCATIONS = {
    "town":   "Assets/Sprite/Scene/Background/ChatGPT Image 3 May 2026 18_29_47.png",
    "home":   "Assets/Sprite/Scene/Background/ComfyUI_01427_.png",
    "market": "Assets/Sprite/Scene/Background/ComfyUI_01430_.png",
    "gym":    "Assets/Sprite/Scene/Background/ComfyUI_01416_.png",
    "office": "Assets/Sprite/Scene/Background/ComfyUI_01423_.png",
    "church": "Assets/Sprite/Scene/Background/ComfyUI_01418_.png",
    "s1": "Assets/Sprite/Scene/Background/ComfyUI_01239_.png",
    "s2": "Assets/Sprite/Scene/Background/ComfyUI_01231_.png",
    "s3": "Assets/Sprite/Scene/Background/ComfyUI_01232_.png",
    "s4": "Assets/Sprite/Scene/Background/ComfyUI_01233_.png",
    "s5": "Assets/Sprite/Scene/Background/ChatGPT Image 3 May 2026 18_40_09.png",
    "s6": "Assets/Sprite/Scene/Background/ComfyUI_01241_.png",
    "s7": "Assets/Sprite/Scene/Background/ComfyUI_01249_.png",
    "room13": "Assets/Sprite/Scene/Background/ComfyUI_01768_.png",
    "room14": "Assets/Sprite/Scene/Background/ComfyUI_01769_.png",
    "room15": "Assets/Sprite/Scene/Background/ComfyUI_01776_.png",
    "room16": "Assets/Sprite/Scene/Background/ComfyUI_01926_.png",
    "room17": "Assets/Sprite/Scene/Background/ComfyUI_01928_.png",
    "room20": "Assets/Sprite/Scene/Background/ComfyUI_01931_.png",
    "room38": "Assets/Sprite/Scene/Background/ComfyUI_02105_.png",
    "room39": "Assets/Sprite/Scene/Background/ComfyUI_02125_.png",
    "room40": "Assets/Sprite/Scene/Background/ComfyUI_02126_.png",
    "room42": "Assets/Sprite/Scene/Background/ComfyUI_00166_.png",
}
if len(sys.argv) > 1:  # allow --only name1,name2
    only = set(sys.argv[1].split(","))
    LOCATIONS = {k: v for k, v in LOCATIONS.items() if k in only}


def upload_image(host, path):
    with open(path, "rb") as f:
        data = f.read()
    boundary = "----wotn" + uuid.uuid4().hex
    fname = os.path.basename(path)
    ctype = mimetypes.guess_type(fname)[0] or "image/png"
    body = b""
    body += f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{fname}\"\r\nContent-Type: {ctype}\r\n\r\n".encode()
    body += data + f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(host.rstrip("/") + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        info = json.loads(r.read().decode("utf-8"))
    return info["name"] if info.get("subfolder", "") == "" else f"{info['subfolder']}/{info['name']}"


def graph(src_name, prompt, name, denoise, extra_neg):
    s = cfg["sampler"]
    neg = NEG + (", " + extra_neg if extra_neg else "")
    return {
        "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": cfg["checkpoint"]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": prompt}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": neg}},
        "10": {"class_type": "LoadImage", "inputs": {"image": src_name}},
        "11": {"class_type": "VAEEncode", "inputs": {"pixels": ["10", 0], "vae": ["4", 2]}},
        "8": {"class_type": "KSampler", "inputs": {"model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0],
              "latent_image": ["11", 0], "seed": random.randint(0, 2**63 - 1), "steps": s["steps"], "cfg": s["cfg"],
              "sampler_name": s["sampler_name"], "scheduler": s["scheduler"], "denoise": denoise}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["4", 2]}},
        "12": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": name}},
    }


comfy = Comfy(cfg["comfy_host"])
for loc, rel in LOCATIONS.items():
    src = os.path.join(PROJECT_ROOT, rel)
    if not os.path.isfile(src):
        print("MISSING source:", src); continue
    up = upload_image(cfg["comfy_host"], src)
    print(f"[{loc}] uploaded -> {up}")
    for phase, (light, denoise, eneg) in PHASES.items():
        name = f"bgp_{loc}_{phase}"
        imgs = comfy.wait(comfy.queue(graph(up, QUAL + light, name, denoise, eneg)))
        for img in imgs:
            d = comfy.view(img["filename"], img.get("subfolder", ""), "output")
            with open(os.path.join(OUT, img["filename"]), "wb") as fh:
                fh.write(d)
            print("  ok ->", img["filename"])
