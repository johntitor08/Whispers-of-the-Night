# Whispers of the Night — ComfyUI Sprite Prompt Guide

Generation guide for the **remaining** character, background, and item sprites, derived from the
dialogues, scenarios, maps and the design docs (`Ashenveil_Karakterler`, `Ashenveil_Itemlar`,
`Redsky_Calamity`, `ShadowGarden_*`, the Act/Chapter docs).

Tags:
- **[CANON]** — appearance/colors taken directly from a design doc or an existing sprite.
- **[INFERRED]** — no written description exists; design extrapolated from role/faction. Adjust to taste.
- **[DONE]** — a usable sprite already exists; listed only for consistency/style reference.

---

## 0. Global style (read first)

The game's existing art is **anime / semi-realistic anime, soft cinematic lighting, painterly**.
Two visual registers coexist — keep new art in the register that matches the scene:
- **Cozy-modern** (Day 1–4 everyday scenes: kitchens, bedrooms, parks, cafés).
- **Epic-fantasy / lore** (Redsky, Voidora, Dragonspine, Voss's world, the seal).

### Shared prompt scaffolding

**Positive prefix (prepend to every prompt):**
```
masterpiece, best quality, highly detailed, anime visual novel art, semi-realistic anime style,
soft cinematic lighting, painterly rendering, clean rendering,
```

**Negative (use for everything):**
```
lowres, worst quality, bad anatomy, bad hands, extra fingers, extra limbs, deformed, mutated,
disfigured, blurry, jpeg artifacts, watermark, signature, text, logo, censored, nsfw, nude,
out of frame, cropped, duplicate
```

### Per-type settings & framing
| Type | Resolution | Framing extra tokens | Post |
|------|-----------|----------------------|------|
| **Character** | 832×1216 (full) or 896×1152 (bust) | `single character, full body, standing, relaxed pose, looking at viewer, plain flat background` | Background-remove (Photoroom / rembg) → transparent PNG, like existing `-Photoroom`/`-removebg` sprites |
| **Background** | 1456×816 (matches existing 1440×808) | `environment, no characters, no people, wide establishing shot` | Import as Sprite, full-rect |
| **Item icon** | 1024×1024 | `single game item icon, centered object, isolated on plain background, soft studio lighting, slight top-down angle` | Background-remove → transparent |

Recommended model class: SDXL / Pony / Illustrious-XL. CFG 4–7, 30–40 steps, DPM++ 2M Karras.
Keep all character art **SFW and clothed**.

Folder targets in the project:
- Characters → `Assets/Sprite/Scene/Character/` (and a 1:1 head crop in `Assets/Sprite/Portrait/` for dialogue portraits)
- Backgrounds → `Assets/Sprite/Scene/Background/`
- Items → `Assets/Sprite/Icon/` (or `Assets/Sprite/Item/`)

> Wiring reference: a Sprite is referenced in a `.asset`/scene as
> `{fileID: <sprite internalID>, guid: <texture .meta guid>, type: 3}`. The internalID is the
> `nameFileIdTable` value in the texture's `.meta`.

---

## 1. Characters

### 1A. Core cast — full canon palettes

**MAREN** — [CANON] village's unofficial memory, the first guide; ~68, calm and certain, never panics.
```
elderly woman, around 68 years old, white hair in a loose bun, deep wrinkles but not frail,
light brown tired eyes, dark green-grey long skirt, beige apron, sleeves rolled up,
small wooden open-palm pendant necklace, slightly forward stance, hands clasped in front,
desaturated matte palette, warm but guarded expression
```
Palette: `#2E6B3E` dark forest green (skirt) · `#8FAF72` sage · `#C8B89A` cream beige (apron/skin) · `#D4C5A9` off-white (hair). *Matte, no glossy highlights.*

**CORVIN** — [CANON] village elder, the guilty guide; 72, once authoritative, now stooped with regret.
```
old man, 72 years old, tall but stooped, broad slumped shoulders, large worker's hands,
thick down-turned eyebrows looking angry but actually tired, dark brown evasive eyes,
untidy white beard, dark brown jacket over an old shirt, a worn vest he never removes,
a small faded village-elder badge, earth-tone palette, low saturation
```
Palette: `#7B3F00` saddle brown (jacket) · `#4A2800` very dark brown (vest) · `#C4965A` tan (shirt) · `#8C7B6B` grey-beige (beard). *No green — must read apart from Maren.*

**VOSS** — [CANON] main antagonist; merchant, collector. Ageless (looks 40, could be 400). Always polite, never loud, unsettlingly still.
```
slim man, ageless face looking about 40, perfectly upright symmetrical posture, sharp chin,
high cheekbones, near-black eyes, faint unsettling smile that never reaches the eyes, no wrinkles,
long dark crimson-black coat with open-palm shaped buttons, dark vest, cold white shirt,
black gloves always worn, wide-brimmed hat tilted slightly forward, very high contrast,
single isolated figure
```
Palette: `#1A1A1A` near-black (coat) · `#3D0000` very dark red (lining) · `#8B0000` dark red (buttons/details) · `#F5F0E8` cold white (shirt) · `#2A2A2A` (gloves). *Mono black base, red only in details; highest contrast of any character.*

### 1B. The freed prisoners — [CANON], short screen time but visually distinct

**ALDRIC (Blacksmith)** — 45, broad shoulders, tanned, short black hair, thick mustache, dark blue apron, old burn scar on right forearm. Palette `#4A4A6A` blue-grey, `#B87333` copper buckle.
```
broad-shouldered blacksmith man, 45, tanned skin, short black hair, thick mustache,
dark blue work apron, old burn scar on the right forearm, sturdy practical clothing, stoic expression
```

**PETRA (Baker's wife)** — 38, medium build, tired puffy eyes, light brown messy hair, cream dress, red-and-white striped apron. Palette `#D4956A` skin, `#CC4444` apron stripe, `#F5E6C8` dress.
```
tired woman, 38, medium build, messy light brown hair, cream dress, red-and-white striped apron,
puffy reddened eyes, anxious practical expression
```
> Note: a character named **Petra** also speaks in the *Sinned Guardian* questline — likely a different person; confirm before reusing this design there.

**HARWICK (Miller)** — 52, slightly pot-bellied, reddish greying hair, stubble, beige-green work clothes, flour dust on head. Palette `#7A9E7E` clothes, `#C4A882` skin, `#CC6644` hair.
```
middle-aged miller, 52, slightly heavy build, reddish greying hair, short stubble,
beige-green work clothes, flour dust in the hair, slightly defensive averted gaze
```

**HOODED VILLAGER (Mysterious)** — [CANON] the one who shouldn't be in the ledger; cancelled their own contract. Ambiguous height/gender.
```
mysterious hooded figure, long grey hood hiding the upper half of the face, dark blue simple clothing,
gloves, ambiguous build and gender, perfectly still posture, economical and quiet presence
```
Palette `#555577` hood, `#222244` inner clothes, `#888899` gloves. *Voss-like stillness, less threatening.*

### 1C. Main story / Shadow Garden cast

**SERENA** — [DONE] `ComfyUI_01696` (Assets/Sprite/Portrait). Young woman, long blonde hair, blue eyes, white shirt; secretly carries a "Contract-Carrier" essence bound to Voss's system. *Reuse for consistency; only regenerate if you want full-body or new expressions.*
```
young woman, long blonde hair, blue eyes, soft features, white shirt,
warm but weary expression, faint cool magical undertone
```

**ASLUDE** — [INFERRED] old village watcher who sits by the dry well; "done walking," counts Voss's carts.
```
elderly weathered woman, grey hair, lined watchful face, plain layered shawl and long skirt,
sitting posture, sharp observant eyes, muted earthy palette, rural fortune-teller air
```

**AWAMORI** — [INFERRED, canon hooks] the present **Awonade form** / fourth practitioner, from Okinawa; enters dream and Void dimensions; partnered with Chico.
```
young woman, calm focused expression, dark hair, modern-traditional Okinawan-influenced outfit,
faint blue Axios energy glow around the hands, quiet power, standing composed
```

**CHICO** — [CANON-ish] Awamori's companion construct; "blue light flickering," does frequency analysis.
```
small floating companion construct, glowing soft blue light core, faint geometric/holographic shell,
gentle flickering glow, no face or a minimal abstract face, drone-like, cool blue palette
```

**EULOGY** — [INFERRED] ancient lore-keeper tied to the founder's mark; spectral, knowing.
```
ancient robed figure, pale spectral tone, long dark robe with archival sigils, calm unreadable eyes,
faint translucency at the edges, candle-lit mood, keeper-of-secrets presence
```

**ELIS** — [CANON match] archivist who measures Axios with lapis crystals and a notebook. Likely the existing portrait `ComfyUI_01684` (black hair, glasses, white/silver robe, blue gem amulet).
```
young scholar woman, black hair, round glasses, pale white-silver hooded robe, blue gemstone amulet,
holding a notebook, precise analytical expression
```
> If `01684` is Elis, mark it **[DONE]**; otherwise use this prompt.

**MIREYA** — [INFERRED] researcher who is always taking notes; first to spot the second Redsky signs.
```
observant young woman, practical scholar's coat, carrying a worn notebook and pen,
attentive curious expression, neutral muted palette
```

**VERA** — [INFERRED] Shadow Garden fighter who lost her team; punches trees to cope; strong, scarred.
```
athletic warrior woman, short practical dark hair, a few faint scars, dark combat leathers with wraps,
clenched fists, intense guarded expression, Shadow Garden insignia accent
```

**MILA** — [INFERRED] small, gentle, quietly steadfast; supports Vera.
```
small young woman, soft kind features, light practical traveling clothes, gentle steady expression,
unthreatening but resolute posture
```

### 1D. Side-quest NPCs — [INFERRED] (adjust to questline canon)
Use the prefix + per-type framing; descriptions are role-based starting points.

- **BRAMWICK** (Bound Archivist): `older male archivist, dusty scholar's robe, ink-stained fingers, spectacles, bookish weary look`
- **ROWAN** (Sinned Guardian): `young guardian/knight figure, simple armor over tunic, earnest determined face, short hair`
- **KAELEN** (Foreign Echo): `traveler from across the border, layered foreign-styled clothing, alert wary eyes`
- **YARA** (Eulogy quest): `young village woman, plain dress and shawl, grieving gentle expression`
- **AMARA** (Foreign Echo / Eulogy): `composed woman, mid-tone robes, mediator's calm, attentive eyes`
- **SOYEON (voice)** (Awamori line): present only as a voice — render as `faint translucent feminine silhouette, soft cool backlight` if a portrait is needed
- **CORVIN** — see 1A (canon).

### 1E. Supernatural / disembodied voices
These speak but rarely have a body — generate an **abstract "presence" portrait** rather than a person.

- **THE RED SAINT** — [CANON, `REDSAINTSTORY`] the unnamed first Awonade form, 847 years ago.
```
young woman with long red hair heavy with rain, crimson and black tattered garb,
holding a spear whose tip weeps black droplets, one eye glinting unnaturally black,
haunted resolute expression, faint red-moon backlight, broken glass and embers underfoot,
tragic warrior-saint aura
```
Palette: deep crimson `#B71C1C`, black, ash-grey, cold red moonlight.
- **HOLLOW ENVOY** — [CANON, Day 4]: `grey-cloaked envoy figure, faceless or shadowed face, cold pale light leaking from seams, casts almost no shadow, eerie still`
- **THE ENTITY / Varlık** (Bound Archivist Q3): `formless cold-light presence, vague humanoid outline made of pale blue glow and drifting glyphs, no solid body`
- **THE ECHO** (Foreign Echo): `mirror-like translucent doppelgänger silhouette, rippling reflective surface, unsettling familiar shape`
- **VOICE OF THE ARCHIVES / Archives Sesi**: `glowing presence among towering bookshelves, light coalescing into a faint speaking shape`
- **FORGOTTEN SOUL / Unutulmuş Ruh** (Eulogy): `faded translucent ghost, features half-erased, sorrowful dim glow`
- **SOLEN / ONDINE / ZHEN (distant), ZAEL (relay)**: distant/relayed voices — reuse one shared `faint distant silhouette / cold communication-glow construct` asset, tinted per character.

### 1F. Everyday / town NPCs — [INFERRED], cozy-modern register
For the modern location dialogues (Home/Market/Gym/Office/Church). Keep them ordinary, contemporary.
- **CASHIER**: `friendly shop cashier, casual modern uniform/apron, behind a counter pose`
- **OFFICER**: `modern police/security officer, uniform, neutral authoritative stance`
- **NUN / Lamplighter Mirel**: `gentle robed/church figure, modest habit or coat, kind calm face` (Mirel: add `carrying a lamp/lantern, dusk lamplighter`)
- **COACH**: `athletic gym coach, sportswear, whistle, energetic stance`
- **STEP SISTER**: `young woman, casual modern home clothes, familiar teasing expression`
- **VILLAGE ELDER**: `old robed village elder, staff, dignified`
- **EoW OPERATIVE** (Eyes of Wisdom): `scholarly secret-order agent, hooded robe with subtle eye sigil, measured cold demeanor`

---

## 2. Backgrounds

The existing set is missing the **epic-fantasy / lore** locations the story calls for. Use the
fantasy register for these (1456×816, `environment, no characters`).

**Burning Ashenveil — Redsky** (Red Saint flashback / Redsky climax):
```
ruined medieval village burning under a deep bleeding red sky, blood-red moon, torn banners
dragged by wind between towers, rattling chains, broken glass and ash on empty streets,
apocalyptic, no people, cinematic anime background
```

**The Western Edge / dead ground** (where the Red Saint made her last stand; Voss confrontations):
```
barren cracked earth at the western edge of a village wall, nothing grows, old grey stone wall,
overcast heavy sky, desolate liminal battlefield, no people
```

**The Dry Well** (Aslude's spot):
```
old dry stone well at the edge of a village, withered grass, long shadows, quiet melancholic
afternoon light, rural, no people
```

**The Red Stone Seal / underground chamber** (the sealed thing beneath Ashenveil):
```
underground chamber with a great seamless door of red stone, cold pale blue light pooling like
water on the floor, faint kneeling emptied figures along the walls, eerie sacred dread, no people
```

**Templeborn Archives** (restricted record hall):
```
vast ancient restricted archive hall, towering shelves of scrolls and ledgers, shafts of cold light,
dust motes, candlelit reading desk, scholarly and forbidden, no people
```

**Dragonspine Peak** (Voss waits; the arena summit):
```
high windless mountain summit above the clouds, jagged dark stone, the sky a darker red than normal
at dusk, vast silent panorama, no people
```

**The Convergence Arena** (Sword of Dragon):
```
grand gladiatorial fighting arena, stone tiers, torch braziers, battle-worn sand floor, dramatic
overcast light, empty, no people
```

**Einherjar Corridors** (Shadow Garden):
```
long cold stone corridors of a hidden order's stronghold, narrow shafts of moonlight, banners,
disciplined austere architecture, no people
```

**Voidora Gate** (the void dimension):
```
a swallowing void dimension, no horizon, drifting fragments of broken reality, cold negative-space
darkness with faint violet light, timeless and disorienting, no people
```

**Okinawa Dream-Passage** (Awamori's nightly crossing):
```
dreamlike nocturnal coastal Okinawa scene dissolving into a shimmering dimensional passage, soft
blue moonlight on water, surreal floating light, no people
```

**Eyes of Wisdom — Axios Chamber** (deep in Brahma):
```
high-tech arcane containment chamber carved into rock, glowing lapis-blue Axios energy conduits,
a central collecting apparatus, cold scholarly light, no people
```

**Walhalla Ruins** (restless lost souls):
```
ancient overgrown ruins under a pale sky, broken pillars, drifting mist, faint restless spirit-lights,
mournful, no people
```

**Voss's Stall & Warehouse** (the merchant's domain):
- Stall: `a clean wooden folding merchant stall, neatly arranged small vials, boxes and contract scrolls, no dust, faintly ominous tidy, no people`
- Warehouse: `dim warehouse interior with rows of iron cages, shelved contracts like ledgers, cold lantern light, oppressive, no people`

**Church Ruins** (cursed guard / chest quest):
```
ruined stone chapel, collapsed roof open to a grey sky, ivy, a heavy old chest in the apse,
faint unholy chill, no people
```

**The Dead Orchard Road** (road on no map):
```
a withered dead apple orchard at dusk, bare black trees, a faint dirt road leading west into fog,
unsettling stillness, no people
```

**Village Square / Market** (medieval Ashenveil):
```
small medieval village square with timber-and-stone houses, a stone fountain, market stalls,
warm overcast daylight, lived-in, no people
```

> Cozy-modern gaps (if needed) can be matched to the existing palette (`ComfyUI_012xx`/`019xx`):
> e.g. a **night kitchen** variant (for Maren's late scenes) and a **dawn bedroom** are the only
> everyday backgrounds currently lacking a clean match.

---

## 3. Items

Existing icons (skip): `freshApple`, `cinnamon`, `appleTea`, `appleTeaSeed`, `axiosCrystal`.
All below still need icons. Use the item framing (1024×1024, centered, transparent after cutout).
Color tones are from the item DB.

### Quest items
- **Torn Contract** (`item_torn_contract`): `a torn piece of old curled parchment contract, an open-palm wax seal, faded handwriting` — tone: yellowed beige. Collect 3.
- **Worn Key** (`item_worn_key`): `an old rusted iron key, teeth worn down, a faded letter "C" stamped on the bow` — tone: rust.
- **Voss's Ledger** (`item_voss_ledger`): `an old leather-bound ledger book, open, a column of handwritten names with three struck through, faint self-writing ink` — tone: dark leather + sepia.
- **Missing Contract** (`item_missing_contract`): `a folded old contract with the ink name erased, a closed-fist wax seal (not an open palm)` — tone: aged paper, darker seal.
- **Corvin's Seal** (`item_corvin_seal`): `an old brass signet seal shaped like a closed hand, faint magical glint, edges crumbling to dust` — tone: tarnished brass, faint glow.
- **Recipe Page** (`item_recipe_page`): `a single handwritten recipe page, apple-pie recipe, a small note in the corner in different handwriting` — tone: cream paper.
- **Apple Pie** (`item_apple_pie`) [Uncommon]: `a freshly baked golden apple pie, lattice crust, a faint warm amber glow` — tone: golden amber.
- **Corvin's Document / Testimony**: `an official old folded document with a wax seal and a signature, slightly water-stained` — tone: aged parchment.
- **Goblin Ear** (`GoblinEar`, asset exists, no icon): `a severed green goblin ear trophy, slightly grotesque but stylized, leathery skin` — tone: sickly green.

### Equipment — weapons
- **Rusty Dagger** (`equip_rusty_dagger`): `a worn rusty dagger, chipped blade, an erased name on the sheath` — common, brown-rust.
- **Iron Sword** (`equip_iron_sword`): `a plain reliable one-handed iron sword, simple crossguard` — steel grey.
- **Shadow Blade** (`equip_shadow_blade`) [Rare]: `a dagger forged from frozen darkness, not metal, color-shifting in the light, faint cold glow` — black/iridescent.
- **Voss's Quills** (`equip_voss_quill`) [Legendary]: `a pair of ornate twin contract quill-pens used as twin blades, wet black ink dripping, faint floating contract letters around them` — black + crimson, high contrast.

### Equipment — armor
- **Village Coat** (`equip_village_coat`): `a simple sturdy village coat for cold mornings, a small lucky coin tucked inside` — earth tones.
- **Blacksmith's Apron** (`equip_blacksmith_apron`) [Uncommon]: `a heavy worn blacksmith's leather apron, scorch marks, tool loops` — dark leather + copper.
- **Cursed Coat** (`equip_cursed_coat`) [Epic]: `a dark unsettling coat that isn't quite leather, faintly warm, edges that seem to whisper, subtle shadow aura` — black + dim red.
- **Sealed Armor** (`equip_sealed_armor`) [Legendary, full set]: `a clean bright full plate armor set covered in broken open-palm seals, polished metal, holy released aura` — bright steel + white.

### Equipment — accessories
- **Maren's Necklace** (`equip_maren_necklace`) [Rare]: `a small wooden pendant carved in the shape of an open palm on a simple cord` — warm wood.
- **Voss's Glove** (`equip_voss_glove`) [Epic]: `a single dark fine glove, immaculate, a faint red glow beneath the seams, the wearer's hand never shown` — black + red glow.

### Consumables & materials
- **Health Potion (Small/Med)** (`consume_health_small/med`): `a small glass vial of red healing liquid, cork stopper` (med: larger, deeper red, longer ingredient label).
- **Night Dust** (`consume_night_dust`) [Rare]: `a pinch of swirling shadow dust in a small pouch, the dust forming a shifting shape in the air` — black-violet, faint glow.
- **Power Stone** (`consume_power_stone`) [Rare]: `a small glowing rune-etched stone, warm inner light, older than the church` — amber glow.
- **Iron Ore** (`mat_iron_ore`): `a rough chunk of raw iron ore, metallic flecks` — grey-brown.
- **Shadow Crystal** (`mat_shadow_crystal`) [Rare]: `a dark crystal with light trapped inside, faintly evaporating at the edges in sunlight` — black-violet + inner light.
- **Voss's Ink** (`mat_voss_ink`) [Epic]: `a small bottle of black ink with faint shifting words visible inside in many languages` — black + faint script glow.

### Currencies
- **Village Gold** (`currency_gold`): `a stack of old village gold coins stamped with an open-palm seal` — gold.
- **Cursed Coin** (`currency_cursed_coin`) [Rare]: `a tarnished eerie coin accepted only at Voss's stall, faint cold sheen, unsettling unknown markings` — dark silver + cold glow.

---

## 4. Production checklist
1. Generate at the resolution in §0; batch per category to keep style consistent (fix seed/style across a faction).
2. For characters & items: background-remove → transparent PNG (match existing `-Photoroom`/`-removebg` naming).
3. Import to the folders in §0. For characters, also make a tight head-crop portrait (square) for `Assets/Sprite/Portrait/`.
4. In Unity set Texture Type = Sprite (2D and UI), Single mode.
5. Wire into `DialogueNode.speakerPortrait` / `backgroundImage` and `ItemData.icon` as needed.

*Priority order suggested: Voss, Maren, Corvin (most screen time) → the four prisoners → Aslude/Awamori/Chico → the Red Saint & Hollow Envoy → quest items → side-quest NPCs → lore backgrounds.*
