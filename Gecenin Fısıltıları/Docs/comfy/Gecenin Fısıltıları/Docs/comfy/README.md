# ComfyUI batch art generation

Automates (re)generating the game's **characters / backgrounds / items** by driving
a local ComfyUI server over its HTTP API and saving each result straight into the
matching `Assets/` folder with the project's naming convention.

Everything here is data-driven by the prompt lists already in `Docs/`:

| category   | prompts file                | names (section of `prompts_filename_order.txt`) | output folder                    | size      |
|------------|-----------------------------|--------------------------------------------------|----------------------------------|-----------|
| background | `prompts_backgrounds.txt`   | `background` (17)                                 | `Assets/Sprite/Scene/Background` | 1456×816  |
| character  | `prompts_characters.txt`    | `character` (28)                                  | `Assets/Sprite/Scene/Character`  | 832×1216  |
| item       | `prompts_items.txt`         | `item` (28)                                       | `Assets/Sprite/Icon`             | 1024×1024 |

Line *N* of a prompts file is paired with name *N* of that section, so
`bg_dry_well` is generated from line 3 of `prompts_backgrounds.txt`, etc. ComfyUI
appends a `_00001_` counter, giving the existing convention `bg_dry_well_00001_.png`.

## Requirements

- **ComfyUI running** locally (default `http://127.0.0.1:8188`) with the checkpoint
  in `config.json` available (`JANKUTrainedNoobaiRouwei_v50.safetensors`). For
  `--mode api` (FaceDetailer etc.) the matching custom nodes/models must be installed
  too — the same ones your `WoN_batch_*.json` workflows already use.
- **Python 3.8+** — standard library only, no `pip install` needed.

## Usage

```bash
cd "Docs/comfy"

# preview what would run (no server needed)
python generate.py --category all --dry-run

# generate everything (simple, reliable graph)
python generate.py --category all

# only the ones missing from Assets/ (good after adding a new prompt+name)
python generate.py --category background --missing

# just a few, by name
python generate.py --category character --only char_voss,char_maren,char_aslude

# point at a remote / non-default server
python generate.py --category item --host http://192.168.1.50:8188
#   (or set COMFY_HOST in the environment)
```

Flags: `--category {background|character|item|all}`, `--mode {simple|api}`,
`--only a,b,c`, `--missing`, `--limit N`, `--host URL`, `--dry-run`.

## Two modes

- **`--mode simple` (default)** builds a clean txt2img graph in code from
  `config.json` (checkpoint + sampler + size). No custom nodes required — works on
  any ComfyUI that has the checkpoint. Best for backgrounds and items.

- **`--mode api`** loads an **API-format** workflow JSON and only patches the
  positive prompt, the `SaveImage` filename, and the seeds — keeping FaceDetailer,
  LoRAs, and any custom nodes exactly as in your real workflow. Recommended for
  **characters** (face refinement).

  To produce the API JSON once: open the workflow in ComfyUI →
  *Settings → enable "Dev mode"* → menu **Save (API Format)** → save it next to this
  file as the name in `config.json` (`WoN_batch_characters_api.json`,
  `WoN_batch_backgrounds_api.json`, `WoN_batch_items_api.json`). The script detects a
  UI-format file and tells you if you pointed it at the wrong export.

## Changing the art

- **Reword a look:** edit the line in `prompts_*.txt`, then
  `python generate.py --category <cat> --only <name>`.
- **Add a new asset:** append a prompt line *and* a matching `NN  <name>` line in the
  same section of `prompts_filename_order.txt` (keep them in the same order), then
  `--missing` will pick it up.
- **Different model / sampler / size:** edit `config.json`.

## After generating

New PNGs land in the `Assets/` folders; switch focus to Unity and it imports them.
If they come in as plain textures, set **Texture Type = Sprite (2D and UI)** (or apply
the project's sprite import preset) so they match the existing art. The dialogue
backgrounds and Day 2+ scene mapping are wired by **sprite name** in the scenario
`DialogueNode.backgroundImage` fields — regenerating a name in place (same
`bg_*`/`char_*` prefix) keeps those references valid.
