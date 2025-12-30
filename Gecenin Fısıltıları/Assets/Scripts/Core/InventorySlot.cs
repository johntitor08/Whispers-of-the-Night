using UnityEngine;
using UnityEngine.UI;
using TMPro;

public class InventorySlot : MonoBehaviour
{
    public Image icon;
    public TextMeshProUGUI itemName;
    private ItemData currentItem;

    public void Setup(ItemData item)
    {
        currentItem = item;
        icon.sprite = item.icon;
        itemName.text = item.itemName;
        icon.enabled = true;
    }

    public void Clear()
    {
        currentItem = null;
        icon.sprite = null;
        itemName.text = "";
        icon.enabled = false;
    }

    public void OnClick()
    {
        InventoryUI.Instance.ShowItemDetail(currentItem);
    }
}
