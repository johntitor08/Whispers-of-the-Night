using System.IO;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

// One-shot importer that reads a JSON produced by the localization tooling and writes
// Turkish (*TR) fields (and optional EN base corrections) onto item/quest/enemy/status/set
// ScriptableObjects. Reusable across translation batches.
public static class LocalizationImporter
{
    // Absolute path to the batch file (produced in the session scratchpad).
    const string JsonPath = @"C:\Users\Gaming\AppData\Local\Temp\claude\C--main-Unity-Whispers-of-the-Night\51ef1efb-71f5-4e7a-b7b0-8efa3c797fe7\scratchpad\loc_apply.json";

    [System.Serializable] public class ObjLoc { public string objectiveID; public string en; public string tr; }
    [System.Serializable] public class AssetLoc {
        public string path; public string type;
        public string nameEN, nameTR, descEN, descTR, readTextTR;
        public ObjLoc[] objectives;
    }
    [System.Serializable] public class Root { public AssetLoc[] assets; }

    static string ToAssetPath(string p)
    {
        p = p.Replace('\\','/');
        int idx = p.IndexOf("Assets/");
        return idx >= 0 ? p.Substring(idx) : p;
    }

    static bool Set(ref string field, string val)
    {
        if (!string.IsNullOrEmpty(val) && field != val) { field = val; return true; }
        return false;
    }

    // ---- Dialogue node text importer (used to translate EN-folder DialogueNode assets) ----
    [System.Serializable] public class DlgNode {
        public string path; public string speaker; public string[] lines;   // EN overrides (optional)
        public string speakerTR; public string[] linesTR; public string[] choicesTR; // inline TR
    }
    [System.Serializable] public class DlgRoot { public DlgNode[] nodes; }

    public static string ImportDialogue(string jsonPath)
    {
        if (!File.Exists(jsonPath)) return "JSON not found: " + jsonPath;
        var root = JsonUtility.FromJson<DlgRoot>(File.ReadAllText(jsonPath));
        if (root == null || root.nodes == null) return "parse failed";
        int changed = 0, missing = 0;
        foreach (var n in root.nodes)
        {
            var node = AssetDatabase.LoadAssetAtPath<DialogueNode>(n.path);
            if (node == null) { missing++; Debug.LogWarning("[DlgApply] missing " + n.path); continue; }
            bool dirty = false;
            if (!string.IsNullOrEmpty(n.speaker) && node.speakerName != n.speaker) { node.speakerName = n.speaker; dirty = true; }
            if (n.lines != null && n.lines.Length > 0) { node.lines = n.lines; dirty = true; }
            if (!string.IsNullOrEmpty(n.speakerTR) && node.speakerNameTR != n.speakerTR) { node.speakerNameTR = n.speakerTR; dirty = true; }
            if (n.linesTR != null && n.linesTR.Length > 0) { node.linesTR = n.linesTR; dirty = true; }
            if (n.choicesTR != null && node.choices != null)
            {
                int m = System.Math.Min(n.choicesTR.Length, node.choices.Length);
                for (int k = 0; k < m; k++)
                    if (!string.IsNullOrEmpty(n.choicesTR[k]) && node.choices[k] != null && node.choices[k].choiceTextTR != n.choicesTR[k])
                    { node.choices[k].choiceTextTR = n.choicesTR[k]; dirty = true; }
            }
            if (dirty) { EditorUtility.SetDirty(node); changed++; }
        }
        AssetDatabase.SaveAssets();
        return $"changed={changed} missing={missing} total={root.nodes.Length}";
    }

    // ---- Guide entry (books/characters/lore) TR importer ----
    [System.Serializable] public class GuideTR { public string path; public string titleTR; public string bodyTR; }
    [System.Serializable] public class GuideRoot { public GuideTR[] entries; }

    public static string ImportGuide(string jsonPath)
    {
        if (!File.Exists(jsonPath)) return "JSON not found: " + jsonPath;
        var root = JsonUtility.FromJson<GuideRoot>(File.ReadAllText(jsonPath));
        if (root == null || root.entries == null) return "parse failed";
        int changed = 0, missing = 0;
        foreach (var e in root.entries)
        {
            var g = AssetDatabase.LoadAssetAtPath<GuideEntry>(e.path);
            if (g == null) { missing++; Debug.LogWarning("[GuideImport] missing " + e.path); continue; }
            bool dirty = false;
            dirty |= Set(ref g.titleTR, e.titleTR);
            dirty |= Set(ref g.bodyTR, e.bodyTR);
            if (dirty) { EditorUtility.SetDirty(g); changed++; }
        }
        AssetDatabase.SaveAssets();
        return $"changed={changed} missing={missing} total={root.entries.Length}";
    }

    [MenuItem("Tools/Localization/Import TR Batch")]
    public static void ImportBatch()
    {
        if (!File.Exists(JsonPath)) { Debug.LogError("[LocImport] JSON not found: " + JsonPath); return; }
        var root = JsonUtility.FromJson<Root>(File.ReadAllText(JsonPath));
        if (root == null || root.assets == null) { Debug.LogError("[LocImport] parse failed"); return; }

        int changed = 0, missing = 0;
        foreach (var a in root.assets)
        {
            string ap = ToAssetPath(a.path);
            var so = AssetDatabase.LoadAssetAtPath<ScriptableObject>(ap);
            if (so == null) { Debug.LogWarning("[LocImport] not found: " + ap); missing++; continue; }
            bool dirty = false;

            switch (a.type)
            {
                case "item":
                {
                    var d = so as ItemData; if (d == null) break;
                    dirty |= Set(ref d.itemName, a.nameEN);
                    dirty |= Set(ref d.itemNameTR, a.nameTR);
                    dirty |= Set(ref d.description, a.descEN);
                    dirty |= Set(ref d.descriptionTR, a.descTR);
                    dirty |= Set(ref d.readTextTR, a.readTextTR);
                    break;
                }
                case "quest":
                {
                    var d = so as QuestData; if (d == null) break;
                    dirty |= Set(ref d.questName, a.nameEN);
                    dirty |= Set(ref d.questNameTR, a.nameTR);
                    dirty |= Set(ref d.description, a.descEN);
                    dirty |= Set(ref d.descriptionTR, a.descTR);
                    if (a.objectives != null && d.objectives != null)
                    {
                        foreach (var o in a.objectives)
                        {
                            foreach (var qo in d.objectives)
                            {
                                if (qo != null && qo.objectiveID == o.objectiveID)
                                {
                                    dirty |= Set(ref qo.description, o.en);
                                    dirty |= Set(ref qo.descriptionTR, o.tr);
                                }
                            }
                        }
                    }
                    break;
                }
                case "enemy":
                {
                    var d = so as EnemyData; if (d == null) break;
                    dirty |= Set(ref d.enemyName, a.nameEN);
                    dirty |= Set(ref d.enemyNameTR, a.nameTR);
                    dirty |= Set(ref d.description, a.descEN);
                    dirty |= Set(ref d.descriptionTR, a.descTR);
                    break;
                }
                case "status":
                {
                    var d = so as StatusEffectData; if (d == null) break;
                    dirty |= Set(ref d.effectName, a.nameEN);
                    dirty |= Set(ref d.effectNameTR, a.nameTR);
                    dirty |= Set(ref d.description, a.descEN);
                    dirty |= Set(ref d.descriptionTR, a.descTR);
                    break;
                }
                case "set":
                {
                    var d = so as EquipmentSetData; if (d == null) break;
                    dirty |= Set(ref d.setName, a.nameEN);
                    dirty |= Set(ref d.setNameTR, a.nameTR);
                    break;
                }
            }

            if (dirty) { EditorUtility.SetDirty(so); changed++; }
        }

        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Debug.Log($"[LocImport] done. changed={changed}, missing={missing}, total={root.assets.Length}");
    }
}
