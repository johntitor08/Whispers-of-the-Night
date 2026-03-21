using System.Collections;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class ProfileUI : MonoBehaviour
{
    public static ProfileUI Instance;
    private bool statsSubscribed = false;
    private readonly int[] pendingStatIncreases = new int[6];
    private readonly Dictionary<StatType, Vector3> _originalTextScales = new();
    private readonly Dictionary<StatType, Coroutine> _pulseCoroutines = new();

    [Header("Panel")]
    public GameObject profilePanel;

    [Header("Profile Texts")]
    public TextMeshProUGUI playerNameText;
    public TextMeshProUGUI levelText;
    public TextMeshProUGUI currencyText;
    public TextMeshProUGUI expText;
    public Slider expBar;
    public TextMeshProUGUI statPointsText;

    [Header("Profile Icon")]
    public Image profileIcon;

    [Header("Health Bar")]
    public Slider healthBar;
    public TextMeshProUGUI healthText;
    public Image healthFillImage;
    public Color healthHighColor = Color.green;
    public Color healthMediumColor = Color.yellow;
    public Color healthLowColor = Color.red;

    [Header("Energy Bar")]
    public Slider energyBar;
    public TextMeshProUGUI energyText;
    public Image energyFillImage;
    public Color energyColor = new(0.3f, 0.5f, 1f);

    [Header("Stats Display")]
    public TextMeshProUGUI strengthText;
    public TextMeshProUGUI intelligenceText;
    public TextMeshProUGUI charismaText;
    public TextMeshProUGUI defenseText;
    public TextMeshProUGUI speedText;
    public TextMeshProUGUI luckText;

    [Header("Stats Buttons")]
    public Button strengthIncrementButton;
    public Button intelligenceIncrementButton;
    public Button charismaIncrementButton;
    public Button defenseIncrementButton;
    public Button speedIncrementButton;
    public Button luckIncrementButton;
    public Button strengthDecrementButton;
    public Button intelligenceDecrementButton;
    public Button charismaDecrementButton;
    public Button defenseDecrementButton;
    public Button speedDecrementButton;
    public Button luckDecrementButton;

    [Header("Stat Button Sprites")]
    public Sprite incrementButtonDefault;
    public Sprite incrementButtonAvailable;

    [Header("Equipment Display")]
    public Image equipmentSlot1;
    public Image equipmentSlot2;
    public Image equipmentSlot3;
    public Image equipmentSlot4;
    public Image equipmentSlot5;
    public Image equipmentSlot6;

    [Header("Equipment Icon Images")]
    public Image equipmentIcon1;
    public Image equipmentIcon2;
    public Image equipmentIcon3;
    public Image equipmentIcon4;
    public Image equipmentIcon5;
    public Image equipmentIcon6;

    [Header("Rarity Border Sprites")]
    public Sprite commonBorder;
    public Sprite rareBorder;
    public Sprite epicBorder;
    public Sprite legendaryBorder;
    public Sprite godlyBorder;
    public Sprite emptyBorder;

    [Header("Settings")]
    public KeyCode toggleKey = KeyCode.P;

    [Header("Database")]
    public ProfileIconDatabase iconDatabase;

    private void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }

        Instance = this;
    }

    private void OnEnable()
    {
        if (ProfileManager.Instance != null)
        {
            ProfileManager.Instance.OnProfileChanged -= RefreshProfile;
            ProfileManager.Instance.OnProfileChanged += RefreshProfile;
            ProfileManager.Instance.OnCurrencyChanged -= RefreshProfile;
            ProfileManager.Instance.OnCurrencyChanged += RefreshProfile;
        }
        else
        {
            ProfileManager.OnReady -= OnProfileManagerReady;
            ProfileManager.OnReady += OnProfileManagerReady;
        }

        if (EquipmentManager.Instance != null)
        {
            EquipmentManager.Instance.OnEquipmentChanged -= RefreshEquipmentSlots;
            EquipmentManager.Instance.OnEquipmentChanged += RefreshEquipmentSlots;
        }
        else
            EquipmentManager.OnReady += OnEquipmentManagerReady;

        RefreshAll();

        if (PlayerStats.Instance != null)
            SubscribeToStats();
        else
            PlayerStats.OnReady += SubscribeToStats;

        WireStatButtons();
    }

    private void OnDisable()
    {
        if (ProfileManager.Instance != null)
        {
            ProfileManager.Instance.OnProfileChanged -= RefreshProfile;
            ProfileManager.Instance.OnCurrencyChanged -= RefreshProfile;
        }

        ProfileManager.OnReady -= OnProfileManagerReady;

        if (EquipmentManager.Instance != null)
            EquipmentManager.Instance.OnEquipmentChanged -= RefreshEquipmentSlots;

        EquipmentManager.OnReady -= OnEquipmentManagerReady;

        if (statsSubscribed && PlayerStats.Instance != null)
        {
            PlayerStats.Instance.OnHealthChanged -= UpdateHealthBar;
            PlayerStats.Instance.OnEnergyChanged -= UpdateEnergyBar;
            PlayerStats.Instance.OnStatChanged -= OnStatChanged;
            statsSubscribed = false;
        }

        PlayerStats.OnReady -= SubscribeToStats;

        foreach (var kvp in _pulseCoroutines)
        {
            if (kvp.Value != null) StopCoroutine(kvp.Value);
        }

        foreach (var kvp in _originalTextScales)
        {
            var text = GetTextForStat(kvp.Key);
            if (text != null) text.transform.localScale = kvp.Value;
        }

        _pulseCoroutines.Clear();
    }

    private void Update()
    {
        if (Input.GetKeyDown(toggleKey) && profilePanel != null)
        {
            profilePanel.SetActive(!profilePanel.activeSelf);

            if (profilePanel.activeSelf)
                RefreshAll();
        }
    }

    private void SubscribeToStats()
    {
        if (PlayerStats.Instance != null && !statsSubscribed)
        {
            PlayerStats.Instance.OnHealthChanged += UpdateHealthBar;
            PlayerStats.Instance.OnEnergyChanged += UpdateEnergyBar;
            PlayerStats.Instance.OnStatChanged += OnStatChanged;
            statsSubscribed = true;
            RefreshAll();
        }
    }

    private void OnProfileManagerReady()
    {
        ProfileManager.OnReady -= OnProfileManagerReady;
        ProfileManager.Instance.OnProfileChanged -= RefreshProfile;
        ProfileManager.Instance.OnProfileChanged += RefreshProfile;
        ProfileManager.Instance.OnCurrencyChanged -= RefreshProfile;
        ProfileManager.Instance.OnCurrencyChanged += RefreshProfile;
        RefreshAll();
    }

    private void WireStatButtons()
    {
        if (strengthIncrementButton != null)
        {
            strengthIncrementButton.onClick.RemoveAllListeners();
            strengthIncrementButton.onClick.AddListener(() => IncrementStat(StatType.Strength, 0));
        }

        if (strengthDecrementButton != null)
        {
            strengthDecrementButton.onClick.RemoveAllListeners();
            strengthDecrementButton.onClick.AddListener(() => DecrementStat(StatType.Strength, 0));
        }

        if (intelligenceIncrementButton != null)
        {
            intelligenceIncrementButton.onClick.RemoveAllListeners();
            intelligenceIncrementButton.onClick.AddListener(() => IncrementStat(StatType.Intelligence, 1));
        }

        if (intelligenceDecrementButton != null)
        {
            intelligenceDecrementButton.onClick.RemoveAllListeners();
            intelligenceDecrementButton.onClick.AddListener(() => DecrementStat(StatType.Intelligence, 1));
        }

        if (charismaIncrementButton != null)
        {
            charismaIncrementButton.onClick.RemoveAllListeners();
            charismaIncrementButton.onClick.AddListener(() => IncrementStat(StatType.Charisma, 2));
        }

        if (charismaDecrementButton != null)
        {
            charismaDecrementButton.onClick.RemoveAllListeners();
            charismaDecrementButton.onClick.AddListener(() => DecrementStat(StatType.Charisma, 2));
        }

        if (defenseIncrementButton != null)
        {
            defenseIncrementButton.onClick.RemoveAllListeners();
            defenseIncrementButton.onClick.AddListener(() => IncrementStat(StatType.Defense, 3));
        }

        if (defenseDecrementButton != null)
        {
            defenseDecrementButton.onClick.RemoveAllListeners();
            defenseDecrementButton.onClick.AddListener(() => DecrementStat(StatType.Defense, 3));
        }

        if (speedIncrementButton != null)
        {
            speedIncrementButton.onClick.RemoveAllListeners();
            speedIncrementButton.onClick.AddListener(() => IncrementStat(StatType.Speed, 4));
        }

        if (speedDecrementButton != null)
        {
            speedDecrementButton.onClick.RemoveAllListeners();
            speedDecrementButton.onClick.AddListener(() => DecrementStat(StatType.Speed, 4));
        }

        if (luckIncrementButton != null)
        {
            luckIncrementButton.onClick.RemoveAllListeners();
            luckIncrementButton.onClick.AddListener(() => IncrementStat(StatType.Luck, 5));
        }

        if (luckDecrementButton != null)
        {
            luckDecrementButton.onClick.RemoveAllListeners();
            luckDecrementButton.onClick.AddListener(() => DecrementStat(StatType.Luck, 5));
        }

        RefreshStatButtons();
    }

    private void IncrementStat(StatType type, int index)
    {
        var profile = null as PlayerProfile;

        if (ProfileManager.Instance != null)
            profile = ProfileManager.Instance.profile;

        if (profile == null || profile.statPoints <= 0) return;

        if (PlayerStats.Instance != null)
            PlayerStats.Instance.Modify(type, 1);

        profile.statPoints--;
        pendingStatIncreases[index]++;
        RefreshStatButtons();
        RefreshStatPointsText();
        SaveSystem.SaveGame();
    }

    private void DecrementStat(StatType type, int index)
    {
        if (pendingStatIncreases[index] <= 0) return;

        if (PlayerStats.Instance != null)
            PlayerStats.Instance.Modify(type, -1);

        if (ProfileManager.Instance != null)
            ProfileManager.Instance.profile.statPoints++;

        pendingStatIncreases[index]--;
        RefreshStatButtons();
        RefreshStatPointsText();
        SaveSystem.SaveGame();
    }

    private void RefreshStatButtons()
    {
        int availablePoints = 0;

        if (ProfileManager.Instance != null)
            availablePoints = ProfileManager.Instance.profile?.statPoints ?? 0;

        bool canIncrement = availablePoints > 0;
        SetIncrementButton(strengthIncrementButton, canIncrement);
        SetIncrementButton(intelligenceIncrementButton, canIncrement);
        SetIncrementButton(charismaIncrementButton, canIncrement);
        SetIncrementButton(defenseIncrementButton, canIncrement);
        SetIncrementButton(speedIncrementButton, canIncrement);
        SetIncrementButton(luckIncrementButton, canIncrement);
        SetButtonInteractable(strengthDecrementButton, pendingStatIncreases[0] > 0);
        SetButtonInteractable(intelligenceDecrementButton, pendingStatIncreases[1] > 0);
        SetButtonInteractable(charismaDecrementButton, pendingStatIncreases[2] > 0);
        SetButtonInteractable(defenseDecrementButton, pendingStatIncreases[3] > 0);
        SetButtonInteractable(speedDecrementButton, pendingStatIncreases[4] > 0);
        SetButtonInteractable(luckDecrementButton, pendingStatIncreases[5] > 0);
    }

    private void SetIncrementButton(Button btn, bool canIncrement)
    {
        if (btn == null) return;
        btn.interactable = canIncrement;
        if (!btn.TryGetComponent<Image>(out var img)) return;

        img.sprite = canIncrement
            ? (incrementButtonAvailable != null ? incrementButtonAvailable : incrementButtonDefault)
            : incrementButtonDefault;
    }

    private static void SetButtonInteractable(Button btn, bool state)
    {
        if (btn != null) btn.interactable = state;
    }

    private void OnEquipmentManagerReady()
    {
        EquipmentManager.Instance.OnEquipmentChanged -= RefreshEquipmentSlots;
        EquipmentManager.Instance.OnEquipmentChanged += RefreshEquipmentSlots;
        RefreshEquipmentSlots();
        EquipmentManager.OnReady -= OnEquipmentManagerReady;
    }

    public void RefreshEquipmentSlots()
    {
        if (EquipmentManager.Instance == null) return;

        var slots = new[]
        {
            EquipmentSlot.Weapon,
            EquipmentSlot.Armor,
            EquipmentSlot.Helmet,
            EquipmentSlot.Accessory,
            EquipmentSlot.Shield,
            EquipmentSlot.Boots
        };

        for (int i = 0; i < 6; i++)
            SetEquipmentSlot(i, EquipmentManager.Instance.GetEquipped(slots[i]));
    }

    public void SetEquipmentSlot(int slotIndex, EquipmentData equipment)
    {
        Image borderImage = GetEquipmentSlotImage(slotIndex);
        Image iconImage = GetEquipmentIconImage(slotIndex);
        if (borderImage == null) return;
        borderImage.color = Color.white;

        borderImage.sprite = equipment != null
            ? GetRaritySprite(equipment.equipmentRarity)
            : emptyBorder;

        if (iconImage != null)
        {
            iconImage.sprite = equipment != null ? equipment.icon : null;
            iconImage.enabled = equipment != null;
        }

        if (!borderImage.TryGetComponent<Button>(out var btn))
        {
            btn = borderImage.gameObject.AddComponent<Button>();
            btn.transition = Selectable.Transition.None;
        }

        btn.onClick.RemoveAllListeners();

        if (equipment != null)
        {
            EquipmentData captured = equipment;

            btn.onClick.AddListener(() =>
            {
                if (EquipmentItemPanel.Instance != null)
                {
                    EquipmentItemPanel.Instance.panel.SetActive(true);
                    EquipmentItemPanel.Instance.ShowItemPanel(captured);
                }
            });
        }
    }

    private Image GetEquipmentSlotImage(int index) => index switch
    {
        0 => equipmentSlot1,
        1 => equipmentSlot2,
        2 => equipmentSlot3,
        3 => equipmentSlot4,
        4 => equipmentSlot5,
        5 => equipmentSlot6,
        _ => null
    };

    private Image GetEquipmentIconImage(int index) => index switch
    {
        0 => equipmentIcon1,
        1 => equipmentIcon2,
        2 => equipmentIcon3,
        3 => equipmentIcon4,
        4 => equipmentIcon5,
        5 => equipmentIcon6,
        _ => null
    };

    private Sprite GetRaritySprite(EquipmentRarity rarity) => rarity switch
    {
        EquipmentRarity.Common => commonBorder,
        EquipmentRarity.Rare => rareBorder,
        EquipmentRarity.Epic => epicBorder,
        EquipmentRarity.Legendary => legendaryBorder,
        EquipmentRarity.Godly => godlyBorder,
        _ => emptyBorder
    };

    public void RefreshProfile(PlayerProfile profile = null)
    {
        profile ??= ProfileManager.Instance != null ? ProfileManager.Instance.profile : null;
        if (profile == null) return;
        playerNameText.text = profile.playerName;
        levelText.text = $"Level {profile.level}";
        currencyText.text = $"{profile.currency} Gold";
        expBar.maxValue = Mathf.Max(1, profile.experienceToNextLevel);
        expBar.value = Mathf.Clamp(profile.experience, 0, profile.experienceToNextLevel);
        expText.text = $"{profile.experience} / {profile.experienceToNextLevel} XP";

        if (profileIcon != null && iconDatabase != null)
        {
            Sprite icon = iconDatabase.GetIconSprite(profile.profileIconID);

            if (icon != null)
                profileIcon.sprite = icon;
        }

        RefreshStatPointsText();
        RefreshStatButtons();
    }

    private void RefreshStatPointsText()
    {
        if (statPointsText == null) return;
        int pts = 0;

        if (ProfileManager.Instance != null)
            pts = ProfileManager.Instance.profile?.statPoints ?? 0;

        statPointsText.text = pts > 0 ? $"Stat Points: {pts}" : "Stat Points: 0";
        statPointsText.color = pts > 0 ? Color.yellow : Color.white;
    }

    public void RefreshAll()
    {
        RefreshProfile();
        UpdateHealthBar();
        UpdateEnergyBar();
        RefreshAllStats();
        RefreshEquipmentSlots();
    }

    private void RefreshAllStats()
    {
        if (PlayerStats.Instance == null) return;
        strengthText.text = $"Strength: {PlayerStats.Instance.Get(StatType.Strength)}";
        intelligenceText.text = $"Intelligence: {PlayerStats.Instance.Get(StatType.Intelligence)}";
        charismaText.text = $"Charisma: {PlayerStats.Instance.Get(StatType.Charisma)}";
        defenseText.text = $"Defense: {PlayerStats.Instance.Get(StatType.Defense)}";
        speedText.text = $"Speed: {PlayerStats.Instance.Get(StatType.Speed)}";
        luckText.text = $"Luck: {PlayerStats.Instance.Get(StatType.Luck)}";
    }

    private void OnStatChanged(StatType type, int oldValue, int newValue)
    {
        int displayValue = PlayerStats.Instance != null ? PlayerStats.Instance.Get(type) : 0;

        switch (type)
        {
            case StatType.Strength: strengthText.text = $"Strength: {displayValue}"; break;
            case StatType.Intelligence: intelligenceText.text = $"Intelligence: {displayValue}"; break;
            case StatType.Charisma: charismaText.text = $"Charisma: {displayValue}"; break;
            case StatType.Defense: defenseText.text = $"Defense: {displayValue}"; break;
            case StatType.Speed: speedText.text = $"Speed: {displayValue}"; break;
            case StatType.Luck: luckText.text = $"Luck: {displayValue}"; break;
        }

        if (type != StatType.Health && type != StatType.Energy)
        {
            if (_pulseCoroutines.TryGetValue(type, out Coroutine existing) && existing != null)
                StopCoroutine(existing);

            _pulseCoroutines[type] = StartCoroutine(PulseText(type, GetTextForStat(type)));
        }
    }

    private TextMeshProUGUI GetTextForStat(StatType type) => type switch
    {
        StatType.Strength => strengthText,
        StatType.Intelligence => intelligenceText,
        StatType.Charisma => charismaText,
        StatType.Defense => defenseText,
        StatType.Speed => speedText,
        StatType.Luck => luckText,
        _ => null
    };


    private void UpdateHealthBar()
    {
        if (PlayerStats.Instance == null) return;
        int currentHealth = PlayerStats.Instance.Get(StatType.Health);
        int maxHealth = PlayerStats.Instance.Get(StatType.MaxHealth);
        float percentage = PlayerStats.Instance.GetHealthPercentage();
        if (healthBar != null) { healthBar.maxValue = maxHealth; healthBar.value = currentHealth; }
        if (healthText != null) healthText.text = $"Health: {currentHealth} / {maxHealth}";

        if (healthFillImage != null)
        {
            if (percentage > 0.6f) healthFillImage.color = healthHighColor;
            else if (percentage > 0.3f) healthFillImage.color = healthMediumColor;
            else healthFillImage.color = healthLowColor;
        }
    }

    private void UpdateEnergyBar()
    {
        if (PlayerStats.Instance == null) return;
        int currentEnergy = PlayerStats.Instance.Get(StatType.Energy);
        int maxEnergy = PlayerStats.Instance.Get(StatType.MaxEnergy);
        if (energyBar != null) { energyBar.maxValue = maxEnergy; energyBar.value = currentEnergy; }
        if (energyText != null) energyText.text = $"Energy: {currentEnergy} / {maxEnergy}";
        if (energyFillImage != null) energyFillImage.color = energyColor;
    }

    private IEnumerator PulseText(StatType type, TextMeshProUGUI text)
    {
        if (text == null) yield break;

        if (!_originalTextScales.ContainsKey(type))
            _originalTextScales[type] = text.transform.localScale;

        Vector3 original = _originalTextScales[type];
        Vector3 target = original * 1.2f;
        float duration = 0.2f;
        float elapsed = 0f;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;
            text.transform.localScale = Vector3.Lerp(original, target, elapsed / duration);
            yield return null;
        }

        elapsed = 0f;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;
            text.transform.localScale = Vector3.Lerp(target, original, elapsed / duration);
            yield return null;
        }

        text.transform.localScale = original;
    }
}
