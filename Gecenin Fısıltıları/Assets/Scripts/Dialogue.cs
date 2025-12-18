using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class Dialogue : MonoBehaviour
{
    [Header("UI")]
    public TextMeshProUGUI dialogueText;
    public GameObject dialoguePanel;
    public Button startDialogueBtn;

    [Header("Dialogue Settings")]
    public string[] lines;
    public float typeDelay = 0.03f;

    private int index;
    private bool isTyping;

    void Start()
    {
        dialogueText.text = "";
    }

    void Update()
    {
        if (!dialoguePanel.activeSelf) return;

        if (Input.GetKeyDown(KeyCode.Space) && !startDialogueBtn.gameObject.activeInHierarchy)
        {
            if (isTyping)
            {
                // Yazýyý anýnda bitir
                StopAllCoroutines();
                dialogueText.text = lines[index];
                isTyping = false;
            }
            else
            {
                // Sonrakine geç
                NextLine();
            }
        }
    }

    public void StartDialogue()
    {
        startDialogueBtn.gameObject.SetActive(false);
        index = 0;
        dialogueText.text = "";
        StartCoroutine(TypeLine());
    }

    IEnumerator TypeLine()
    {
        isTyping = true;
        dialogueText.text = "";

        foreach (char c in lines[index])
        {
            dialogueText.text += c;
            yield return new WaitForSeconds(typeDelay);
        }

        isTyping = false;
    }

    void NextLine()
    {
        if (index < lines.Length - 1)
        {
            index++;
            StartCoroutine(TypeLine());
        }
        else
        {
            // Diyalog bitti
            dialoguePanel.SetActive(false);
            dialogueText.text = "";
        }
    }
}
