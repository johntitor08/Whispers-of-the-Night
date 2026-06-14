# Whispers of the Night — ComfyUI Scene Prompt Library

> **Model target:** SDXL anime/VN checkpoint (JANKU / Illustrious family). Booru-tag style.
> **Recommended base:** `1024x1024` or `832x1216` (portrait chars), `1216x832` (backgrounds).
> Sampler `DPM++ 2M Karras`, ~28–32 steps, CFG 5–7. Add a removebg / Photoroom pass for character cut-outs.
>
> **Turkish note (TR):** Her karakterin *kendine ait farklı bir stili* var (aşağıda **STYLE** satırı). Ortak kalite ön-eki + karakterin stil satırı + görünüm + sahne şeklinde birleştir. Zaten elinde olan görselleri tekrar üretme — her bölümde **"Zaten var mı?"** notu ekledim.
>
> Characters that already have portraits in the game (don't regenerate unless restyling): **Serena, Step Sister, Cashier, Coach, Officer, Nun, Mireya**. **Soren** is new — full design below.

---

## 0. Shared building blocks

**QUALITY PREFIX** (prepend to every *character* positive):
```
masterpiece, best quality, ultra high quality, highly detailed, sharp focus, anime visual novel style, semi-realistic, clean anatomy, realistic proportions, detailed face, expressive eyes, cinematic color grading, soft professional lighting, global illumination, depth of field, 8k, highres, consistent character design,
```

**QUALITY PREFIX (backgrounds)**:
```
masterpiece, best quality, 8k, highres, ultra detailed, anime visual novel background, semi-realistic painterly, cinematic composition, atmospheric perspective, volumetric light, no characters, empty scene,
```

**SHARED NEGATIVE** (use for everything, append per-character extras):
```
lowres, bad anatomy, bad hands, extra fingers, missing fingers, fused fingers, distorted proportions, blurry, out of focus, jpeg artifacts, watermark, signature, username, text, logo, deformed, ugly, mutated, extra limbs, extra arms, malformed, cropped, head out of frame, cut off, duplicate, worst quality, low quality, normal quality, amateur, cluttered composition, messy background
```

---

# PART A — DAY 1 MAIN ARC (Serena)

**Serena — character bible (keep identical across all 9 scenes for consistency):**
> Young woman, long wavy honey-blonde hair, warm emerald-green eyes, fair soft skin, gentle heart-shaped face, slim feminine build, small beauty mark under left eye. Warm, flirtatious-but-kind expression.
> **STYLE (Serena):** `warm golden-hour painterly anime, soft watercolor shading, romantic glow, fine hair strands`

Generate one **base sheet** first, then reuse the bible block in each scene prompt so the face stays consistent.

### Serena — base character sheet
**Positive:**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, romantic glow, fine hair strands,
1girl, solo, Serena, long wavy honey-blonde hair, warm emerald-green eyes, fair soft skin, gentle heart-shaped face, small beauty mark under left eye, slim feminine build, light fantasy village dress, cream and sage-green linen with leather lacing, full-body shot, standing facing the viewer, warm friendly smile, soft natural daylight, neutral pale background for easy cut-out
```
**Negative:** `<SHARED NEGATIVE>, modern clothes, armor, weapon, aggressive expression`

---

### Scene 1 — First meeting (town street, morning)
**Zaten var mı?** Background index 0 + Serena portrait likely exist. Restyle only if desired.

**Character (Serena, welcoming):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, romantic glow,
1girl, solo, Serena, long wavy honey-blonde hair, emerald-green eyes, beauty mark under left eye, cream and sage linen village dress, half-body, one hand raised in a friendly wave, bright welcoming smile, looking directly at viewer, soft morning sunlight
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, night, sad expression`

**Background (cobblestone town street, morning):**
```
<QUALITY PREFIX (backgrounds)> medieval-fantasy village street, Ashenveil town, cobblestone road, timber-framed stone houses, hanging wooden signboards, distant town gate, soft morning mist, warm low sunlight, gentle long shadows, peaceful, serene
```
**Negative:** `<SHARED NEGATIVE>, people, crowd, modern buildings, cars, night`

---

### Scene 2 — Orc-raid strategy (Serena's home / war-table, morning)
**Character (Serena, serious-but-warm, explaining a plan):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading,
1girl, solo, Serena, honey-blonde wavy hair tied half-up, emerald eyes, sage-green dress with a leather strategist's belt, half-body, gesturing toward a map with one hand, focused confident expression, soft indoor daylight from a window
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, outdoor`

**Background (rustic planning room with map table):**
```
<QUALITY PREFIX (backgrounds)> cozy rustic interior, wooden planning room, large table with an unrolled parchment map and carved wooden tokens, stone fireplace, shelves of scrolls, warm window light, dust motes, lived-in, warm earth tones
```
**Negative:** `<SHARED NEGATIVE>, people, modern furniture, neon, night`

---

### Scene 3 — The peaceful place (scenic lakeside, noon)
**Character (Serena, relaxed, affectionate):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, romantic glow,
1girl, solo, Serena, honey-blonde hair loose in the breeze, emerald eyes, light cream sundress, half-body, hands clasped behind her back, soft blushing smile, glancing shyly at viewer, bright noon sunlight, gentle wind
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, indoor, night`

**Background (tranquil lakeside clearing, noon):**
```
<QUALITY PREFIX (backgrounds)> tranquil lakeside clearing, calm blue lake reflecting sky, lush green grass, wildflowers, scattered smooth rocks, distant forested hills, bright midday sun, sparkling water highlights, soft cumulus clouds, peaceful, serene
```
**Negative:** `<SHARED NEGATIVE>, people, buildings, boats, night, dark`

---

### Scene 4 — Before the fight (forest edge, noon → combat)
**Character (Serena, encouraging, holding your hand):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading,
1girl, solo, Serena, honey-blonde hair, emerald eyes, sage travel dress with a light cloak, half-body, both hands reaching forward as if holding someone's hands, warm reassuring smile, soft caring eyes, dappled forest light
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, aggressive, night`

**Background (forest edge / orc territory, noon):**
```
<QUALITY PREFIX (backgrounds)> edge of a dark wild forest, gnarled ancient trees, tangled undergrowth, a worn dirt path leading into shadow, scattered broken branches, ominous depth, shafts of harsh midday light through the canopy, tense atmosphere, muted greens
```
**Negative:** `<SHARED NEGATIVE>, people, orc, monster, town, cozy, night`

---

### Scene 5 — Victory, on to the temple (forest clearing, afternoon)
**Character (Serena, proud, celebrating):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, romantic glow,
1girl, solo, Serena, honey-blonde hair slightly tousled, emerald eyes, sage dress, half-body, both hands joyfully clasped near chest, bright proud smile, sparkling eyes, warm late-afternoon backlight
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, sad, night`

**Background (sunlit forest clearing after battle, afternoon):**
```
<QUALITY PREFIX (backgrounds)> open sunlit forest clearing, trampled grass, golden afternoon light breaking through tall trees, floating pollen and light particles, a calm path leading uphill, relieved peaceful mood, warm green-gold palette
```
**Negative:** `<SHARED NEGATIVE>, people, corpses, blood, town, night`

---

### Scene 6 — The temple (temple interior, evening)
**Character (Serena, contemplative, candlelit):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, candle glow,
1girl, solo, Serena, honey-blonde hair, emerald eyes, modest sage dress with a shawl, half-body, hands gently folded, soft thoughtful half-smile, warm candlelight on her face, intimate mood
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, daylight, outdoor`

**Background (old stone temple interior, evening):**
```
<QUALITY PREFIX (backgrounds)> ancient stone temple interior, tall columns, worn stone floor, a simple altar, rows of flickering candles, stained-glass window casting colored light, warm amber and deep blue shadows, incense haze, sacred quiet atmosphere
```
**Negative:** `<SHARED NEGATIVE>, people, modern, bright daylight, cross logos as text`

---

### Scene 7 — Sunset (hilltop overlooking town, dusk)
**Character (Serena, dreamy, wind in hair):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, sunset rim light,
1girl, solo, Serena, honey-blonde hair flowing in the wind, emerald eyes catching the light, cream dress, half-body, one hand holding hair from her face, serene dreamy smile, looking toward the horizon then at viewer, orange-pink sunset glow
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, indoor, midday`

**Background (hilltop overlooking Ashenveil at sunset):**
```
<QUALITY PREFIX (backgrounds)> grassy hilltop overlooking a fantasy town in a valley below, distant rooftops and a town gate, winding river, dramatic orange-pink-violet sunset sky, long warm shadows, scattered clouds lit from below, breathtaking romantic vista
```
**Negative:** `<SHARED NEGATIVE>, people, midday, modern city, night`

---

### Scene 8 — Town lore / relaxing (Serena's porch, dusk→night)
**Character (Serena, cozy storyteller):**
```
<QUALITY PREFIX> warm golden-hour painterly anime, soft watercolor shading, lantern glow,
1girl, solo, Serena, honey-blonde hair down, emerald eyes, soft knit shawl over her dress, half-body, relaxed seated posture, gentle storytelling smile, warm lantern light, calm evening mood
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, bright daylight, aggressive`

**Background (cozy porch at dusk):**
```
<QUALITY PREFIX (backgrounds)> cozy wooden porch of a village house at dusk, hanging warm lantern, potted plants, a small wooden bench, deep blue evening sky with first stars, distant town lights, intimate calm atmosphere, warm-and-cool color contrast
```
**Negative:** `<SHARED NEGATIVE>, people, bright daylight, modern, crowd`

---

### Scene 9 — Night / bedroom (intimate, night)
> **NSFW note:** the dialogue is explicit; keep the *image* prompt suggestive-but-tasteful (VN portrait), matching your example style. Adjust for your own pipeline if you want more.

**Character (Serena, intimate, nightwear):**
```
<QUALITY PREFIX> warm painterly anime, soft watercolor shading, intimate warm lamp light,
1girl, solo, Serena, honey-blonde hair loose over shoulders, emerald eyes, half-lidded affectionate gaze, soft blush, oversized loose nightshirt, sitting on a bed, relaxed inviting pose, warm bedside lamp glow, cozy intimate mood
```
**Negative:** `<SHARED NEGATIVE>, armor, weapon, daylight, outdoor, multiple girls`

**Background (warm bedroom at night):**
```
<QUALITY PREFIX (backgrounds)> cozy village bedroom at night, wooden bed with soft linens, warm bedside lamp, sheer curtains over a moonlit window, wooden floor, a few personal trinkets on a shelf, warm amber light with cool blue moonlight accents, intimate quiet atmosphere
```
**Negative:** `<SHARED NEGATIVE>, people, bright daylight, clutter, modern electronics`

---

# PART B — DAYLIFE LOCATIONS & NPCs

Each NPC has a **distinct style** so they don't blend together.

### Step Sister — Home
> Calls the player "aniki." Playful little-sister energy.
> **STYLE:** `bright clean cel-shaded slice-of-life anime, soft pastel palette`

**Character:**
```
<QUALITY PREFIX> bright clean cel-shaded slice-of-life anime, soft pastel palette,
1girl, solo, teenage girl, short bob chestnut-brown hair with a small hair clip, big round amber eyes, cheerful energetic expression, oversized cozy hoodie and shorts, bare feet, half-body, leaning forward playfully with hands on knees, warm indoor light
```
**Negative:** `<SHARED NEGATIVE>, mature, aged, armor, weapon, gloomy`

**Background (cozy modern living room):**
```
<QUALITY PREFIX (backgrounds)> cozy modern living room, soft couch with cushions, low coffee table, warm rug, bookshelf, large window with daylight, potted plants, hanging string lights, inviting lived-in warmth, soft pastel tones
```
**Negative:** `<SHARED NEGATIVE>, people, fantasy, medieval, night, clutter`

---

### Cashier — Market
> **STYLE:** `vibrant pop modern anime, saturated cheerful colors, glossy highlights`

**Character:**
```
<QUALITY PREFIX> vibrant pop modern anime, saturated cheerful colors, glossy highlights,
1girl, solo, young woman, shoulder-length teal hair, friendly bright smile, hazel eyes, neat shop apron over a casual tee, name tag, half-body behind a counter, one hand presenting goods, energetic welcoming pose, bright shop lighting
```
**Negative:** `<SHARED NEGATIVE>, fantasy, medieval, armor, weapon, gloomy`

**Background (cozy convenience/market shop interior):**
```
<QUALITY PREFIX (backgrounds)> bright modern convenience store interior, neat shelves stocked with colorful goods, a checkout counter, refrigerated display, warm overhead lighting, clean glossy floor, cheerful inviting retail atmosphere
```
**Negative:** `<SHARED NEGATIVE>, people, fantasy, dark, dystopian, clutter`

---

### Coach — Gym
> **STYLE:** `bold high-contrast sporty anime, dynamic lighting, strong rim light`
> (Set as male by default; flip tags for female.)

**Character:**
```
<QUALITY PREFIX> bold high-contrast sporty anime, dynamic lighting, strong rim light,
1boy, solo, athletic man, short spiky dark hair, confident grin, fit muscular build, fitted athletic tank top and track pants, sports towel over shoulder, half-body, arms crossed in an encouraging coach pose, energetic gym lighting
```
**Negative:** `<SHARED NEGATIVE>, fantasy, medieval, armor, weapon, frail, gloomy`

**Background (modern gym interior):**
```
<QUALITY PREFIX (backgrounds)> modern gym interior, racks of dumbbells, weight machines, a treadmill row, rubber mat flooring, large mirrors, motivational wall, bright clean fluorescent lighting, energetic athletic atmosphere
```
**Negative:** `<SHARED NEGATIVE>, people, fantasy, dark, grimy, clutter`

---

### Officer — Office (game-dev studio)
> Talks about "the game project." A creative game-studio colleague.
> **STYLE:** `muted professional semi-realistic anime, soft neutral palette, clean linework`
> (Set as female by default; flip tags for male.)

**Character:**
```
<QUALITY PREFIX> muted professional semi-realistic anime, soft neutral palette, clean linework,
1girl, solo, young professional woman, neat dark-brown low ponytail, calm focused eyes, smart-casual blouse with a lanyard ID, half-body seated, holding a tablet, composed friendly half-smile, soft office daylight
```
**Negative:** `<SHARED NEGATIVE>, fantasy, medieval, armor, weapon, revealing, gloomy`

**Background (modern game-dev office):**
```
<QUALITY PREFIX (backgrounds)> modern creative game-development office, desks with dual monitors showing concept art, sticky-note board, ergonomic chairs, indoor plants, large windows with city daylight, warm-cool balanced lighting, focused creative atmosphere
```
**Negative:** `<SHARED NEGATIVE>, people, fantasy, dark, server room, clutter`

---

### Nun — Church
> **STYLE:** `ethereal soft-glow devotional anime, luminous warm light, gentle gradients`

**Character:**
```
<QUALITY PREFIX> ethereal soft-glow devotional anime, luminous warm light, gentle gradients,
1girl, solo, young nun, modest black-and-white habit and veil, serene gentle expression, soft grey eyes, hands folded in prayer, half-body, calm compassionate smile, warm stained-glass light on her face
```
**Negative:** `<SHARED NEGATIVE>, revealing, modern clothes, armor, weapon, aggressive, gloomy`

**Background (serene chapel interior):**
```
<QUALITY PREFIX (backgrounds)> serene chapel interior, wooden pews, a simple altar, tall stained-glass windows casting soft colored light, lit candles, stone arches, dust motes in light beams, peaceful sacred warmth
```
**Negative:** `<SHARED NEGATIVE>, people, modern, dark, horror, text`

---

# PART C — SIDE CHARACTERS (glasses) for Daylife

> TR: Mireya zaten oyunda var (keşifçi/istihbarat). Soren yeni — onu arşivci olarak tasarladım. İkisi de gözlüklü. Daylife'a birer "uğrak" sahne olarak ekleyebilirsin (ör. kütüphane / arşiv köşesi).

### Mireya — scout / intel (glasses)
> In-story she tracks patrol routes and timings. Sharp, analytical.
> **STYLE:** `cool desaturated tactical realism, fine precise linework, low-key lighting`

**Character:**
```
<QUALITY PREFIX> cool desaturated tactical realism, fine precise linework, low-key lighting,
1girl, solo, Mireya, sharp intelligent eyes behind thin rectangular glasses, sleek dark-auburn hair in a low practical braid, slim athletic build, fitted dark scout leathers with a utility belt and a rolled map, half-body, arms crossed, confident analytical smirk, cool dim ambient light
```
**Negative:** `<SHARED NEGATIVE>, bright cheerful, frilly, no glasses, childish`

**Background (daylife slot — quiet archive/map corner):**
```
<QUALITY PREFIX (backgrounds)> quiet study corner, a wall pinned with maps and notes, a worn desk with a lantern and rolled parchments, shelves of ledgers, dim focused desk light, cool shadows, intriguing investigative atmosphere
```
**Negative:** `<SHARED NEGATIVE>, people, bright, cheerful, modern electronics`

---

### Solen — archivist scholar (glasses)
> **TR note:** Senin "Soren" dediğin karakter oyunda **Solen** olarak geçiyor ("Solen (distant)") — *Eyes of Wisdom* (Bilgelik Gözleri) arşivcisi; çoğunlukla uzaktan/relay konuşur. Gözlüklü. Aşağıdaki tasarımı onunla hizaladım. (Uzaktan-konuşan hâli için Part E'deki "comm-portrait" varyantına bak.)
> **STYLE:** `scholarly muted-ink illustrative anime, parchment-toned palette, soft warm reading light`

**Character:**
```
<QUALITY PREFIX> scholarly muted-ink illustrative anime, parchment-toned palette, soft warm reading light,
1boy, solo, Solen, young male archivist of the Eyes of Wisdom, round wire-frame glasses, tidy ash-grey hair, calm thoughtful grey-blue eyes, slim build, layered scholar's robe in muted indigo and cream with a small order sigil, ink-stained fingers, half-body, holding an open old book, faint knowing half-smile, warm candle reading light
```
**Negative:** `<SHARED NEGATIVE>, muscular, armor, weapon, no glasses, cheerful pop, frail child`

**Background (daylife slot — the town archive / library):**
```
<QUALITY PREFIX (backgrounds)> grand old town archive interior, tall wooden bookshelves crammed with ancient tomes, rolling ladder, reading desks with green lamps, stacked scrolls, motes of dust in warm shafts of window light, hushed scholarly atmosphere, parchment and amber tones
```
**Negative:** `<SHARED NEGATIVE>, people, modern, neon, dark horror, clutter`

---

# PART D — ORIGIN ARCS (Day 2→4)

> Three branching origin storylines. **Maren** (handler/mentor) and **Voss** (antagonist) recur in all three — design them once, reuse. **Mireya** is already in Part C. Narrator-only scenes have **no character** (background plate only).
> Tone here is darker than the day-1 romance: noir-fantasy, contracts, debts, buried things.

## D.0 — Recurring characters

### Maren — the handler (all 3 arcs)
> Runs a safehouse, speaks in warnings, knows more than she says.
> **STYLE:** `warm weathered semi-realistic anime, candlelit chiaroscuro, muted earth tones`

**Character:**
```
<QUALITY PREFIX> warm weathered semi-realistic anime, candlelit chiaroscuro, muted earth tones,
1woman, solo, Maren, middle-aged woman, greying dark hair in a loose practical bun, sharp watchful hazel eyes, faint laugh and worry lines, plain dark wool dress with a worn apron and a shawl, half-body, one hand resting on a table, guarded but caring expression, warm low candlelight, deep shadows
```
**Negative:** `<SHARED NEGATIVE>, young teenager, glamorous, revealing, armor, weapon, bright daylight`

### Voss — the antagonist (all 3 arcs, Day 3)
> Holds every record in Ashenveil; collects people as contracts. Cold, elegant, untouchable.
> **STYLE:** `cold elegant gothic anime, sharp high-contrast, desaturated palette with a single deep-crimson accent`

**Character:**
```
<QUALITY PREFIX> cold elegant gothic anime, sharp high-contrast, desaturated palette with deep crimson accent,
1man, solo, Voss, tall imposing man, sleek black hair greying at the temples, cold pale grey eyes, immaculate high-collared dark coat with brass buttons, a chain of small keys and a wax-sealed ledger at his belt, ringed fingers, faint cruel half-smile, half-body, composed authoritative posture, dramatic low light, crimson rim accent
```
**Negative:** `<SHARED NEGATIVE>, scruffy, casual clothes, friendly warm smile, bright cheerful, peasant, armor`

---

## D.1 — BOUND ARCHIVIST

### BA_01 — Opening: Brahma's study (pre-dawn) — *Maren*
**Background (abandoned archivist's study):**
```
<QUALITY PREFIX (backgrounds)> dim cluttered archivist's study before dawn, a heavy desk with a single sealed wax-stamped file, scattered papers, an unlit candle, an empty key-hook on the wall, tall shelves of ledgers in shadow, cold blue pre-dawn light from a small window, secretive tense mood, muted indigo and sepia
```
**Negative:** `<SHARED NEGATIVE>, people, bright daylight, modern, cheerful, clutter overflow`

### BA_02 — The gate (night) — *Maren*
**Background (Ashenveil town gate at night):**
```
<QUALITY PREFIX (backgrounds)> imposing fortified town gate of Ashenveil at night, massive iron-bound wooden doors, high stone walls, a single hanging lantern, cobblestone approach, fog curling low, watchful oppressive atmosphere, cold moonlight with warm lantern pool
```
**Negative:** `<SHARED NEGATIVE>, people, daylight, modern, welcoming, bright`

### BA_03 — Maren's kitchen — *Maren*
**Background (warm rustic safehouse kitchen):**
```
<QUALITY PREFIX (backgrounds)> warm rustic safehouse kitchen, low wooden ceiling beams, a hearth with a simmering pot, hanging dried herbs, a worn table with two stools, shuttered window, warm firelight and deep corners of shadow, secretive cozy refuge, amber tones
```
**Negative:** `<SHARED NEGATIVE>, people, modern appliances, bright clinical, fantasy grand hall`

### BA_04 — Elis's notes — *Elis (NEW)*
> Old archivist who knew Brahma; nervous, copies everything.
> **STYLE:** `faded archival illustrative anime, dusty sepia palette, soft melancholy`

**Character (Elis):**
```
<QUALITY PREFIX> faded archival illustrative anime, dusty sepia palette, soft melancholy,
1woman, solo, Elis, elderly archivist woman, thin frame, wispy grey hair pinned back, small oval spectacles, ink-stained trembling fingers, layered shawl over a high-collared faded dress, half-body, clutching a bundle of handwritten notes to her chest, wary nervous expression, dim dusty light
```
**Negative:** `<SHARED NEGATIVE>, young, glamorous, muscular, armor, weapon, bright cheerful`

**Background (cramped private archive):**
```
<QUALITY PREFIX (backgrounds)> cramped private archive room, floor-to-ceiling pigeonhole shelves stuffed with rolled notes, a tiny desk buried in paper, a guttering candle, cobwebs in corners, dust hanging in a thin shaft of light, claustrophobic secretive mood, faded sepia and grey
```
**Negative:** `<SHARED NEGATIVE>, people, spacious, modern, bright daylight, tidy minimalism`

### BA_05 — Echo-of-the-Wall operative — *EoW Operative (NEW)*
> Faction agent who offers a token; mysterious, transactional.
> **STYLE:** `cool noir anime, deep shadows, teal-grey palette, mysterious`

**Character (EoW Operative):**
```
<QUALITY PREFIX> cool noir anime, deep shadows, teal-grey palette, mysterious,
1person, solo, hooded faction operative, deep charcoal hooded cloak, lower face wrapped in dark cloth, only sharp eyes visible, a faint glowing sigil token held in a gloved hand, half-body, half-turned as if about to vanish, secretive posture, cold teal backlight, heavy shadow
```
**Negative:** `<SHARED NEGATIVE>, full face visible, bright cheerful, casual modern, armor knight, warm daylight`

**Background (shadowed spot by the great wall):**
```
<QUALITY PREFIX (backgrounds)> a shadowed nook against a towering ancient stone wall at night, faintly glowing carved sigils in the stone, narrow alley, scattered crates, thin teal moonlight, mist, clandestine meeting atmosphere, cold blue-grey palette
```
**Negative:** `<SHARED NEGATIVE>, people, bright, open daylight, modern, cheerful`

### BA_06 — Voss confrontation (Day 3) — *Voss (see D.0)*
**Background (Voss's ledger office):**
```
<QUALITY PREFIX (backgrounds)> the private office of a powerful records-keeper, vast dark wood shelves of bound ledgers, a great desk with a wax-seal press and crimson sealing wax, brass scales, a single tall candelabra, cold ordered opulence, desaturated palette with crimson accents, intimidating quiet power
```
**Negative:** `<SHARED NEGATIVE>, people, cozy, warm cheerful, messy, modern office, daylight`

### BA_07 — Cross-reference / planning — *Maren*
**Background:** reuse **BA_03 Maren's kitchen** (papers now spread across the table).
```
<QUALITY PREFIX (backgrounds)> the same rustic safehouse kitchen, now the table covered with cross-referenced notes and a marked map, candle burned low, focused planning tension, warm amber light, deep shadows
```
**Negative:** `<SHARED NEGATIVE>, people, modern, bright clinical, empty table`

### BA_08 — Complete: the unbound record — *Maren*
**Background (the record, unbound):**
```
<QUALITY PREFIX (backgrounds)> a dim study at first light, an old contract document lying open and intact on a desk, its broken wax seal beside it, a faint settling glow fading from the page, dawn light easing through a window, quiet resolution and unease, cool dawn blues warming to amber
```
**Negative:** `<SHARED NEGATIVE>, people, fire, burning, bright noon, cheerful, modern`

---

## D.2 — FOREIGN ECHO

### FE_01 — Opening: the moving shadow (night) — *Maren*
**Background (night street with the anomaly):**
```
<QUALITY PREFIX (backgrounds)> a narrow Ashenveil street at night, a wrongly-cast shadow moving against a lantern's light on a wall, faint shimmer of distortion in the air, wet cobblestones, shuttered windows, eerie uncanny mood, cold blue with a sickly pale glow
```
**Negative:** `<SHARED NEGATIVE>, people, monster creature, daylight, cheerful, warm cozy`

### FE_02 — Maren's door (night) — *Maren*
**Background (Maren's doorway at night):**
```
<QUALITY PREFIX (backgrounds)> a humble doorway down a dark side-street at night, a single dim lantern over a worn wooden door, narrow stone steps, ivy, deep surrounding shadow, secretive hushed atmosphere, warm doorway glow against cold night
```
**Negative:** `<SHARED NEGATIVE>, people, grand, bright daylight, modern, crowd`

### FE_03 — Mission: western quarter (night) — *Maren* (voice) / plate
**Background (run-down western quarter):**
```
<QUALITY PREFIX (backgrounds)> a run-down western quarter at night, leaning timber buildings, a sealed cellar hatch half-hidden under refuse, broken cobblestones, low creeping fog, a faint hum-like glow seeping from below, oppressive forbidden mood, desaturated cold tones
```
**Negative:** `<SHARED NEGATIVE>, people, clean, bright, modern, cheerful`

### FE_04 — Mireya (scout) — *see Part C (Mireya)*
**Background (patrolled alley with timing):**
```
<QUALITY PREFIX (backgrounds)> a tight alley in the western quarter, lurker patrol torches glowing at the far end, deep pools of darkness between them, a stack of crates for cover, tense stealth atmosphere, alternating warm torchlight and cold shadow
```
**Negative:** `<SHARED NEGATIVE>, people, open bright, daylight, cheerful, modern`

### FE_05 — Chico the broker — *Chico (NEW)*
> Smooth information trader; deals in routes and secrets, mentions the Awamori.
> **STYLE:** `slick vibrant rogue anime, warm amber and jade palette, confident glow`

**Character (Chico):**
```
<QUALITY PREFIX> slick vibrant rogue anime, warm amber and jade palette, confident glow,
1man, solo, Chico, lean roguish young man, tousled dark hair, a single dangling earring, sly knowing grin, light travel scarf, open collar, fingerless gloves, a satchel of papers and trinkets, half-body, leaning casually with arms loosely folded, charming sharp eyes, warm low tavern light
```
**Negative:** `<SHARED NEGATIVE>, armor, knight, stiff formal, gloomy, elderly, bright clinical`

**Background (smoky back-room trade spot):**
```
<QUALITY PREFIX (backgrounds)> a smoky tavern back-room, a small round table with scattered cards and a folded map, hanging oil lamp, barrels and crates, a curtained doorway, warm amber haze, clandestine deal-making mood, rich shadow
```
**Negative:** `<SHARED NEGATIVE>, people, bright clean, modern, grand, daylight`

### FE_06 — Voss (Day 3) — *Voss (see D.0)*
**Background (the chamber door Voss cannot open):**
```
<QUALITY PREFIX (backgrounds)> a sealed ancient stone doorway beneath the city, covered in old pre-contract sigils that faintly resist the eye, a thin uncanny glow at its seams, Voss's lantern light stopping short of it, cold dread, desaturated stone with a pale anomalous shimmer
```
**Negative:** `<SHARED NEGATIVE>, people, open door, bright, cheerful, modern`

### FE_07 — The Chamber & The Echo — *The Echo (NEW, abstract)*
> Not a person — an anomaly that answers in the player's own voice.
> **STYLE:** `surreal luminous anime, soft glitch-light distortion, pale blue-white glow`

**"Character" (The Echo — abstract entity):**
```
<QUALITY PREFIX> surreal luminous anime, soft glitch-light distortion, pale blue-white glow,
solo, a faceless humanoid silhouette woven from shifting light and faint static, edges dissolving into floating particles, no defined features, translucent, hovering, an unsettling sense of mirroring the viewer, dark void background, ethereal cold glow
```
**Negative:** `<SHARED NEGATIVE>, detailed face, normal human, clothing, warm colors, cheerful, solid body`

**Background (the sealed echo chamber):**
```
<QUALITY PREFIX (backgrounds)> a sealed underground chamber, three glowing crystals set into a stone wall holding old light, a fourth slot empty and humming, faint runes across the floor, something stirring beneath the cracked flagstones, awe and dread, pale blue-white glow against deep black stone
```
**Negative:** `<SHARED NEGATIVE>, people, bright daylight, cozy, modern, four filled crystals`

### FE_08 — Complete (dawn) — *Maren*
**Background:** reuse **FE_02 Maren's door** at dawn.
```
<QUALITY PREFIX (backgrounds)> the same humble doorway at first light, lantern guttering out, pale dawn mist, a fragile sense of relief, cool dawn blues warming faintly, quiet aftermath
```
**Negative:** `<SHARED NEGATIVE>, people, bright noon, cheerful, modern, crowd`

---

## D.3 — SINNED GUARDIAN

### SG_01 / SG_02 — Maren, night meetings — *Maren*
**Background (Maren's place, deep night):**
```
<QUALITY PREFIX (backgrounds)> a dim back room at deep night, a single candle on a table between two stools, a shuttered window with a sliver of moonlight, a map of carts' routes half-drawn, heavy secretive tension, warm candle pool in cold darkness
```
**Negative:** `<SHARED NEGATIVE>, people, bright, daylight, cheerful, modern`

### SG_03 / SG_05 — Aslude at the dry well — *Aslude (NEW)*
> Old watcher who lingers at a dead well out of habit; sees what carts do.
> **STYLE:** `grounded rustic realism anime, dusty warm grey, weathered texture`

**Character (Aslude):**
```
<QUALITY PREFIX> grounded rustic realism anime, dusty warm grey, weathered texture,
1man, solo, Aslude, old weathered man, deep wrinkles, grey stubble, tired kind eyes, a worn flat cap, patched coat, leaning on a knotted walking stick, half-body, slightly stooped, quietly observant expression, dusty late-afternoon light
```
**Negative:** `<SHARED NEGATIVE>, young, muscular, armor, weapon, glamorous, bright cheerful`

**Background (the dry well at the edge of town):**
```
<QUALITY PREFIX (backgrounds)> an old dry stone well at the dusty edge of town, cracked rim, a broken bucket rope, withered grass, a leaning fence, a dirt road curving west into haze, lonely quiet mood, dusty warm grey and pale gold
```
**Negative:** `<SHARED NEGATIVE>, people, lush green, water in well, modern, bright festive`

### SG_04 — Corvin — *Corvin (NEW)*
> A former debtor of Voss who paid in "something he won't name." Haunted, gives one free kindness.
> **STYLE:** `somber muted anime, low warm light, heavy shadow, guilt-tinged`

**Character (Corvin):**
```
<QUALITY PREFIX> somber muted anime, low warm light, heavy shadow, guilt-tinged,
1man, solo, Corvin, gaunt middle-aged man, hollow tired eyes, a thin old scar across one brow, unkempt dark hair streaked grey, a heavy worn travel cloak pulled close, half-body, guarded half-turned posture, a haunted wary expression, dim warm light from one side, deep shadow
```
**Negative:** `<SHARED NEGATIVE>, cheerful, bright, glamorous, muscular hero, armor, clean polished`

**Background (a quiet shadowed corner to talk):**
```
<QUALITY PREFIX (backgrounds)> a quiet shadowed corner under a stone archway at dusk, a low wall to sit on, a guttering wall-torch, narrow view of an empty lane, watchful uneasy privacy, warm torchlight against cold blue dusk
```
**Negative:** `<SHARED NEGATIVE>, people, open bright square, daylight, festive, modern`

### SG_06 — Following the cart (Narrator, night) — *plate only*
**Background (the bending road at night):**
```
<QUALITY PREFIX (backgrounds)> a lonely dirt road bending east through bare country at night, a heavy covered cart's wheel-ruts pressed deep in the mud, distant cold mist where the road turns, no people, breath-fog cold, ominous pursuit mood, deep blue darkness with faint starlight
```
**Negative:** `<SHARED NEGATIVE>, people, cart fully shown, bright, daylight, town, cozy`

### SG_07 — Voss (Day 3, east of Dragsimo) — *Voss (see D.0)*
**Background (cold ground east of Dragsimo):**
```
<QUALITY PREFIX (backgrounds)> a cold barren clearing east of a ruined boundary marker, frost on dead grass, a false wall of stone behind, thin freezing mist, a sense of a trap closing, desaturated blue-grey with a faint crimson glint, dread
```
**Negative:** `<SHARED NEGATIVE>, people, lush, warm cozy, bright daylight, festive, modern`

### SG_08 — The second wall (Narrator) — *plate only*
**Background (the hidden second wall, four slots):**
```
<QUALITY PREFIX (backgrounds)> a hidden chamber behind a false wall that swung open on a shadow-hinge, a second stone wall set with four slots, three filled with cold pale light, one empty and faintly humming, a prepared contract resting on a ledge with one blank line, awe and menace, cold light against black stone
```
**Negative:** `<SHARED NEGATIVE>, people, four filled slots, bright daylight, cozy, modern, cheerful`

### SG_09 — Complete — *Maren*
**Background:** reuse **SG_01 Maren's night room**, candle nearly out, a finished map on the table.
```
<QUALITY PREFIX (backgrounds)> the same dim back room near dawn, a completed route-map weighted open on the table, candle guttered to a stub, grim quiet resolve, cold pre-dawn blue easing in at the shutter
```
**Negative:** `<SHARED NEGATIVE>, people, bright, cheerful, festive, modern`

---

## Origin-arc cast quick reference

| Character | Role | Distinct STYLE keyword | Appears in |
|---|---|---|---|
| **Maren** | Handler / mentor | candlelit weathered earth tones | all 3 arcs |
| **Voss** | Antagonist (Day 3) | cold gothic, crimson accent | all 3 arcs |
| **Elis** | Nervous old archivist | dusty sepia melancholy | Bound Archivist |
| **EoW Operative** | Hooded faction agent | noir teal-grey, masked | Bound Archivist |
| **Mireya** | Scout (Part C) | cool tactical realism | Foreign Echo |
| **Chico** | Information broker | amber/jade rogue glow | Foreign Echo |
| **The Echo** | Abstract anomaly | luminous glitch-light | Foreign Echo |
| **Aslude** | Old well-watcher | rustic dusty grey | Sinned Guardian |
| **Corvin** | Haunted ex-debtor | somber guilt shadow | Sinned Guardian |

*(Narrator-only scenes — SG_06, SG_08 — are background plates with no character.)*

---

# PART E — REMAINING CAST (Q2 / Q3 / Day 2-4 / Eulogy / Awamori)

> These cover every other speaking character in the scenario. Grouped by faction/role.
> **Recurring townsfolk** (Serena, Maren, Voss, Aslude, Corvin, Step Sister, Cashier, Coach, Officer, Nun) are already in Parts A/B/D — Day 2→4 just reuse them in their known locations.
> **"(distant)" / "(voice)" / "(relay)"** characters speak remotely — generate a normal portrait **plus** an optional *comm-portrait* variant (add: `framed in a glowing communication sigil, faint scanline shimmer, partial transparency, dark vignette`).

## E.1 — Eulogy & the Last-Word archive

### Eulogy — the Founder, Keeper of Last Words
> Ashenveil's 800-year-old founder; an archivist spirit who "follows" you. Venerable, uncanny, sorrowful.
> **STYLE:** `timeworn luminous ink anime, candle-gold and parchment palette, spectral translucence`

**Character:**
```
<QUALITY PREFIX> timeworn luminous ink anime, candle-gold and parchment palette, spectral translucence,
solo, Eulogy, an ancient archivist spirit, androgynous venerable figure, long pale robes layered like loose manuscript pages, faintly glowing ink-script drifting across the fabric, calm sorrowful ageless face, eyes like dim gold lamplight, semi-transparent lower body fading into floating script, half-body, one hand outstretched holding a quill of light, hushed reverent glow
```
**Negative:** `<SHARED NEGATIVE>, solid opaque body, modern clothes, armor, weapon, youthful pop idol, cheerful bright`

### Yara — grieving townswoman
> "You came when my mother was dying." Tied to the last-words theme; quiet grief and resentment.
> **STYLE:** `muted somber slice-of-life anime, overcast grey-blue palette, soft grain`

**Character:**
```
<QUALITY PREFIX> muted somber slice-of-life anime, overcast grey-blue palette, soft grain,
1girl, solo, Yara, young townswoman, plain dark mourning shawl over a simple dress, tired reddened eyes, dark hair loosely tied, a small pressed flower pinned at her collar, half-body, arms folded protectively, guarded grieving expression, flat overcast light
```
**Negative:** `<SHARED NEGATIVE>, glamorous, cheerful, revealing, armor, weapon, bright festive`

### Voice of the Archives & Forgotten Soul — abstract
**STYLE:** `abstract ethereal anime, disembodied light, deep archive shadow`
```
<QUALITY PREFIX> abstract ethereal anime, disembodied light, deep archive shadow,
solo, no defined body, a faint suggestion of a face forming from drifting motes of golden archive-light among towering dark shelves, indistinct, half-dissolved, whispering presence, far-away melancholy, warm gold sparks in black depth
```
**Negative:** `<SHARED NEGATIVE>, solid human, detailed clothing, bright daylight, cheerful, normal portrait`
> For **Forgotten Soul**, shift palette to cold pale blue and make it more dissolved/distant.

## E.2 — The Awamori (interdimensional people)

> "A wrong frequency. From the northwest. Not from this dimension." Foreigners from beyond the wall; theme of frequency, time-light, crossings.
> **Shared faction look:** foreign cut of clothing, subtle prismatic/iridescent trim, calm otherworldly poise.

### Amara — Awamori sensitive
> The one who "heard it." Perceptive, otherworldly scholar.
> **STYLE:** `iridescent ethereal anime, prismatic rim light, cool spectrum palette`

**Character:**
```
<QUALITY PREFIX> iridescent ethereal anime, prismatic rim light, cool spectrum palette,
1girl, solo, Amara, otherworldly young woman, smooth dark hair with faint iridescent sheen, calm luminous pale-violet eyes, foreign layered robe with prismatic thread trim, half-body, one hand raised as if sensing a sound in the air, serene focused expression, cool spectral backlight
```
**Negative:** `<SHARED NEGATIVE>, ordinary medieval peasant, armor, weapon, cheerful pop, gaudy`

### Awamori Envoy — faction representative
> Speaks for the Awamori; authoritative, measured.
> **STYLE:** `iridescent ethereal anime, prismatic rim light, deep indigo and silver palette`

**Character:**
```
<QUALITY PREFIX> iridescent ethereal anime, prismatic rim light, deep indigo and silver palette,
1person, solo, Awamori envoy, dignified figure in elaborate foreign ceremonial robes with silver frequency-line embroidery, a thin circlet of pale light, calm commanding ageless face, half-body, hands folded in a formal otherworldly gesture, poised authority, cool prismatic glow
```
**Negative:** `<SHARED NEGATIVE>, peasant, armor, weapon, casual modern, cheerful, scruffy`

### Soyeon (voice) — Awamori oracle
> Reads the "time-light code"; voice-only seer.
> **STYLE:** `luminous oracle anime, blooming light-lines, white-gold on deep teal`

**Character (or comm-portrait):**
```
<QUALITY PREFIX> luminous oracle anime, blooming light-lines, white-gold on deep teal,
1girl, solo, Soyeon, serene blind seer, pale clouded eyes faintly glowing, silver-white hair, delicate robe woven with thread-thin lines of moving light, half-body, hands lifted reading invisible code in the air, tranquil trance expression, soft radiant glow
```
**Negative:** `<SHARED NEGATIVE>, normal sighted eyes, armor, weapon, cheerful pop, harsh shadow`

### Zael (relay) — Awamori relay contact
> Comms operator reached "through three relay points."
> **STYLE:** `cool techno-arcane anime, scanline glow, teal-and-amber signal palette` — best as **comm-portrait**.

**Character:**
```
<QUALITY PREFIX> cool techno-arcane anime, scanline glow, teal-and-amber signal palette,
1person, solo, Zael, sharp-eyed Awamori relay operator, short practical hair, a thin light-sigil earpiece, layered signal-keeper's coat, half-body, leaning toward the viewer mid-transmission, focused alert expression, framed in a glowing communication sigil, faint scanline shimmer, partial transparency, dark vignette
```
**Negative:** `<SHARED NEGATIVE>, fully solid no transparency, armor knight, peasant, cheerful, bright daylight`

## E.3 — Eyes of Wisdom (Bound Archivist higher order)

> **Solen (distant)** — full design in **Part C** (glasses archivist). For his remote scenes, use the *comm-portrait* add-on.

### Ondine (distant) — auditor of Audit Protocol Epsilon
> Cold procedural auditor; demands your real, verifiable name.
> **STYLE:** `austere monochrome anime, pale slate palette, clean severe linework` — **comm-portrait** suits her.

**Character:**
```
<QUALITY PREFIX> austere monochrome anime, pale slate palette, clean severe linework,
1woman, solo, Ondine, severe auditor, hair pulled back flawlessly, thin reading lens on a chain, high-collared grey order-uniform with a single audit sigil, half-body, posture rigidly upright, cool impassive expression, framed in a glowing communication sigil, faint scanline shimmer, partial transparency, dark vignette
```
**Negative:** `<SHARED NEGATIVE>, warm friendly smile, casual, armor, weapon, messy, cheerful bright`

### Bramwick — ruin-working archivist
> Worked the ruins like you; gruff, knowing, "an archivist's grip."
> **STYLE:** `rugged earthy realism anime, dust-and-leather palette, warm worklight`

**Character:**
```
<QUALITY PREFIX> rugged earthy realism anime, dust-and-leather palette, warm worklight,
1man, solo, Bramwick, broad weathered middle-aged man, stubbled jaw, calloused scarred hands, rolled-sleeve work shirt and a leather tool-apron of brushes and picks, a lens loupe pushed up on his brow, half-body, arms crossed, shrewd appraising look, warm dusty lantern light
```
**Negative:** `<SHARED NEGATIVE>, frail, glamorous, armor knight, cheerful pop, clean pristine, bright clinical`

### The Entity — the bound consciousness (abstract)
> Communicates as resonance, not words; wronged, powerful.
> **STYLE:** `oppressive abstract anime, dark resonance, deep crimson-black with cold sparks`
```
<QUALITY PREFIX> oppressive abstract anime, dark resonance, deep crimson-black with cold sparks,
solo, no human form, a vast coiled presence of dark energy and broken contract-script, pulsing faint crimson light, the suggestion of an eye or signature forming and unforming, looming, wronged and aware, heavy dread, black depth with crimson glow
```
**Negative:** `<SHARED NEGATIVE>, human body, face portrait, clothing, bright cheerful, warm cozy, daylight`

## E.4 — Shadow Garden (Sinned Guardian) & the captives

### Zhen (distant) — Shadow Garden commission officer
> Offers a "full field commission"; pragmatic recruiter.
> **STYLE:** `sleek shadow-ops anime, charcoal and ember palette, low key` — **comm-portrait**.

**Character:**
```
<QUALITY PREFIX> sleek shadow-ops anime, charcoal and ember palette, low key,
1person, solo, Zhen, composed Shadow Garden officer, close-cropped dark hair, a thin scar, fitted black field-coat with a single ember-red insignia, half-body, measured confident posture, evaluating half-smile, framed in a glowing communication sigil, faint scanline shimmer, partial transparency, dark vignette
```
**Negative:** `<SHARED NEGATIVE>, bright cheerful, peasant, fantasy armor plate, gaudy, warm daylight`

### Petra — blacksmith's niece
> Her uncle Aldric was collected by Voss; fierce, determined, a potential representative.
> **STYLE:** `bold grounded anime, forge-warm orange and iron-grey palette, strong contrast`

**Character:**
```
<QUALITY PREFIX> bold grounded anime, forge-warm orange and iron-grey palette, strong contrast,
1girl, solo, Petra, sturdy determined young woman, soot-smudged cheek, dark hair tied back under a kerchief, a blacksmith's leather apron over a work tunic, burn scars on forearms, half-body, fists clenched with resolve, defiant fiery eyes, warm forge glow
```
**Negative:** `<SHARED NEGATIVE>, delicate frail, glamorous, revealing, armor knight, cheerful pop, clean pristine`

### Rowan — a freed captive
> One of the "collected." "You gave us to him." Traumatized, accusatory.
> **STYLE:** `pale fragile anime, washed-out cold palette, hollow soft light`

**Character:**
```
<QUALITY PREFIX> pale fragile anime, washed-out cold palette, hollow soft light,
1person, solo, Rowan, gaunt recently-freed captive, sunken haunted eyes, lank unwashed hair, a thin tattered shift, faint glowing contract-mark fading on one wrist, half-body, flinching guarded posture, raw accusing stare, pale cold light, dazed
```
**Negative:** `<SHARED NEGATIVE>, healthy glamorous, armor, weapon, cheerful, bright warm, well-dressed`

## E.5 — Foreign Echo (the chamber builder)

### Kaelen — the chamber's builder
> "I helped build it." The maker of the fourth slot; complicit, conflicted.
> **STYLE:** `precise artisan anime, blueprint blue and brass palette, cool focused light`

**Character:**
```
<QUALITY PREFIX> precise artisan anime, blueprint blue and brass palette, cool focused light,
1man, solo, Kaelen, lean precise artisan-engineer, short neat hair, fine scars on careful hands, a brass-fitted toolbelt and a rolled blueprint, faint resonance-burn on one forearm, half-body, guarded regretful expression, looking away, cool workshop light
```
**Negative:** `<SHARED NEGATIVE>, brutish, armor knight, cheerful, glamorous, bright festive, peasant rags`

## E.6 — Other townsfolk & antagonists

### Village Elder — day-1 goblin quest
> The elder who briefs you on the goblins (Village_Defense).
> **STYLE:** `warm storybook anime, autumnal palette, soft hearth light`

**Character:**
```
<QUALITY PREFIX> warm storybook anime, autumnal palette, soft hearth light,
1man, solo, village elder, kindly old man, long white beard, bushy brows, simple embroidered robe and a carved walking staff, a worried but warm expression, half-body, one hand gesturing in appeal, soft hearth light
```
**Negative:** `<SHARED NEGATIVE>, young, muscular, armor, weapon, glamorous, bright clinical`

### Lamplighter Mirel — the night lamplighter
> Lights the town lamps; hears things at the well at night; witnesses something climbing out.
> **STYLE:** `cozy-eerie anime, warm lantern-amber against deep night-blue, soft glow`

**Character:**
```
<QUALITY PREFIX> cozy-eerie anime, warm lantern-amber against deep night-blue, soft glow,
1person, solo, Lamplighter Mirel, wiry older townsperson, flat cap and a long patched coat, carrying a tall lamplighter's pole with a glowing wick-lantern, a ring of keys, half-body, glancing nervously over the shoulder, lantern light on a wary face, surrounding night-blue darkness
```
**Negative:** `<SHARED NEGATIVE>, young glamorous, armor, weapon, bright daylight, cheerful festive`

### Hollow Envoy — the Hollow Court (Day 4)
> A grey figure at the western gate, flanked by raiders "that don't quite cast shadows." Eerie, menacing successor threat.
> **STYLE:** `desaturated dread anime, ashen grey palette with sickly pale glow, flat shadowless light`

**Character:**
```
<QUALITY PREFIX> desaturated dread anime, ashen grey palette with sickly pale glow, flat shadowless light,
1person, solo, Hollow Envoy, tall figure draped in featureless grey ceremonial robes, a smooth pale mask with no mouth, no visible shadow beneath, faint cold mark of the Hollow Court on the chest, half-body, unnervingly still, hands hidden in sleeves, dread presence, flat grey light, no cast shadow
```
**Negative:** `<SHARED NEGATIVE>, warm colors, friendly, armor knight, cheerful, strong cast shadows, bright daylight`

---

# PART F — ADDITIONAL LOCATION PLATES (Day 2-4 & faction realms)

Day 2→4 mostly reuse earlier plates (Serena's room, Maren's kitchen, church, gym, home, market, office, dry well, western wall/chamber). New distinct settings below.

### Emptied east farms (Day 2)
```
<QUALITY PREFIX (backgrounds)> abandoned farmland at dawn, empty farmhouses with doors left open, untended fields, a toppled cart, scattered tools dropped mid-work, no bodies and no blood, unnatural total stillness, thin ground mist, ominous emptiness, muted grey-green and pale gold
```
**Negative:** `<SHARED NEGATIVE>, people, animals, bodies, blood, lush thriving, festive, bright cheerful`

### The dry well at night (Lamplighter Mirel)
```
<QUALITY PREFIX (backgrounds)> the old dry stone well at night, a single lamplighter's lantern glowing nearby, deep darkness in the well mouth, something faintly stirring in the black below, cobbled ground, long uneasy shadows, warm lantern pool swallowed by night-blue, dread
```
**Negative:** `<SHARED NEGATIVE>, people, daylight, water, cheerful, festive, bright`

### The Shadow Garden (Voss's collection of breathing captives)
```
<QUALITY PREFIX (backgrounds)> an eerie underground garden of shadows, rows of people held in suspended translucent contract-cocoons faintly breathing, pale cold light filtering down, twisting dark vines of ink-script, a ledger-altar at the center, oppressive sorrowful stillness, desaturated blue-grey with sickly pale glow
```
**Negative:** `<SHARED NEGATIVE>, cheerful garden, flowers, sunlight, bright, cozy, modern, festive`

### The four-slot chamber, climax (Day 3)
```
<QUALITY PREFIX (backgrounds)> the hidden chamber behind the second wall at the climax, three slots blazing with cold light, the fourth slot open and pulling like a wound, charged unstable air, cracked runed floor, a sense of a contract about to close, high tension, cold blue-white glare against black stone with crimson edges
```
**Negative:** `<SHARED NEGATIVE>, people, calm peaceful, daylight, cozy, modern, all four slots dark`

### The dimensional crossing (Awamori / Foreign Echo sub-ground)
```
<QUALITY PREFIX (backgrounds)> a sub-ground dimensional crossing space, a smooth blue-white record floating and softly humming, threads of moving time-light forming bridges across a starless void, rippling frequency patterns, awe and weightlessness, luminous blue-white and prismatic accents on deep black
```
**Negative:** `<SHARED NEGATIVE>, people, ground, buildings, daylight, cozy, mundane, cluttered`

### The Archive of Last Words (Eulogy's realm)
```
<QUALITY PREFIX (backgrounds)> an endless spectral archive, impossibly tall shelves of glowing memory-records receding into golden mist, drifting pages of light, a lectern of candle-gold flame, floating dust like slow snow, reverent timeless hush, warm gold and parchment on deep shadow
```
**Negative:** `<SHARED NEGATIVE>, people, modern library, bright daylight, cluttered mess, cheerful pop, neon`

### The western gate, Hollow Court (Day 4)
```
<QUALITY PREFIX (backgrounds)> the western town gate at grey dawn, a lone grey envoy and shadowless raider silhouettes massed before it, the figures casting no shadows on the pale ground, cold flat light, banners with a hollow sigil, dread of a new threat arriving, ashen grey palette with sickly pale glow
```
**Negative:** `<SHARED NEGATIVE>, warm colors, festive, strong cast shadows, bright cheerful, cozy, modern`

---

## Full cast quick reference (all parts)

| Character | Role | Part |
|---|---|---|
| Serena | Day-1 love interest | A |
| Step Sister, Cashier, Coach, Officer, Nun | Daylife NPCs | B |
| Mireya, **Solen** (glasses) | Side scholars/scouts | C |
| Maren, Voss | Mentor / antagonist (all arcs) | D.0 |
| Elis, EoW Operative | Bound Archivist | D.1 |
| Chico, The Echo | Foreign Echo | D.2 |
| Aslude, Corvin | Sinned Guardian | D.3 |
| Eulogy, Yara, Voice of the Archives, Forgotten Soul | Last-Words archive | E.1 |
| Amara, Awamori Envoy, Soyeon, Zael | The Awamori | E.2 |
| Ondine, Bramwick, The Entity | Eyes of Wisdom / BA | E.3 |
| Zhen, Petra, Rowan | Shadow Garden / captives | E.4 |
| Kaelen | Chamber builder (FE) | E.5 |
| Village Elder, Lamplighter Mirel, Hollow Envoy | Townsfolk / Day-4 threat | E.6 |

---

## Usage tips
- **Consistency:** generate each character's base sheet first, fix the seed, then only change outfit/expression/background lines. For tighter face-lock, train a small LoRA or use IPAdapter on the base sheet.
- **Cut-outs:** game uses transparent character PNGs (`-removebg` / `-Photoroom`). Generate on a flat neutral background, then matte.
- **Per-character distinct style** is the **STYLE** line — keep it stable per character, vary it between characters (already done above).
- **Backgrounds:** keep `no characters, empty scene` in the prefix so they stay clean plates for VN compositing.
