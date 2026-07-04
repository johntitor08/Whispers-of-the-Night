# Store Pages — Whispers of the Night

Draft store-page copy for launch. Review, tweak the voice, and fill the `[[PLACEHOLDER]]` fields. English and Turkish copy are split into separate files, mirroring the game's EN/TR structure.

### Store pages
- **[steam_store_page.md](steam_store_page.md)** — Steam (EN): short description, About the Game, tags, mature-content declaration, sysreq template, capsule/asset sizes.
- **[steam_magaza_sayfasi_TR.md](steam_magaza_sayfasi_TR.md)** — Steam (TR): full Turkish version.
- **[itch_store_page.md](itch_store_page.md)** — itch.io (EN): description, project settings, adult flag, upload checklist.
- **[itch_magaza_sayfasi_TR.md](itch_magaza_sayfasi_TR.md)** — itch.io (TR): full Turkish version.

### Marketing extras
- **[press_kit.md](press_kit.md)** — fact sheet, one-liner, elevator pitch, 150-word description, key features, credits (EN + TR).
- **[social_media.md](social_media.md)** — launch announcement, X/Twitter, Instagram/Facebook, wishlist nudge, feature spotlights (EN + TR).
- **[steam_short_description_variants.md](steam_short_description_variants.md)** — 4 short-description options each in EN + TR for A/B testing.
- **[kagura_games_pitch.md](kagura_games_pitch.md)** — ready-to-send publishing/localization pitch for Kagura Games' contact form (EN + TR).
- **screenshots/** — captured in-game shots for store listings (see that folder).

## Before you publish — read this

1. **This build is a Chapter 1 / Demo** ("The End of Demo" after Day 4, "To be continued"). The copy frames it that way — change it if you ship the full game.
2. **Adult / mature content is REQUIRED to declare.** The build has explicit sexual content, references to sexual violence, and graphic violence. Both stores need this flagged (Steam mature-content survey + age gate; itch adult flag). Publishing it as all-ages will get it pulled. See the "Mature Content" section in the Steam file. Consider whether some storefront-facing lines need softening for approval.
3. **Four builds exist** (already produced in `Builds/`):
   - Windows: `Builds/Windows/WhispersOfTheNight.exe` (~630 MB) → zip the whole `Builds/Windows/` folder.
   - Linux: `Builds/Linux/WhispersOfTheNight.x86_64` (~626 MB) → zip the whole `Builds/Linux/` folder.
   - macOS: `Builds/Mac/WhispersOfTheNight.app` (~645 MB) → zip the `.app` bundle.
   - WebGL: `Builds/WebGL/` → upload its contents as itch's "Play in browser" version (great as a free demo hook).
   - Note: each folder also contains a `*_BurstDebugInformation_DoNotShip` folder — delete it before uploading.
4. **Bilingual selling point:** full English + Turkish with instant in-game switching. Worth calling out in both stores and in your tags.

## Suggested screenshot set (5)
1. Atmospheric Ashenveil town at night (mood/hook).
2. Turn-based combat mid-action with a status effect visible.
3. A dialogue choice moment (show the choices UI + a portrait).
4. Inventory / equipment with an item tooltip (shows depth).
5. A readable lore book page (shows the world-building).

## Trailer beat sheet (~45–60s)
Fog + town → whisper/VO hook → Voss / contract reveal → quick combat cuts → a choice on screen → title card → "To be continued." End on the language toggle EN⇄TR for the bilingual pitch.
