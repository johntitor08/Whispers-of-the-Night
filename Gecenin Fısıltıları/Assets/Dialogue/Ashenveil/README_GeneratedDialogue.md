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

## Notes

- **Portraits are left empty** (`speakerPortrait: {fileID: 0}`) — assign Maren/Voss/Aslude/etc. sprites in the Inspector. `speakerNameColor` is set to your usual gold.
- `{playerName}` substitution is used throughout, exactly like your Day 1 lines.
- EN and TR are separate asset sets so you can localize by swapping which folder you reference. Both carry identical structure and identical flag wiring.
- The lines are a complete first draft in your established tone (records, contracts, the reversal clause, the shadow garden). Edit freely — the `lines` array is plain text.
