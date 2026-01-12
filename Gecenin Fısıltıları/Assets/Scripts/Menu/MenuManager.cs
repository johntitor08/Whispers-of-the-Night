using UnityEngine;
using UnityEngine.UI;
using UnityEngine.SceneManagement;
using System.Collections.Generic;
using System;

public class MenuManager : MonoBehaviour
{
    public static MenuManager Instance;

    [Header("Menus")]
    public GameObject mainMenu;
    public GameObject settingsMenu;
    public GameObject pauseMenu;
    public GameObject loadingScreen;

    [Header("Main Menu Buttons")]
    public Button newGameButton;
    public Button continueButton;
    public Button settingsButton;
    public Button quitButton;

    [Header("Pause Menu Buttons")]
    public Button resumeButton;
    public Button mainMenuButton;

    [Header("Loading Screen")]
    public Slider loadingBar;
    public TMPro.TextMeshProUGUI loadingText;

    [Header("Audio")]
    public AudioClip buttonClickSound;
    public AudioClip menuOpenSound;
    public AudioClip menuCloseSound;

    [Header("Settings")]
    public string gameSceneName = "GameScene";
    public bool pauseOnMenuOpen = true;
    public KeyCode pauseKey = KeyCode.Escape;

    private Stack<GameObject> menuStack = new();
    private GameObject currentMenu;
    private bool isPaused = false;

    // Events
    public static event Action<string> OnMenuOpened;
    //public static event Action<string> OnMenuClosed;
    public static event Action OnGameStarted;
    public static event Action OnGamePaused;
    public static event Action OnGameResumed;

    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            DontDestroyOnLoad(gameObject);
        }
        else
        {
            Destroy(gameObject);
            return;
        }
    }

    void Start()
    {
        SetupButtons();

        // Show main menu on start
        ShowMainMenu();

        // Hide loading screen
        if (loadingScreen != null)
            loadingScreen.SetActive(false);

        // Check if save exists for continue button
        UpdateContinueButton();
    }

    void Update()
    {
        // Pause menu toggle
        if (Input.GetKeyDown(pauseKey))
        {
            if (SceneManager.GetActiveScene().name == gameSceneName)
            {
                if (isPaused)
                    ResumeGame();
                else
                    PauseGame();
            }
        }
    }

    void SetupButtons()
    {
        // Main Menu Buttons
        if (newGameButton != null)
            newGameButton.onClick.AddListener(OnNewGameClicked);

        if (continueButton != null)
            continueButton.onClick.AddListener(OnContinueClicked);

        if (settingsButton != null)
            settingsButton.onClick.AddListener(OnSettingsClicked);

        if (quitButton != null)
            quitButton.onClick.AddListener(OnQuitClicked);

        // Pause Menu Buttons
        if (resumeButton != null)
            resumeButton.onClick.AddListener(ResumeGame);

        if (mainMenuButton != null)
            mainMenuButton.onClick.AddListener(ReturnToMainMenu);
    }

    public void ShowMainMenu()
    {
        HideAllMenus();
        ShowMenu(mainMenu, "MainMenu");
    }

    public void OnNewGameClicked()
    {
        PlayButtonSound();

        // Confirm dialog if save exists
        if (HasSaveFile())
        {
            ConfirmationDialog.Instance?.Show(
                "Start New Game?",
                "This will overwrite your current save. Continue?",
                () => StartNewGame(),
                null
            );
        }
        else
        {
            StartNewGame();
        }
    }

    void StartNewGame()
    {
        // Reset all game data
        if (SaveSystem.HasSaveFile())
        {
            SaveSystem.DeleteSave();
        }

        // Reset managers
        ResetGameManagers();

        // Load game scene
        OnGameStarted?.Invoke();
        LoadScene(gameSceneName);
    }

    public void OnContinueClicked()
    {
        PlayButtonSound();

        if (HasSaveFile())
        {
            LoadScene(gameSceneName, () => SaveSystem.LoadGame());
        }
        else
        {
            Debug.LogWarning("No save file found!");
        }
    }

    public void OnSettingsClicked()
    {
        PlayButtonSound();
        ShowMenu(settingsMenu, "SettingsMenu");
    }

    public void OnQuitClicked()
    {
        PlayButtonSound();

        ConfirmationDialog.Instance?.Show(
            "Quit Game?",
            "Are you sure you want to quit?",
            QuitGame,
            null
        );
    }

    public void PauseGame()
    {
        if (isPaused) return;

        isPaused = true;
        Time.timeScale = 0f;

        ShowMenu(pauseMenu, "PauseMenu");
        OnGamePaused?.Invoke();

        Debug.Log("Game Paused");
    }

    public void ResumeGame()
    {
        if (!isPaused) return;

        isPaused = false;
        Time.timeScale = 1f;

        HideMenu(pauseMenu);
        OnGameResumed?.Invoke();

        Debug.Log("Game Resumed");
    }

    public void ReturnToMainMenu()
    {
        PlayButtonSound();

        ConfirmationDialog.Instance?.Show(
            "Return to Main Menu?",
            "Unsaved progress will be lost. Continue?",
            () =>
            {
                isPaused = false;
                Time.timeScale = 1f;
                LoadScene("MainMenu");
            },
            null
        );
    }

    void ShowMenu(GameObject menu, string menuName)
    {
        if (menu == null) return;

        // Hide current menu
        if (currentMenu != null && currentMenu != menu)
        {
            menuStack.Push(currentMenu);
            currentMenu.SetActive(false);
        }

        // Show new menu
        menu.SetActive(true);
        currentMenu = menu;

        PlaySound(menuOpenSound);
        OnMenuOpened?.Invoke(menuName);

        Debug.Log($"Opened menu: {menuName}");
    }

    void HideMenu(GameObject menu)
    {
        if (menu == null) return;

        menu.SetActive(false);

        // Show previous menu if exists
        if (menuStack.Count > 0)
        {
            currentMenu = menuStack.Pop();
            currentMenu.SetActive(true);
        }
        else
        {
            currentMenu = null;
        }

        PlaySound(menuCloseSound);
    }

    void HideAllMenus()
    {
        if (mainMenu != null) mainMenu.SetActive(false);
        if (settingsMenu != null) settingsMenu.SetActive(false);
        if (pauseMenu != null) pauseMenu.SetActive(false);

        menuStack.Clear();
        currentMenu = null;
    }

    public void GoBack()
    {
        PlayButtonSound();

        if (menuStack.Count > 0)
        {
            HideMenu(currentMenu);
        }
        else
        {
            ShowMainMenu();
        }
    }

    public void LoadScene(string sceneName, Action onComplete = null)
    {
        StartCoroutine(LoadSceneAsync(sceneName, onComplete));
    }

    System.Collections.IEnumerator LoadSceneAsync(string sceneName, Action onComplete)
    {
        // Show loading screen
        if (loadingScreen != null)
            loadingScreen.SetActive(true);

        HideAllMenus();

        // Start loading
        AsyncOperation operation = SceneManager.LoadSceneAsync(sceneName);
        operation.allowSceneActivation = false;

        while (!operation.isDone)
        {
            float progress = Mathf.Clamp01(operation.progress / 0.9f);

            // Update loading UI
            if (loadingBar != null)
                loadingBar.value = progress;

            if (loadingText != null)
                loadingText.text = $"Loading... {Mathf.Round(progress * 100)}%";

            // Check if loading is complete
            if (operation.progress >= 0.9f)
            {
                // Wait for input or auto-continue
                yield return new WaitForSeconds(0.5f);
                operation.allowSceneActivation = true;
            }

            yield return null;
        }

        // Hide loading screen
        if (loadingScreen != null)
            loadingScreen.SetActive(false);

        // Callback
        onComplete?.Invoke();

        Debug.Log($"Loaded scene: {sceneName}");
    }

    void UpdateContinueButton()
    {
        if (continueButton != null)
        {
            continueButton.interactable = HasSaveFile();
        }
    }

    bool HasSaveFile()
    {
        return SaveSystem.HasSaveFile();
    }

    void ResetGameManagers()
    {
        // Reset all game managers to initial state
        if (PlayerStats.Instance != null)
            PlayerStats.Instance.ResetAllToBase();

        if (InventoryManager.Instance != null)
            InventoryManager.Instance.Clear();

        if (QuestManager.Instance != null)
        {
            // Clear quests (implementation depends on your QuestManager)
        }

        StoryFlags.flags.Clear();
    }

    void QuitGame()
    {
        Debug.Log("Quitting game...");

#if UNITY_EDITOR
        UnityEditor.EditorApplication.isPlaying = false;
#else
            Application.Quit();
#endif
    }

    void PlayButtonSound()
    {
        PlaySound(buttonClickSound);
    }

    void PlaySound(AudioClip clip)
    {
        if (clip != null && Camera.main != null)
        {
            AudioSource.PlayClipAtPoint(clip, Camera.main.transform.position, 0.5f);
        }
    }

    public bool IsPaused() => isPaused;
    public GameObject GetCurrentMenu() => currentMenu;
}
