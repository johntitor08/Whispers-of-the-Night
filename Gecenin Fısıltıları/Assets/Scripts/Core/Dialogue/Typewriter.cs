using System.Collections;
using TMPro;
using UnityEngine;

public class Typewriter : MonoBehaviour
{
    public float speed = 0.03f;
    Coroutine routine;
    bool isTyping;

    public void StartTyping(TextMeshProUGUI textUI, string text)
    {
        if (routine != null)
            StopCoroutine(routine);

        routine = StartCoroutine(Type(textUI, text));
    }

    IEnumerator Type(TextMeshProUGUI textUI, string text)
    {
        isTyping = true;
        textUI.text = "";

        foreach (char c in text)
        {
            textUI.text += c;
            yield return new WaitForSeconds(speed);
        }

        isTyping = false;
        routine = null;
    }

    public void Complete(TextMeshProUGUI textUI, string fullText)
    {
        if (routine != null)
            StopCoroutine(routine);

        textUI.text = fullText;
        isTyping = false;
        routine = null;
    }

    public bool IsTyping => isTyping;
}
