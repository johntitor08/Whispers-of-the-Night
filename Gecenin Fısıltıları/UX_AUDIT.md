# HUD / Menu UX Audit & Changes

Scope: usability/flow of the main game HUD and menus (Inventory, Equipment, Quest, Market/Shop, pause/settings). Findings come from reading the UI scripts under `Assets/Script/Core`. Note: this is a code-level review — I can't see the live Unity scene, so visual/layout polish isn't covered here.

## Issues found

1. **ESC didn't back out of open panels (highest impact).** `GameMenuManager.Update()` toggles the pause menu on `Escape`. But Inventory (`I`), Equipment (`E`), Quest (`Q`), and Market (`S`) open independently. So pressing `Escape` while a panel is open opened the **pause menu on top** of it, instead of closing the panel — the opposite of what players expect from a "back" key.

2. **Panels don't close each other.** Each UI toggles its own panel with no awareness of the others, so Inventory + Equipment + Quest + Market can all be open and overlapping at once. There's no single "only one window at a time" rule.

3. **Latent null-reference in `InventoryUI`.** `Update()` did `panel.SetActive(!panel.activeSelf)` with no null check, while every other UI (`EquipmentUI`, `QuestUI`, `MarketUI`, `ShopUI`) guards its panel reference. If the Inventory panel field is ever unassigned, pressing `I` throws a `NullReferenceException` every frame the key is pressed.

## Changes made (safe, self-contained)

**New file — `Assets/Script/Core/Menu/UIPanelManager.cs`.** A lightweight coordinator that is fully decoupled: it operates on panel **root GameObjects** assigned in the Inspector, so it references none of your UI scripts' internals. If left unwired it does nothing, and existing behaviour is unchanged. It provides:

- `CloseOpenPanels()` — closes any open gameplay panels; returns whether it closed anything.
- `AnyPanelOpen()` — query helper.
- **Mutual exclusion** — in `Update()`, when a panel newly opens, the others auto-close (toggle via `SetActive`, so it never fights each UI's own toggle logic). Can be turned off with the `enforceMutualExclusion` checkbox.
- Each entry supports **companion objects** (e.g. Quest's log + details panels close together with the main quest panel).

**Edit — `GameMenuManager.cs` (`Update`).** Before opening the pause menu, ESC now asks the coordinator to close an open panel first:

```csharp
if (!_isPaused && UIPanelManager.Instance != null && UIPanelManager.Instance.CloseOpenPanels())
    return; // a HUD panel was open; ESC closed it instead of pausing
```

Null-guarded, so if `UIPanelManager` isn't in the scene the original behaviour is untouched. No braces/structure changed beyond this block.

**Edit — `InventoryUI.cs` (`Update`).** Added the missing null check: `if (Input.GetKeyDown(KeyCode.I) && panel != null)`.

## How to enable it in Unity (2 minutes)

1. Add an empty GameObject to the game scene (e.g. `UIPanelManager`) and attach the `UIPanelManager` component.
2. In the Inspector, expand **Panels** and add one entry per window, dragging each panel's **root** object into `root`:
   - Inventory → `InventoryUI.panel`
   - Equipment → `EquipmentUI.equipmentPanel` (companion: `equipmentInfoPanel`)
   - Quest → `QuestUI.questPanel` (companions: `questLogPanel`, `questDetailsPanel`)
   - Market/Shop → `MarketUI.marketPanel` (companion: `ShopUI.shopPanel`)
3. Leave `Enforce Mutual Exclusion` checked. Done — ESC now backs out of panels, and only one window opens at a time.

## Recommended next (not auto-applied, to avoid touching scene/behaviour blindly)

- **Consistent hotkey discoverability:** keys are scattered (`I`, `E`, `Q`, `S`). Consider a small on-screen legend or a single quick-bar, and exposing each key as an Inspector field (Equipment/Quest already do; Inventory and Market hardcode theirs).
- **Pause-state input lock:** when `GameMenuManager` is paused (`Time.timeScale = 0`), the panel hotkeys still respond. Consider ignoring `I/E/Q/S` while `GameMenuManager.Instance.IsPaused()`.
- **Controller/gamepad nav:** none of the panels set a default selected `EventSystem` object on open, so gamepad/keyboard navigation has no starting focus. Worth adding if you target controllers.
- **`MarketUI` null-safety:** `OpenMarket()`/`Update()` use `marketPanel.activeSelf` without null checks, same latent issue as the Inventory one that was fixed.
