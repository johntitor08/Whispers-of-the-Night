using System;
using System.Collections.Generic;

[Serializable]
public class SaveData
{
    public List<string> itemIDs = new();
    public List<int> itemCounts = new();
    public string currentScene;
    public List<string> storyFlags = new();
    public List<StatType> statTypes = new();
    public List<int> statValues = new();
    public string playerName = "Player";
    public int playerLevel = 1;
    public int playerExperience = 0;
    public int playerExperienceToNext = 100;
    public int playerCurrency = 100;
    public List<string> shopStockIDs = new();
    public List<int> shopStockAmounts = new();
    public TimePhase currentTimePhase = TimePhase.Morning;
    public int currentDay = 1;
    public float phaseTimer = 0f;
    public List<EquippedItemSave> equippedItems = new();
}

[System.Serializable]
public class EquippedItemSave
{
    public EquipmentSlot slot;
    public string itemID;
}
