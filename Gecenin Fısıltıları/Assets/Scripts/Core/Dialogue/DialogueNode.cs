using UnityEngine;
using UnityEngine.Events;

[System.Serializable]
public class DialogueChoice
{
    public string choiceText;
    public DialogueNode nextNode;

    [Header("Conditions")]
    public bool requiresFlag;
    public string requiredFlag;

    public bool requiresItem;
    public ItemData requiredItem;

    [Header("Effects")]
    public bool consumeItem;
    public bool setFlag;
    public string flagToSet;
}

[CreateAssetMenu(menuName = "Dialogue/Dialogue Node")]
public class DialogueNode : ScriptableObject
{
    [TextArea(2, 5)]
    public string[] lines;

    public DialogueChoice[] choices;

    public UnityEvent onEnter;
}
