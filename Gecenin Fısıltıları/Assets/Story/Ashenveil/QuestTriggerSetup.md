# Ashenveil q01–q11 — Trigger kurulum rehberi

## Harita layout (GameScene)

İki ayrı hover katmanı vardır; karıştırmayın:

```
GameScene
├── SceneEvent.hoverEffects[]     → Prologue (ev içi: Door, GardenHole, Cashier…)
│   └── parent: houseIconsPanel / Garden (1595800595)
│
└── MapCanvas
    └── MapPanel
        └── Map                         ← köy / dış harita (1924×1084)
            └── AshenveilQuestRegions   ← q01–q11 trigger'ları BURAYA
```

| Katman | Parent | Kullanım |
|--------|--------|----------|
| `SceneEvent.hoverEffects` | Ev ikonları / `GardenHoleRegion` | Eski prologue, `ShowGardenHole`, tohum |
| `AshenveilQuestRegions` | `MapPanel/Map` | Ashenveil yan görev zinciri |

**Runtime:** `StoryManager` üzerindeki `AshenveilQuestMapRegions` Q01 için `GardenHoleRegion` prefab'ından iki bölge spawn eder (`q01_obj3`, `q01_obj4`). Konumlar Inspector'dan ayarlanır.

**Collect hedefleri (q01_obj1 elma, q01_obj2 tarçın):** `WorldItem` — ayrı pickup; isteğe bağlı mevcut `GardenHoleRegion` yanına veya mutfak hover'ına.

---

Bu proje haritada **UIHoverRegion** (tıklanabilir SpriteShape) kullanıyor. Köy görevleri için:

1. `Assets/Prefab/Hover Region/GardenHoleRegion.prefab` **Duplicate**
2. Yeniden adlandır: katalogdaki **Suggested Scene Object** adı (ör. `Ashenveil_Kitchen_Stove`)
3. **Add Component → Quest UI Hover Bridge**
4. `catalogObjectiveID` = hedef ID (ör. `q01_obj3`) — alanlar otomatik dolar
5. İsteğe bağlı `DialogueNode` ata (Talk hedefleri)
6. `MapCanvas` veya `SceneEvent.hoverEffects` altına yerleştir

Fizik tabanlı sahne için: `QuestInteractTrigger` / `QuestTalkTrigger` + `Collider2D` + **Player** tag.

---

## Hızlı tablo

| Quest | Objective | Sahne objesi (öneri) | Bileşen |
|-------|-----------|----------------------|---------|
| q01 | q01_obj1 | Ashenveil_Garden_ApplePickup | WorldItem (elma) |
| q01 | q01_obj2 | Ashenveil_Kitchen_CinnamonShelf | WorldItem |
| q01 | q01_obj3 | Ashenveil_Kitchen_Stove | QuestUIHoverBridge |
| q01 | q01_obj4 | Ashenveil_Maren_TeaHandIn | QuestUIHoverBridge (Talk) |
| q02 | q02_obj1–3 | Ashenveil_House_*_Search | WorldItem (sözleşme) |
| q02 | q02_obj4 | Ashenveil_Outskirts_ShadowLurker | CombatTrigger |
| q02 | q02_obj5 | Ashenveil_NPC_Corvin | QuestUIHoverBridge (Talk) |
| q03 | q03_obj1 | Ashenveil_Villager_Talk_01..03 | QuestUIHoverBridge (DirectProgress ×3) |
| q03 | q03_obj2 | Ashenveil_Square_HiddenTrail | QuestUIHoverBridge |
| q03 | q03_obj3 | Ashenveil_Barn_BackChest | QuestUIHoverBridge |
| q04 | q04_obj1 | Ashenveil_NPC_Corvin_Evening | Talk |
| q04 | q04_obj2 | Ashenveil_OldSquare_Fountain | Interact |
| q04 | q04_obj3 | Ashenveil_Fountain_HiddenDocument | Interact |
| q05 | q05_obj1–5 | Ashenveil_Mill_* / Cave_* | Interact / Combat |
| q06 | q06_obj1 | Ashenveil_Field_RecipePage | WorldItem |
| q06 | q06_obj2 | Ashenveil_Maren_RecipeDelivery | Talk |
| q07 | q07_obj1–3 | Ashenveil_ChurchRuins_* | Interact / Combat |
| q07 | q07_obj4 | Ashenveil_Corvin_DocumentReturn | Talk |
| q08 | q08_obj1–3 | Ashenveil_NPC / Symbol_* | Talk / Interact |
| q09 | q09_obj1–4 | Ashenveil_Gate_* / Voss_* | Interact |
| q10 | q10_obj1,4 | Ashenveil_Warehouse_* | CombatTrigger |
| q10 | q10_obj2–3 | Warehouse cages / Voss talk | Bridge |
| q11 | q11_obj1–3 | Ashenveil_Maren_Finale* / Garden_* | Talk / Interact |

Tam liste kodda: `AshenveilQuestTriggerCatalog.All`

---

## Mevcut GameScene referansları

| Mevcut prefab / index | Yeniden kullanım önerisi |
|-----------------------|---------------------------|
| `GardenHoleRegion` (hoverEffects[7]) | q01 elma / q11 bahçe |
| `hoverEffects[8]` AppleTeaSeed | q01 tohum — elma toplama ayrı |
| `kitchenIcon` / houseIconsPanel | q01 mutfak, q06 |
| `churchIcon` | q07 harabe |
| `townIcon` | q03 meydan |
| `StoryManager` | AshenveilQuestFactory + origin controller'lar |

---

## Test

- **AshenveilQuestChainDebug** — q01–q11 başlat / hedef ilerlet
- **QuestTestRunner** — origin görevleri
- Context Menu: `AshenveilQuestChainDebug` → **Log · All q01–q11 status**

Konsol raporu: `AshenveilQuestTriggerCatalog.FormatSetupReport()`
