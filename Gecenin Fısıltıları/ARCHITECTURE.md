# Whispers of the Night — Code Architecture Overview

*Auto-generated overview of the game's own C# systems under `Assets/Script/Core`. Excludes Unity packages, TextMesh Pro, and the Gentleland/Steampunk UI third‑party assets. Roughly 22,000 lines across ~150 scripts.*

## How the code is organized

All gameplay logic lives under `Assets/Script/Core`, grouped one folder per system. The codebase follows a consistent pattern: each system has a central **manager** that is a `MonoBehaviour` singleton (`public static X Instance`), exposes **C# events** for UI and other systems to subscribe to, and reads its content from **`ScriptableObject` data assets** (e.g. `ItemData`, `QuestData`, `DialogueNode`, `EnemyData`) authored in the Unity editor and stored under `Assets/Dialogue`, `Assets/Quest`, `Assets/Item`, etc.

This manager + events + data-asset split is the backbone of the whole project: systems stay decoupled by talking through events rather than calling each other directly, and designers add content by creating assets rather than editing code.

## The systems

**Stats (`Core/Stat`)** — `StatsBase` is the shared base for `PlayerStats` and `EnemyStats`. Stats are a typed enum: Health, MaxHealth, Energy, MaxEnergy, Charisma, Strength, Intelligence, Damage, Defense, Speed, Luck. `PlayerStats` (singleton) adds regeneration, energy, a debounced auto‑save hook, and helpers like `GetHealthPercentage()`, `GetPowerScore()`, and `Attack(EnemyStats)`. `StatModifier` and `StatModifierItem` let equipment and effects adjust stats temporarily.

**Combat (`Core/Combat`)** — `CombatManager` (singleton) runs turn‑based fights started via `StartCombat(EnemyData)`. It fires a rich event set (`OnCombatStarted`, `OnTurnChanged`, `OnCombatVictory`, `OnCombatDefeat`, `OnCombatLog`, …) that the combat UI listens to. Player turns route through `ExecutePlayerAction(CombatAction)`; fleeing has its own probability via `GetFleeChance()`. A nested `StatusEffect` subsystem (`StatusEffectManager`, `StatusEffectData`, `ActiveStatusEffect`, typed by `StatusEffectType`) layers buffs/debuffs on top, and `EnemyLoot` hands rewards to the inventory on victory.

**Inventory & Items (`Core/Inventory`)** — `InventoryManager` (singleton) keys stock by item ID *and* upgrade level, so an item and its upgraded variant are tracked separately. It distinguishes plain `ItemData` from `EquipmentInstance` (an instanced, upgradeable item), exposes typed queries (`GetQuantity`, `GetUpgradedQuantity`, `HasDuplicates`, `GetEquipmentInstances`, `GetNonEquipmentItems`), and raises `OnInventoryChanged`. Items are typed Consumable / Material / Quest / Equipment. `WorldItem`/`LootNotification` handle pickups in the world.

**Equipment & Fusion (`Core/Equipment`)** — `EquipmentManager` handles equipping into typed slots, with `EquipmentSetData`/`EquipmentSetBonus` granting bonuses for wearing matched sets. The `Fusion` subsystem (`FusionManager`, `FusionRecipe`, `UpgradeFusionButton`) combines/upgrades equipment via recipes. Tooltips and info panels (`EquipmentTooltip`, `EquipmentInfoPanel`) drive the UI.

**Currency (`Core/Currency`)** — Four currencies (Gold, Gems, Tokens, Credits) managed by `CurrencyManager`, with `CurrencyConverter` for exchange, `CurrencyShop`/`CurrencyShopItem` for premium purchases, `DailyCurrencyReward` for log‑in style rewards, and `CurrencyPickup`/`CurrencyReward` for in‑world gains.

**Dialogue (`Core/Dialogue`)** — `DialogueManager` (singleton) plays a graph of `DialogueNode` ScriptableObjects via `StartDialogue(startNode, callback)`. Each node carries a speaker, portrait, lines (with `{playerName}` substitution), and branching `choices`. Choices can be gated on items, stats, currency, or story flags and can grant rewards or set flags. A `Typewriter` reveals text; `DialogueTrigger`/`NPCDialogue` start conversations from the world. Events (`OnDialogueStart`, `OnChoiceSelected`, `OnLineShown`, `OnDialogueEnd`) let other systems react. (See the Day 1 dialogue tree map for a worked example.)

**Quests (`Core/Quest`)** — The largest system (~21 scripts). `QuestManager` (singleton) tracks active/completed quests, per‑quest `QuestRuntimeState`, objective progress, timers, and optional reward selection, capped by `maxActiveQuests`/`maxDailyQuests`. It exposes a broad event surface (`OnQuestStarted`, `OnObjectiveCompleted`, `OnQuestReadyToComplete`, …) consumed by `QuestUI`, `QuestTrackerUI`, and `QuestMarker`. Quests are driven by `QuestData` + `QuestObjective` assets and advanced by a family of trigger components (`QuestTalkTrigger`, `QuestLocationTrigger`, `QuestInteractTrigger`, `QuestProgressTrigger`) plus `QuestFlags`.

**Story & Origins (`Core/Story`)** — `OriginManager` (singleton) handles the player's chosen origin (`PlayerOriginData`) and wires per‑origin quest controllers. The "Ashenveil" main storyline has its own scaffolding: `AshenveilQuestFactory`, `AshenveilQuestChainDebug`, `AshenveilAssetRegistry`, `AshenveilQuestMapRegions`, `AshenveilQuestTriggerCatalog`, plus dedicated controllers (`BoundArchivistQuestController`, `ForeignEchoQuestController`, `SinnedGuardianQuestController`) and a boss encounter (`AshenveilVossWeakPoint`, `VossTimeActivator`).

**Time / Phases (`Core/TimePhase`)** — `TimePhaseManager` (singleton) advances the day through phases (`SetPhase`, `NextPhase`, `GoPreviousPhase`, `TriggerNewDay`), with a timed progress bar (`GetPhaseProgress`, `GetTimeRemainingFormatted`) and a gold cost to rewind. `PhaseLockedObject`, `PhaseVisuals`, and `PhaseMusic` make world content react to the current phase.

**Shop / Market (`Core/Shop - Market`)** — `ShopManager`/`MarketController` with buy (`ShopSlot`, `ShopItemData`) and sell (`SellSlot`, `SellUI`) flows, backed by the currency and inventory systems.

**Save / Load (`Core/Save - Load`)** — `SaveSystem` is a **static** class (not a singleton MonoBehaviour) that serializes a `SaveData` object to `Application.persistentDataPath/save_slot_{n}.json` via Unity's `JsonUtility`. It supports multiple slots (`SetActiveSlot`, `PeekSlot`, `HasSaveFile`, `DeleteSave`), manual vs. auto saves, and caches the loaded data in `CachedData`. `StoryFlags` and `QuestFlags` persist narrative state.

**Profile & Name (`Core/Profile`, `Core/Name`)** — `ProfileManager` + `ProfileIconDatabase` for the player profile/avatar, and `GameStartNameInput`/`NameValidator` for naming the character at game start (this is the `{playerName}` used throughout dialogue).

**Menus & UI effects (`Core/Menu`, `Core/UIEffect`)** — `MainMenuManager`, `GameMenuManager`, `SettingsManager`, `ConfirmationDialog`, plus small reusable polish components (`ClickableIcon`, `RegionHighlighter`, `CircleOutlineOnHit`, `UIHoverRegion`).

**Minigames (`Core/Minigame`)** — Two self‑contained mini‑apps: a **Drawing App** (canvas, layers, brush/fill/shape/eyedropper tools, undo/redo, save) and a **jigsaw Puzzle Game** (`PuzzleManager`, `PuzzlePiece`, image selector, its own menu).

## Architectural observations

The singleton‑manager pattern is applied consistently, which makes the codebase easy to navigate but means most systems are globally reachable via `X.Instance` — worth keeping in mind for testability and scene‑load ordering (several managers use `DontDestroyOnLoad`). The heavy use of C# events for cross‑system communication is a real strength: combat, quests, and dialogue stay decoupled from their UIs. Content is data‑driven through ScriptableObjects, so most of the *game* lives in `.asset` files rather than code. The `Ashenveil*` and `*Debug`/`TestRunner` files suggest active work on the main story chain and some in‑editor testing scaffolding.

---
*Generated from a read of the project's source. If you'd like, this can be expanded into per‑system deep dives, a dependency diagram, or a designer‑facing content reference.*
