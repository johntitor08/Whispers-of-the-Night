#!/usr/bin/env python3
"""Night variants for interior ROOM backgrounds (kitchen=bgs17, library/living=bgs14).
The earlier bgp_room*_night used denoise 0.72 and DESTROYED the room layout. Here we
use a low-ish denoise so the furniture/composition stays, only the lighting goes night,
plus a light PIL dim. Outputs new files (…_nightv2) so the bad originals are untouched."""
import io, os, random, sys, uuid, mimetypes, json, urllib.request
from PIL import Image, ImageEnhance
from generate import load_config, Comfy, PROJECT_ROOT

cfg = load_config()
# Low denoise keeps the room composition; img2img alone won't darken the bright
# windows, so a deterministic night colour-grade (dim + cool navy) sells the night.
DENOISE = float(os.environ.get("ROOM_DENOISE", "0.45"))
BRIGHTNESS = float(os.environ.get("ROOM_BRIGHTNESS", "0.5"))
NAVY_BLEND = float(os.environ.get("ROOM_NAVY", "0.16"))   # blend toward night-navy
CONTRAST = float(os.environ.get("ROOM_CONTRAST", "1.05"))
BG = os.path.join(PROJECT_ROOT, "Assets", "Sprite", "Scene", "Background")

# role -> (source morning file, output prefix)
ROOMS = {
    "kitchen": ("bgp_room17_morning_00001_.png", "bgp_room17_nightv2"),
    "library": ("bgp_room14_morning_00001_.png", "bgp_room14_nightv2"),
}
if len(sys.argv) > 1:
    only = set(sys.argv[1].split(","))
    ROOMS = {k: v for k, v in ROOMS.items() if k in only}

POS = ("same room, same furniture, same layout, same composition, same camera angle, "
       "cozy interior at night, late night, pitch black darkness outside the windows, "
       "very dark night sky outside, dark windows showing only black night and faint moonlight, "
       "interior lit only by warm indoor lamps, warm glowing lamp light, soft warm pools of light, "
       "dim moody low-key night lighting, deep shadows, calm nocturnal atmosphere, "
       "detailed anime visual novel background")
NEG = (cfg["negative"] + ", daylight, daytime, sunlight, sun, bright sky, blue sky, "
       "sunbeam, bright window, sunlit window, glowing daylight window, white window, "
       "overexposed, washed out, harsh light, people, person, character, "
       "text, words, signage, watermark")


def upload_image(host, path):
    with open(path, "rb") as f:
        data = f.read()
    boundary = "----wotn" + uuid.uuid4().hex
    fname = os.path.basename(path)
    ctype = mimetypes.guess_type(fname)[0] or "image/png"
    body = b""
    body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; "
             f"filename=\"{fname}\"\r\nContent-Type: {ctype}\r\n\r\n").encode()
    body += data + (f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\n"
                    f"true\r\n--{boundary}--\r\n").encode()
    req = urllib.request.Request(host.rstrip("/") + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        info = json.loads(r.read().decode("utf-8"))
    return info["name"] if info.get("subfolder", "") == "" else f"{info['subfolder']}/{info['name']}"


def graph(src_name, name):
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
        "12": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": name}},
    }


comfy = Comfy(cfg["comfy_host"])
print(f"denoise={DENOISE} brightness={BRIGHTNESS} rooms={list(ROOMS)}")
for role, (srcf, outprefix) in ROOMS.items():
    src = os.path.join(BG, srcf)
    if not os.path.isfile(src):
        print("MISSING:", src); continue
    up = upload_image(cfg["comfy_host"], src)
    print(f"[{role}] {srcf} -> uploaded {up}")
    imgs = comfy.wait(comfy.queue(graph(up, outprefix)))
    for img in imgs:
        d = comfy.view(img["filename"], img.get("subfolder", ""), "output")
        out = os.path.join(BG, outprefix + ".png")
        im = Image.open(io.BytesIO(d)).convert("RGB")
        # night colour-grade: dim, cool navy blend, slight contrast
        if BRIGHTNESS != 1.0:
            im = ImageEnhance.Brightness(im).enhance(BRIGHTNESS)
        if NAVY_BLEND > 0:
            navy = Image.new("RGB", im.size, (16, 26, 64))
            im = Image.blend(im, navy, NAVY_BLEND)
        if CONTRAST != 1.0:
            im = ImageEnhance.Contrast(im).enhance(CONTRAST)
        im.save(out)
        print("  saved ->", os.path.basename(out))
