using UnityEngine;
using System.Collections.Generic;

public class PlayerStats : MonoBehaviour
{
    public static PlayerStats Instance;

    [System.Serializable]
    public class Stat
    {
        public StatType type;
        public int baseValue = 10;
        public int currentValue;
    }

    public List<Stat> stats = new();

    Dictionary<StatType, Stat> dict = new();

    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            DontDestroyOnLoad(gameObject);
        }
        else Destroy(gameObject);

        foreach (var s in stats)
        {
            s.currentValue = s.baseValue;
            dict[s.type] = s;
        }
    }

    public int Get(StatType type) => dict[type].currentValue;

    public void Modify(StatType type, int amount)
    {
        dict[type].currentValue += amount;
        SaveSystem.SaveGame();
    }
}
