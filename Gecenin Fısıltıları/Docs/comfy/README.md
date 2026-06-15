# ComfyUI batch art generation

Automates (re)generating the game's art by driving a local ComfyUI server over
its HTTP API and saving each result straight into the matching `Assets/` folder.

Two prompt sources:

### 1. Flat lists — `--category background | character | item`

| category   | prompts file              | names section (`prompts_filename_order.txt`) | output folder                    | size      |
|------------|---------------------------|-----------------------------------------------|----------------------------------|-----------|
| background | `prompts_backgrounds.txt` | `background` (17)                              | `Assets/Sprite/Scene/Background` | 1456×816  |
| character  | `prompts_characters.txt`  | `character` (28)                              | `Assets/Sprite/Scene/Character`  | 832×1216  |
| item       | `prompts_items.txt`       | `item` (28)                                   | `Assets/Sprite/Icon`             | 1024×1024 |

Line *N* of a prompts file pairs with name *N* of that section. ComfyUI appends a
`_00001_` counter, giving the existing convention `bg_dry_well_00001_.png`.

### 2. Scene library — `--category scene`

`ComfyUI_Scene_Prompts.md` is the art-directed library (Day-1 Serena scenes, every
NPC with its own STYLE line, origin-arc plates, etc.) using `<QUALITY PREFIX>` /
`<QUALITY PREFIX (backgrounds)>` / `<SHARED NEGATIVE>` placeholders and a
**per-prompt** negative. `parse_scene_prompts.py` resolves all of that into
`scene_prompts.json` (88 prompts — 42 character, 46 background); `generate.py`
runs it automatically when needed (or force with `--reparse`).

Scene output is **non-destructive** — it goes to a separate tree so nothing curated
gets overwritten:

| type       | size      | output folder                              |
|------------|-----------|--------------------------------------------|
| character  | 832×1216  | `Assets/Sprite/Scene/Generated/Characters` |
| background | 1216×832  | `Assets/Sprite/Scene/Generated/Backgrounds`|

Names come from the markdown headings, e.g. `scene_1_bg`, `scene_1_char`,
`maren_char`, `ba_01_bg`, `the_entity_char`, `emptied_east_farms_bg`.

## Requirements

- **ComfyUI running** locally (default `http://127.0.0.1:8188`) with the checkpoint
  in `config.json` (`JANKUTrainedNoobaiRouwei_v50.safetensors`). For `--mode api`
  the same custom nodes/models your `WoN_batch_*.json` workflows use must be installed.
- **Python 3.8+** — standard library only, no `pip install`.

## Usage

```bash
cd "Docs/comfy"

python generate.py --category scene --dry-run     # preview the 88 scene prompts
python generate.py --category scene               # generate the whole scene library
python generate.py --category scene --reparse     # re-read the .md, then generate
python generate.py --category scene --only scene_1_bg,maren_char

python generate.py --category all                 # background + character + item
python generate.py --category background --missing
python generate.py --category character --mode api
python generate.py --category item --host http://192.168.1.50:8188
```

Flags: `--category {background|character|item|scene|all}`, `--mode {simple|api}`,
`--only a,b,c`, `--missing`, `--limit N`, `--reparse` (scene), `--host URL`, `--dry-run`.

## Two modes (flat categories)

- **`--mode simple` (default)** builds a clean txt2img graph from `config.json`.
  No custom nodes required. This is also what scene mode always uses (each scene
  entry carries its own negative and per-type size).
- **`--mode api`** loads an **API-format** workflow export and patches only the
  positive prompt, the `SaveImage` filename, and the seeds — keeping FaceDetailer,
  LoRAs, etc. Export it once in ComfyUI: *Settings → "Dev mode" → menu → Save (API
  Format)*, saved next to this file as the `workflow_api` name in `config.json`.

## Changing the art

- **Flat list:** edit the line in `prompts_*.txt`, then `--category <cat> --only <name>`.
  Add an asset by appending a prompt line + a matching `NN  <name>` line in the same
  section of `prompts_filename_order.txt`.
- **Scene library:** edit the prompt block in `ComfyUI_Scene_Prompts.md`, then
  `--category scene --reparse --only <name>`.
- **Model / sampler / sizes / folders:** edit `config.json`.

## After generating

New PNGs land under `Assets/` — switch focus to Unity and it imports them. If they
import as plain textures, set **Texture Type = Sprite (2D and UI)**. Dialogue/scene
backgrounds are wired by **sprite name** in `DialogueNode.backgroundImage`, so
regenerating a name in place keeps those references valid.
