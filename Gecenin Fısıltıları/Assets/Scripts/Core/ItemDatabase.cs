using System.Collections.Generic;
using UnityEngine;

public class ItemDatabase : MonoBehaviour
{
    public static ItemDatabase Instance;
    public List<ItemData> items;

    Dictionary<string, ItemData> dict = new();

    void Awake()
    {
        if (Instance == null) Instance = this;
        else Destroy(gameObject);

        foreach (var i in items)
            dict[i.itemID] = i;
    }

    public ItemData GetByID(string id) => dict[id];
}
