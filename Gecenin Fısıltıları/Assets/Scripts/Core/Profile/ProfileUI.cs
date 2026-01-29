using UnityEngine;
using TMPro;
using UnityEngine.UI;

public class ProfileUI : MonoBehaviour
{
    public static ProfileUI Instance;
    private bool isSubscribed = false;

    [Header("Profile Panel")]
    public GameObject profilePanel;
    public TextMeshProUGUI playerNameText;
    public TextMeshProUGUI levelText;
    public TextMeshProUGUI currencyText;
    public Slider expBar;
    public TextMeshProUGUI expText;

    [Header("Settings")]
    public bool showProfilePanel = true;
    public KeyCode toggleKey = KeyCode.P;

    void Awake()
    {
        Instance = this;
    }

    void Start()
    {
        if (profilePanel != null)
            profilePanel.SetActive(showProfilePanel);

        TrySubscribe();
        Refresh();
    }

    void OnEnable()
    {
        if (ProfileManager.Instance == null)
            ProfileManager.OnReady += TrySubscribe;
    }

    void OnDisable()
    {
        Unsubscribe();
        ProfileManager.OnReady -= TrySubscribe;
    }

    void Update()
    {
        if (Input.GetKeyDown(toggleKey) && profilePanel != null)
        {
            bool active = !profilePanel.activeSelf;
            profilePanel.SetActive(active);

            if (active)
                Refresh();
        }
    }

    void TrySubscribe()
    {
        if (ProfileManager.Instance == null || isSubscribed)
            return;

        ProfileManager.Instance.OnProfileChanged += Refresh;
        ProfileManager.Instance.OnCurrencyChanged += Refresh;
        isSubscribed = true;
        Refresh();
    }

    void Unsubscribe()
    {
        if (!isSubscribed || ProfileManager.Instance == null)
            return;

        ProfileManager.Instance.OnProfileChanged -= Refresh;
        ProfileManager.Instance.OnCurrencyChanged -= Refresh;
        isSubscribed = false;
    }

    public void Refresh()
    {
        if (ProfileManager.Instance == null)
            return;

        PlayerProfile profile = ProfileManager.Instance.profile;

        if (playerNameText != null)
            playerNameText.text = profile.playerName;

        if (levelText != null)
            levelText.text = $"Level {profile.level}";

        if (currencyText != null)
            currencyText.text = $"{profile.currency} Gold";

        if (expBar != null)
        {
            expBar.maxValue = profile.experienceToNextLevel;
            expBar.value = profile.experience;
        }

        if (expText != null)
            expText.text =
                $"{profile.experience} / {profile.experienceToNextLevel} XP";
    }
}
