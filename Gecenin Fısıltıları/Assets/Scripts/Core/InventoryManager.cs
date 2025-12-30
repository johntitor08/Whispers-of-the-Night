using System.Collections.Generic;
using UnityEngine;

public class InventoryManager : MonoBehaviour
{
    public static InventoryManager Instance;

    public List<ItemData> items = new List<ItemData>();

    public delegate void OnInventoryChanged();
    public event OnInventoryChanged onInventoryChanged;

    private void Awake()
    {
        if (Instance == null) Instance = this;
        else Destroy(gameObject);
    }

    public void AddItem(ItemData item)
    {
        items.Add(item);
        onInventoryChanged?.Invoke();
    }

    public void RemoveItem(ItemData item)
    {
        items.Remove(item);
        onInventoryChanged?.Invoke();
    }

    public bool HasItem(string id)
    {
        foreach (var item in items)
            if (item.itemID == id) return true;

        return false;
    }
}
