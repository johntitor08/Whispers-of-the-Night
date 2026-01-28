using System.Collections.Generic;
using UnityEngine;

public class ShopManager : MonoBehaviour
{
    public static ShopManager Instance;
    private readonly Dictionary<string, int> stock = new();

    [Header("Shop Items")]
    public ShopItemData[] shopItems;

    void Awake()
    {
        if (Instance != null)
        {
            Destroy(gameObject);
            return;
        }

        Instance = this;
        DontDestroyOnLoad(gameObject);
        InitializeStock();
    }

    void InitializeStock()
    {
        if (!LoadShopStock(out List<ShopStockData> savedStock))
        {
            stock.Clear();

            foreach (var item in shopItems)
            {
                if (!item.unlimitedStock)
                    stock[item.item.itemID] = item.stockAmount;
            }
        }
        else
        {
            stock.Clear();

            foreach (var s in savedStock)
                stock[s.itemID] = s.amount;
        }
    }

    public bool CanBuy(ShopItemData shopItem)
    {
        if (shopItem == null || shopItem.item == null || ProfileManager.Instance == null)
            return false;

        var profile = ProfileManager.Instance.profile;
        bool meetsLevel = profile.level >= shopItem.requiredLevel;
        bool meetsFlag = !shopItem.requiresFlag || StoryFlags.Has(shopItem.requiredFlag);
        bool hasCurrency = profile.currency >= shopItem.price;
        bool hasStock = shopItem.unlimitedStock || GetStock(shopItem.item.itemID) > 0;
        return meetsLevel && meetsFlag && hasCurrency && hasStock;
    }

    public bool BuyItem(ShopItemData shopItem)
    {
        if (shopItem == null || shopItem.item == null)
        {
            Debug.LogError("ShopItem null!");
            return false;
        }

        if (!CanBuy(shopItem))
            return false;

        if (!shopItem.unlimitedStock && !TryReduceStock(shopItem.item.itemID))
        {
            Debug.LogWarning($"Stock yetersiz: {shopItem.item.itemName}");
            return false;
        }

        if (!ProfileManager.Instance.SpendCurrency(shopItem.price))
        {
            Debug.LogWarning($"Para yetersiz: {shopItem.price} gold gerekli");
            return false;
        }

        InventoryManager.Instance.AddItem(shopItem.item, 1);
        Debug.Log($"Satın alındı: {shopItem.item.itemName}");
        return true;
    }

    public bool CanSell(ItemData item, int quantity)
    {
        if (InventoryManager.Instance == null || item == null) return false;
        return InventoryManager.Instance.GetQuantity(item) >= quantity;
    }

    public bool SellItem(ItemData item, int quantity, float sellRatio)
    {
        if (!CanSell(item, quantity) || sellRatio <= 0f) return false;
        int price = Mathf.RoundToInt(item.basePrice * sellRatio) * quantity;
        InventoryManager.Instance.RemoveItem(item, quantity);
        ProfileManager.Instance.AddCurrency(price);
        Debug.Log($"Satıldı: {item.itemName} x{quantity} = {price} gold");
        return true;
    }

    public int GetStock(string itemID)
    {
        return stock.TryGetValue(itemID, out int s) ? s : -1;
    }

    public bool TryReduceStock(string itemID, int amount = 1)
    {
        if (!stock.TryGetValue(itemID, out int current) || current < amount)
            return false;

        stock[itemID] = current - amount;
        return true;
    }

    public void SetStock(string itemID, int amount)
    {
        if (stock.ContainsKey(itemID))
            stock[itemID] = amount;
        else
            stock.Add(itemID, amount);
    }

    [System.Serializable]
    public class ShopStockData
    {
        public string itemID;
        public int amount;
    }

    public List<ShopStockData> GetStockDataForSave()
    {
        List<ShopStockData> list = new();

        foreach (var kvp in stock)
            list.Add(new ShopStockData { itemID = kvp.Key, amount = kvp.Value });

        return list;
    }

    public bool LoadShopStock(out List<ShopStockData> savedStock)
    {
        savedStock = null;
        if (!SaveSystem.HasSaveFile()) return false;
        SaveData data = SaveSystem.LoadShopStockData();
        if (data == null || data.shopStockIDs == null || data.shopStockAmounts == null) return false;
        savedStock = new List<ShopStockData>();

        for (int i = 0; i < data.shopStockIDs.Count && i < data.shopStockAmounts.Count; i++)
        {
            savedStock.Add(new ShopStockData
            {
                itemID = data.shopStockIDs[i],
                amount = data.shopStockAmounts[i]
            });
        }

        return true;
    }
}
