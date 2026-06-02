using UnityEngine;

/// <summary>
/// Sahnedeki etkileşim noktası. interactTag, QuestObjective.interactObjectTag ile eşleşmeli
/// (Ashenveil factory varsayılan olarak objectiveID kullanır).
/// </summary>
public class QuestInteractTrigger : QuestPlayerTriggerBase
{
    [Header("Interact")]
    [Tooltip("Boşsa GameObject adı kullanılır.")]
    public string interactTag;

    [Min(1)]
    public int progressAmount = 1;

    protected override void OnFire()
    {
        string tag = string.IsNullOrEmpty(interactTag) ? gameObject.name : interactTag;
        QuestManager.Instance.NotifyObjectInteracted(tag, progressAmount);
    }
}
