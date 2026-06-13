# ComfyUI Image → Game Wiring Map

Built by visually analyzing the 156 new images in `Assets/Sprite/Scene/{Character,Background}`.
All new PNGs are already imported as **Sprite** (Multiple mode, one sub-sprite each).

## Character portraits (speakerName → file)  — used for DialogueNode.speakerPortrait

| speakerName | file | notes |
|---|---|---|
| Serena | ComfyUI_00001_ | blonde, green eyes (main portrait) |
| Step Sister | ComfyUI_00042_ | bob, hoodie, "aniki" |
| Cashier | ComfyUI_00045_ | teal hair, apron |
| Coach | ComfyUI_00048_ | athletic man, gym |
| Officer | ComfyUI_00051_ | ponytail, tablet, office |
| Nun | ComfyUI_00054_ | grey hair, habit |
| Mireya | ComfyUI_00057_ | glasses, auburn braid, scout |
| Solen (distant) | ComfyUI_00060_ | silver hair, glasses, archivist |
| Maren | ComfyUI_00063_ | bun, shawl, candlelit |
| Voss | ComfyUI_00064_ | gothic coat, chains, antagonist |
| Elis | ComfyUI_00071_ | grey hair, glasses, clutching notes |
| EoW Operative | ComfyUI_00074_ | hooded, teal sigil |
| Chico | ComfyUI_00091_ | scarf, fingerless gloves, broker |
| The Echo | ComfyUI_00096_ | white-blue anomaly |
| Aslude | ComfyUI_00103_ | cap, coat, walking stick |
| Corvin | ComfyUI_00106_ | grey streak, scarf, somber |
| Eulogy | ComfyUI_00119_ | white+gold hooded robe, quill |
| Yara | ComfyUI_00120_ | dark hair, blue-rose shawl, grieving |
| Amara | ComfyUI_00122_ | Awamori, silver-blue, sigil halo |
| Awamori | ComfyUI_00123_ | Awamori, white robe, prismatic |
| Soyeon (voice) | ComfyUI_00124_ | oracle, gold star sigil |
| Zael (relay) | ComfyUI_00125_ | red hair, cyber, earpiece |
| Ondine (distant) | ComfyUI_00126_ | grey uniform, severe auditor |
| Zhen (distant) | ComfyUI_00127_ | white field-coat, red insignia |
| Bramwick | ComfyUI_00128_ | grey beard, leather apron |
| The Entity | ComfyUI_00129_ | silhouette, crimson beam |
| Petra | ComfyUI_00131_ | forge apron, orange eyes, fists |
| Rowan | ComfyUI_00132_ | white hair, contract-mark, captive |
| Kaelen | ComfyUI_00133_ | blueprint, bandaged arm, builder |
| Village Elder | ComfyUI_00134_ | white beard, staff |
| Lamplighter Mirel | ComfyUI_00135_ | cap, lanterns, night |
| Hollow Envoy | ComfyUI_00136_ | grey hood, blank eyes, Hollow Court |

**No portrait (narration / abstract):** Narrator, Voice of the Archives, Forgotten Soul — left unset.
**Unused extras:** 00005/00004/00003 (extra Serena poses → reserved for scene chars[]), 00121 (blonde library girl — ambiguous), 00130 (extra Shadow Garden officer).

## Serena scene poses (for SceneEvent.chars[] / per Day-1 scene)

| file | scene/use |
|---|---|
| 00003 | town street full-body (Scene 1/3) |
| 00004 / 00005 | waving (Scene 1 greeting) |
| 00008 / 00009 | green dress + map (Scene 2 strategy) |
| 00014 | waterside (Scene 3 lakeside) |
| 00029 | candlelit temple dress (Scene 6) |
| 00032 | sunset (Scene 7) |
| 00035 | cozy sweater + lantern (Scene 8) |
| 00026 / 00038 | bedroom/nightwear (Scene 9) |
| 00017 | hooded forest/potion (special) |

## Backgrounds → bgs[] indices — *Phase 2 WIRED ✓*

Final picks (alternates in parentheses). Wired into SceneEvent.bgs[]:

| bgs[] | scene (code) | location | WIRED file | alternates |
|---|---|---|---|---|
| 0 | Scene 1 | town street | **00006** | 00007, 00018, 00019 |
| 1 | Scene 2 | war-table room | **00010** | 00011, 00012, 00013, 00021 |
| 2 | Scene 3 | lakeside | **00023** | 00015, 00016, 00022 |
| 3 | Scene 4–5 | forest / clearing | **00024** | 00025; clearing 00027, 00028 |
| 4 | Scene 6 | temple interior | **00030** | 00031 |
| 5 | Scene 7 | sunset hilltop | **00033** | 00034 |
| 6 | Scene 8 | porch (night) | **00036** | 00037 |
| 7 | Scene 9 | bedroom | **00039** | 00040 |
| 8 | Gym | modern gym | **00049** | 00050 |
| 9 | Office | game-dev office | **00052** | 00053 |
| 10 | Church | chapel | **00055** | 00056 |
| 11 | Home | living room | **00043** | 00044 |
| 12 | Market | shop interior | **00046** | 00047 |

Notes: 00020/00058/00059 = archive/records study plates (origin-arc, not SceneEvent slots).

### Still TODO (secondary, not yet wired)
- House sub-rooms bgs[13–17,20] (bedroom/tv/kitchen/bathroom/garden), garden-hole bgs[38], pool bgs[39] — not yet located among backgrounds.
- Origin-arc location plates (used as ambience, not SceneEvent.bgs) — optional.

## Origin-arc / Day 2–4 dialogue backgrounds (DialogueNode.backgroundImage)

DialogueManager renders `currentNode.backgroundImage` (DialogueManager.cs:177). Matched each
Day 2–4 / origin dialogue to a location plate by filename keyword. **368 nodes** wired
(Day 1 skipped — SceneEvent-driven; ambiguous Serena personal/room scenes left blank).

Plate index used:
| location | plate | location | plate |
|---|---|---|---|
| sealed/echo chamber | 00097 | dry well (Aslude) | 00105 |
| shadow garden / storehouse | 00090 | cart on night road | 00109 |
| false 2nd wall / pedestal | 00111 | Hollow Court hall | 00152 |
| Voss office / ledger | 00078 | Maren kitchen | 00069 |
| town gate | 00094 | Maren door | 00086 |
| Brahma study / reading | 00065 | Elis archive | 00062 |
| grand archive (Eulogy/Solen) | 00061 | night street (Mireya/FE) | 00088 |
| tavern (Chico) | 00092 | dark meeting (Corvin) | 00101 |
| emptied farms | 00137 | Maren night meeting | 00102 |
| dimensional crossing (Awamori) | 00146 | Day2–4 church/gym/home/market/office | 00055/00049/00043/00046/00052 |

Other origin plates available to swap in: 00020/00058/00059/00073 (archives/records), 00075/00076/00140 (chamber approach), 00078, 00080 (war-table), 00082 (contract note), 00084/00067/00068 (night exteriors), 00089 (storehouse), 00093/00115 (tavern/meeting), 00094 (gate), 00104 (well alt), 00107 (cloister), 00111/00113 (wall/slot), 00156 (Hollow hall alt), 00137 (farms), 00146 (crossing).

## Status
- ✓ **499 DialogueNode.speakerPortrait** wired by speakerName (EN + TR).
- ✓ **SceneEvent.chars[]** 9 slots (Serena variants + daylife NPCs).
- ✓ **SceneEvent.bgs[0–12]** = full Day-1 scenario (Scene 1–9) + 5 daylife locations.
- ✓ **368 DialogueNode.backgroundImage** for Day 2–4 + Bound Archivist / Foreign Echo / Sinned Guardian / Awamori / Eulogy.
- N/A: house sub-rooms (icons unwired to navigation; no room images), pool/garden-hole (no images generated).
- Found bug (separate task): 10 TR assets with `speakerName: speakerNameColor`.

### chars[] index → character (from SceneEvent SetCharacter calls)
| chars[] index | used for | file |
|---|---|---|
| 8 | Serena (default/scene) | 00003 (town full-body) |
| 14 | Serena (Scene 4 pre-fight) | 00014 |
| 20 | Serena (Scene 9 a) | 00026 |
| 38 | Serena (Scene 9 b) | 00038 |
| 22 | Gym → Coach | 00048 |
| 24 | Office → Officer | 00051 |
| 26 | Church → Nun | 00054 |
| 27 | Home → Step Sister | 00042 |
| 29 | Market → Cashier | 00045 |

