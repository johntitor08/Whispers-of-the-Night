using System;
using System.Collections.Generic;

[Serializable]
public class SaveData
{
    public List<string> itemIDs = new();
    public List<int> itemCounts = new();
    public string currentScene;
    public List<string> storyFlags = new();
    public TimePhase timePhase = TimePhase.Morning;
    public List<StatType> statTypes = new();
    public List<int> statValues = new();
}
