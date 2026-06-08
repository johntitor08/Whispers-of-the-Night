# Ashenveil — Generated Dialogue (Bound Archivist / Foreign Echo / Sinned Guardian)

This folder now contains branching dialogue for all three Ashenveil story branches, in **English** and **Turkish**, written from the beats defined in the branch controllers (`BoundArchivistQuestController`, `ForeignEchoQuestController`, `SinnedGuardianQuestController`).

## Folder layout

```
Dialogue/Ashenveil/
  Bound Archivist/EN/   Bound Archivist/TR/    (13 nodes each)
  Foreign Echo/EN/      Foreign Echo/TR/       (11 nodes each)
  Sinned Guardian/EN/   Sinned Guardian/TR/    (14 nodes each)
```

Each `.asset` is a `DialogueNode` (same type as your Day 1 dialogue). Choices are linked node-to-node by GUID, so the conversations already branch correctly inside your existing `DialogueManager` — no code changes needed to play them.

## Story-flag wiring

Choices set your **real** `QuestFlags` strings via the node's `setFlag`/`flagToSet` fields, so playing the dialogue advances story state. Examples: `reversal_clause_known`, `chamber_target_known`, `voss_reversal_clause_hinted`, `three_families_located`. These match the flags the controllers read, so dialogue choices and quest objectives stay in sync.

## How to hook them up (per beat)

The controllers expect their `On…Complete()` methods to fire after the matching conversation. The simplest wiring, using your existing pattern:

1. Put a `DialogueTrigger` (or `NPCDialogue`) on the relevant NPC/object.
2. Assign the matching node as its start node — e.g. `BA_02_MarenGate` → the gate Maren trigger, `SG_03_Aslude` → Aslude at the well.
3. Call the controller hook when the dialogue ends. `DialogueManager.StartDialogue(node, callback)` already takes a completion callback, or use the node's `onExit` UnityEvent to invoke e.g. `BoundArchivistQuestController.OnMarenGateMet()`.

## Node → beat map

**Bound Archivist** — `BA_01_Opening` (sealed file/Brahma) → `BA_02_MarenGate` (`OnMarenGateMet`) → `BA_03_MarenKitchen` (`OnMarenKitchenComplete`) → `BA_04_Elis` (optional, `OnElisMet`) → `BA_05_EoW` (token choice, `OnEowOperativeMet`) → `BA_06_VossDay3` (`OnVossDay3Complete`) → `BA_07_CrossRef` (`OnCrossReferenceComplete`) → `BA_08_Complete` (EoW-invite choice, `OnQuestComplete`).

**Foreign Echo** — `FE_01_Opening` (shadow anomaly) → `FE_02_MarenDoor` (`OnMarenDoorComplete`) → `FE_03_Mission` (`OnMarenMissionGiven`) → `FE_04_Mireya` (optional, `OnMireyaMet`) → `FE_05_Chico` (exchange choice, `OnChicoMet`) → `FE_06_VossDay3` (`OnVossDay3Complete`) → `FE_07_Chamber` (crystals/record, `OnThreeCrystalsSeen`/`OnFourthSlotResonates`/`OnOriginatingRecordDetected`) → `FE_08_Complete` (`OnQuestComplete`).

**Sinned Guardian** — `SG_01_Opening` → `SG_02_MarenNight` (`OnMarenNightMet`) → `SG_03_Aslude` (`OnAsludeMet`) → `SG_04_Corvin` (optional, `OnCorvinOptionalSpoken`) → `SG_05_WesternEdge` (`OnWesternEdgeLearned`) → `SG_06_VossTracked` (`OnVossTracked`) → `SG_07_VossDay3` (`OnVossDay3Complete`) → `SG_08_SecondWall` (`OnSecondWallFound`/`OnSecondWallExamined`) → `SG_09_Complete` (`OnQuestComplete`).

## Day 2 & Day 3 (Serena main story, English)

New folders `Dialogue/Ashenveil/Day 2/` and `Day 3/` continue the Day 1 Serena storyline through to an ending, weaving in the main plot (Maren / Aslude / Voss) and refreshing the location NPCs. English only. Same `DialogueNode` format and `S#D#` scene convention as Day 1 (each `S#D1` starts a scene and chains to its follow-ups; new scenes are separate triggers).

**Day 2 — "The Emptied Farms" (20 nodes).** Morning with Serena (farms taken, not killed) → Maren reveals Voss the collector → Aslude at the well (carts return Day 3) → Serena evening/romance beat (fade-to-black) → night: Voss's contract is delivered. Plus 5 location refreshes (`D2_Home1`, `D2_Market1`, `D2_Gym1`, `D2_Office1`, `D2_Church1`).

**Day 3 — "The Day the Carts Stop" (24 nodes).** Dawn tension (Serena insists on coming) → Maren's reversal-clause briefing → Aslude's final intel → **Voss confrontation** (branching: make him name his price aloud, or refuse the bargain) → Serena raises the stakes mid-scene → boss hand-off → aftermath (`voss_defeated_clean`) → **Serena payoff ending** (fade-to-black). Plus 5 location refreshes (`D3_Home1` … `D3_Church1`).

**Climax wiring.** The Day-3 confrontation reuses your existing flags where they fit — `reversal_clause_known`, `voss_contract_player_aware`, `voss_defeated_clean`, `elder_truth_known` — and adds a few plain story flags for day/romance progression (`day2_started`, `day3_started`, `serena_night_day2`, `serena_fights_day3`, `serena_ending`). All set via the choice `setFlag`/`flagToSet` fields, same as everything else.

**Combat steps.** Where a fight belongs (Day 2 orc raid, Day 3 Voss boss), the dialogue ends and hands off — drive the actual battle through your `ScenarioManager` `ScenarioStep` (type `Combat`) or a `CombatTrigger`, with the dialogue node as the step's `dialogue`.

## Day 4 — "After the Ledger" (epilogue + hook, 18 nodes)

Folder `Dialogue/Ashenveil/Day 4/`. Closes the three-day arc and seeds what's next: the morning after with Serena → Maren reveals Voss was shipping his collections to a buyer (**the Hollow Court**) → Aslude traces the carts to a road off every map → a grey **Hollow envoy** at the gate (combat lead-in) → aftermath with Serena (fade-to-black) → the hook: the envoy's seal bears **Eulogy's mark**, three centuries dead, "(To be continued.)" Plus the five Day-4 location refreshes (`D4_Home1` … `D4_Church1`).

New flags introduced: `new_patron_known`, `hollow_court_known`, `refused_hollow_court`, `serena_day4`, `eulogy_secret_known`, `day4_complete`. Playable via **`Ashenveil_Day4.asset`** (`ashenveil_day4`, 7 steps incl. a Hollow-vanguard fight using the **Orc** enemy) — requires `day3_complete` and lists Day 3 as a prerequisite.

### Playable sequences — `ScenarioData` assets

Two `ScenarioData` assets now string the scenes and fights into runnable sequences (in `Assets/Scenario/`):

- **`Ashenveil_Day2.asset`** (`ashenveil_day2`) — 6 steps: morning → Maren → Aslude → **orc raid (Combat)** → Serena evening → Voss's contract. Sets `day2_complete`, grants 220 XP.
- **`Ashenveil_Day3.asset`** (`ashenveil_day3`) — 9 steps: dawn → Maren briefing → Aslude → Voss confrontation → Serena stakes → boss lead-in → **Voss boss (Combat)** → aftermath → Serena payoff. Requires `day2_complete`, lists Day 2 as a prerequisite, sets `voss_defeated_clean` + `scenario_completed` + `day3_complete`, grants 500 XP.

Each Dialogue step points at that scene's opening node (which chains to its own follow-ups). To run them: add both assets to your `ScenarioManager.availableScenarios` in the Inspector, then call `ScenarioManager.Instance.StartScenario(...)` (or trigger Day 2 when Day 1 ends).

**Enemies:** two dedicated `EnemyData` assets back the fights (`Assets/Enemy/`):

- **`Orc.asset`** ("Orc Raider") — HP 130, ATK 22, DEF 10, SPD 12, Aggressive AI; 70 XP / 40 gold. Used by the Day 2 raid step.
- **`Voss.asset`** ("Voss", boss) — HP 600, ATK 48, DEF 35, SPD 18, Finisher AI, 45% special-attack chance; 500 XP / 300 gold. Used by the Day 3 boss step.

Both have no sprite or loot assigned yet — drop in a sprite and (optionally) an `equipmentLootTable`/`possibleLoot` in the Inspector. Stats are a starting point; tune to your combat balance.

**Maturity.** Romance beats match Day 1's directness but stop at the threshold (fade-to-black; `fadeToBlack` is set on those nodes). Edit the `lines` freely to taste.

## Notes

- **Portraits are left empty** (`speakerPortrait: {fileID: 0}`) — assign Maren/Voss/Aslude/etc. sprites in the Inspector. `speakerNameColor` is set to your usual gold.
- `{playerName}` substitution is used throughout, exactly like your Day 1 lines.
- EN and TR are separate asset sets so you can localize by swapping which folder you reference. Both carry identical structure and identical flag wiring.
- The lines are a complete first draft in your established tone (records, contracts, the reversal clause, the shadow garden). Edit freely — the `lines` array is plain text.
