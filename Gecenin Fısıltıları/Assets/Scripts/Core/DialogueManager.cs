using UnityEngine;
using TMPro;
using UnityEngine.UI;

public class DialogueManager : MonoBehaviour
{
    public static DialogueManager Instance;

    [Header("UI")]
    public TextMeshProUGUI dialogueText;
    public GameObject dialoguePanel;
    public GameObject dialogueBtn;
    public Transform choicesParent;
    public Button choiceButtonPrefab;

    [Header("Typing")]
    public Typewriter typewriter;

    DialogueNode currentNode;
    int lineIndex;
    bool showingChoices;

    void Awake()
    {
        Instance = this;
    }

    void Update()
    {
        if (!dialoguePanel.activeSelf || currentNode == null || showingChoices) return;

        if ((Input.GetKeyDown(KeyCode.Space) || Input.GetMouseButtonDown(0)) && !dialogueBtn.activeInHierarchy)
            OnSpacePressed();
    }

    public void StartDialogue(DialogueNode startNode)
    {
        dialoguePanel.SetActive(true);
        dialogueBtn.SetActive(false);
        choicesParent.gameObject.SetActive(false);

        currentNode = startNode;
        lineIndex = 0;
        showingChoices = false;

        currentNode.onEnter?.Invoke();
        ClearChoices();
        ShowLine();
    }

    void OnSpacePressed()
    {
        if (typewriter.IsTyping)
        {
            typewriter.Complete(dialogueText, currentNode.lines[lineIndex]);
            return;
        }

        NextLine();
    }

    void ShowLine()
    {
        typewriter.StartTyping(dialogueText, currentNode.lines[lineIndex]);
    }

    void NextLine()
    {
        if (lineIndex < currentNode.lines.Length - 1)
        {
            lineIndex++;
            ShowLine();
        }
        else ShowChoicesOrEnd();
    }

    void ShowChoicesOrEnd()
    {
        ClearChoices();

        if (currentNode.choices == null || currentNode.choices.Length == 0)
        {
            EndDialogue();
            return;
        }

        showingChoices = true;
        choicesParent.gameObject.SetActive(true);

        foreach (var choice in currentNode.choices)
        {
            if (choice.requiresFlag && !StoryFlags.Has(choice.requiredFlag)) continue;
            if (choice.requiresItem && InventoryManager.Instance.GetQuantity(choice.requiredItem) <= 0) continue;

            Button btn = Instantiate(choiceButtonPrefab, choicesParent);
            btn.GetComponentInChildren<TextMeshProUGUI>().text = choice.choiceText;

            btn.onClick.AddListener(() => SelectChoice(choice));
        }
    }

    void SelectChoice(DialogueChoice choice)
    {
        if (choice.consumeItem)
            InventoryManager.Instance.RemoveItem(choice.requiredItem, 1);

        if (choice.setFlag)
            StoryFlags.Add(choice.flagToSet);

        currentNode = choice.nextNode;
        lineIndex = 0;
        showingChoices = false;
        choicesParent.gameObject.SetActive(false);

        ClearChoices();
        currentNode.onEnter?.Invoke();
        ShowLine();
    }

    void ClearChoices()
    {
        foreach (Transform child in choicesParent)
            Destroy(child.gameObject);
    }

    void EndDialogue()
    {
        dialoguePanel.SetActive(false);
        dialogueBtn.SetActive(true);
        dialogueText.text = "";
        ClearChoices();
        showingChoices = false;
    }
}
