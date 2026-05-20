using UnityEngine;
using UnityEngine.UI;
using TMPro;
using System.Collections.Generic;

public class QuestTrackerEntry : MonoBehaviour
{
    [Header("UI Elements")]
    public TextMeshProUGUI questNameText;
    public RectTransform objectivesContainer;
    public TextMeshProUGUI objectiveTextPrefab;
    public ScrollRect scrollRect;

    [Header("Sizing")]
    public float objectiveRowHeight = 50f;
    public int maxVisibleRows = 5;
    public float questNameHeight = 40f;
    public float nameToObjectivesGap = 6f;
    public float verticalPadding = 8f;

    private readonly List<TextMeshProUGUI> objectiveTexts = new();

    public void Setup(QuestData quest)
    {
        if (QuestManager.Instance == null)
            return;

        if (questNameText != null)
            questNameText.text = quest.questName;

        var incompleteObjectives = new List<(QuestObjective obj, ObjectiveRuntimeState state)>();

        foreach (var objective in quest.objectives)
        {
            var state = QuestManager.Instance.GetObjectiveState(quest.questID, objective.objectiveID);

            if (!state.isCompleted)
                incompleteObjectives.Add((objective, state));
        }

        int count = incompleteObjectives.Count;

        while (objectiveTexts.Count < count)
        {
            var t = Instantiate(objectiveTextPrefab, objectivesContainer);
            objectiveTexts.Add(t);
        }

        for (int i = 0; i < objectiveTexts.Count; i++)
        {
            if (i < count)
            {
                var (obj, state) = incompleteObjectives[i];
                var textComp = objectiveTexts[i];
                textComp.text = $"• {obj.description} ({state.currentProgress}/{obj.GetRequiredCount()})";
                textComp.gameObject.SetActive(true);
                var rt = textComp.rectTransform;
                rt.anchorMin = new Vector2(0f, 1f);
                rt.anchorMax = new Vector2(1f, 1f);
                rt.pivot = new Vector2(0.5f, 1f);
                rt.offsetMin = new Vector2(rt.offsetMin.x, 0f);
                rt.offsetMax = new Vector2(rt.offsetMax.x, 0f);
                rt.anchoredPosition = new Vector2(0f, -i * objectiveRowHeight);
                rt.sizeDelta = new Vector2(0f, objectiveRowHeight);
            }
            else
            {
                objectiveTexts[i].gameObject.SetActive(false);
            }
        }

        float totalContentHeight = count * objectiveRowHeight;
        objectivesContainer.sizeDelta = new Vector2(objectivesContainer.sizeDelta.x, totalContentHeight);
        bool needsScroll = count > maxVisibleRows;
        float visibleAreaHeight = needsScroll ? maxVisibleRows * objectiveRowHeight : totalContentHeight;
        UpdateScrollRect(visibleAreaHeight, needsScroll);
        ResizeSelf(visibleAreaHeight, count);
    }

    private void UpdateScrollRect(float visibleAreaHeight, bool needsScroll)
    {
        if (scrollRect == null)
            return;

        scrollRect.horizontal = false;
        scrollRect.vertical = needsScroll;
        scrollRect.verticalScrollbar = needsScroll ? scrollRect.verticalScrollbar : null;
        scrollRect.verticalNormalizedPosition = 1f;

        if (scrollRect.TryGetComponent<RectTransform>(out var scrollRt))
            scrollRt.sizeDelta = new Vector2(scrollRt.sizeDelta.x, visibleAreaHeight);
    }

    private void ResizeSelf(float visibleAreaHeight, int objectiveCount)
    {
        if (!TryGetComponent<RectTransform>(out var selfRt))
            return;

        float gap = objectiveCount > 0 ? nameToObjectivesGap : 0f;
        float height = verticalPadding + questNameHeight + gap + visibleAreaHeight + verticalPadding;
        selfRt.sizeDelta = new Vector2(selfRt.sizeDelta.x, height);
    }
}
