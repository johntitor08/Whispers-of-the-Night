using System.IO;
using UnityEngine;
using UnityEngine.SceneManagement;

public static class SaveSystem
{
    static string Path => Application.persistentDataPath + "/save.json";

    public static void SaveGame()
    {
        SaveData data = new();

        foreach (var pair in InventoryManager.Instance.GetItems())
        {
            data.itemIDs.Add(pair.Key);
            data.itemCounts.Add(pair.Value);
        }

        data.currentScene = SceneManager.GetActiveScene().name;
        data.storyFlags.AddRange(StoryFlags.flags);

        File.WriteAllText(Path, JsonUtility.ToJson(data, true));
    }

    public static void LoadGame()
    {
        if (!File.Exists(Path)) return;

        SaveData data = JsonUtility.FromJson<SaveData>(File.ReadAllText(Path));

        InventoryManager.Instance.Clear();

        for (int i = 0; i < data.itemIDs.Count; i++)
        {
            ItemData item = ItemDatabase.Instance.GetByID(data.itemIDs[i]);
            InventoryManager.Instance.AddItem(item, data.itemCounts[i]);
        }

        StoryFlags.flags = new(data.storyFlags);

        if (!string.IsNullOrEmpty(data.currentScene))
            SceneManager.LoadScene(data.currentScene);
    }
}
