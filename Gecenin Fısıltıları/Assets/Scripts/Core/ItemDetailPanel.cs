using UnityEngine;
using TMPro;
using UnityEngine.UI;

public class ItemDetailPanel : MonoBehaviour
{
    public TextMeshProUGUI title;
    public TextMeshProUGUI description;
    public Button useButton;

    ItemData currentItem;

    public void Show(ItemData item)
    {
        currentItem = item;
        gameObject.SetActive(true);

        title.text = item.itemName;
        description.text = item.description;

        useButton.gameObject.SetActive(item.usable);
    }

    public void UseItem()
    {
        if (!currentItem.usable) return;

        //SceneEventManager.Instance.TriggerEvent(currentItem.useEventID);

        if (currentItem.consumable)
            InventoryManager.Instance.RemoveItem(currentItem);

        gameObject.SetActive(false);
    }
}
