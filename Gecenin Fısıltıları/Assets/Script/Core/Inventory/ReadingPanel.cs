using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class ReadingPanel : MonoBehaviour
{
    public static ReadingPanel Instance;

    [Header("UI")]
    public GameObject panel;
    public TextMeshProUGUI title;
    public TextMeshProUGUI body;
    public Image icon;
    public Button closeButton;

    void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }

        Instance = this;
    }

    public void Show(string itemName, string content, Sprite itemIcon = null)
    {
        if (title != null)
            title.text = itemName;

        if (body != null)
            body.text = content;

        if (icon != null)
        {
            icon.sprite = itemIcon;
            icon.enabled = itemIcon != null;
        }

        if (closeButton != null)
        {
            closeButton.onClick.RemoveAllListeners();
            closeButton.onClick.AddListener(Close);
        }

        UIPanelAnimator.Show(panel);
    }

    public void Close() => UIPanelAnimator.Hide(panel);
}
