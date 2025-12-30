using UnityEngine;

[CreateAssetMenu(fileName = "ItemData", menuName = "Scriptable Objects/ItemData")]
public class ItemData : ScriptableObject
{
    public string itemID;
    public string itemName;
    [TextArea] public string description;
    public Sprite icon;

    public bool usable;
    public bool consumable;

    public string useEventID;
}
