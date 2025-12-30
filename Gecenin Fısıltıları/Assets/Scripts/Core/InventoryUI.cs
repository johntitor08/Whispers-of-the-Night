using UnityEngine;

public class InventoryUI : MonoBehaviour
{
    public static InventoryUI Instance;

    public GameObject inventoryPanel;
    public Transform content;
    public InventorySlot slotPrefab;

    public ItemDetailPanel detailPanel;

    private void Awake()
    {
        Instance = this;
    }

    private void Start()
    {
        InventoryManager.Instance.onInventoryChanged += Refresh;
        Refresh();
    }

    public void Toggle()
    {
        inventoryPanel.SetActive(!inventoryPanel.activeSelf);
    }

    void Refresh()
    {
        foreach (Transform t in content) Destroy(t.gameObject);

        foreach (var item in InventoryManager.Instance.items)
        {
            var slot = Instantiate(slotPrefab, content);
            slot.Setup(item);
        }
    }

    public void ShowItemDetail(ItemData item)
    {
        detailPanel.Show(item);
    }
}
