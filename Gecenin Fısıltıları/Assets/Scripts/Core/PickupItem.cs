using UnityEngine;

public class PickupItem : MonoBehaviour
{
    public ItemData item;

    public void Interact()
    {
        InventoryManager.Instance.AddItem(item);
        Destroy(gameObject);
    }
}
