using System;
using System.Collections.Generic;

[Serializable]
public class SaveData
{
    public List<string> itemIDs = new();
    public List<int> itemCounts = new();
    public string currentScene;
    public List<string> storyFlags = new();
}
