using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditor.Events;
using UnityEngine.SceneManagement;
using UnityEngine.Events;
using TMPro;

/// <summary>
/// Editor-only builders that generate the two minigame scenes (PuzzleGame,
/// DrawingApp), wire their components, and register them in Build Settings.
/// Run from Tools/Minigames menu.
/// </summary>
public static class MinigameSceneBuilder
{
    // ---------------- shared UI helpers ----------------
    static RectTransform NewRect(string name, Transform parent)
    {
        var go = new GameObject(name, typeof(RectTransform));
        go.transform.SetParent(parent, false);
        return go.GetComponent<RectTransform>();
    }

    static void SetRect(RectTransform rt, Vector2 aMin, Vector2 aMax, Vector2 pivot, Vector2 size, Vector2 pos)
    {
        rt.anchorMin = aMin; rt.anchorMax = aMax; rt.pivot = pivot;
        rt.sizeDelta = size; rt.anchoredPosition = pos;
    }

    static Image NewImage(string name, Transform parent, Color c)
    {
        var rt = NewRect(name, parent);
        var img = rt.gameObject.AddComponent<Image>();
        img.color = c;
        return img;
    }

    static TextMeshProUGUI NewText(string name, Transform parent, string txt, float size, TextAlignmentOptions align)
    {
        var rt = NewRect(name, parent);
        var t = rt.gameObject.AddComponent<TextMeshProUGUI>();
        t.text = txt; t.fontSize = size; t.alignment = align;
        t.color = new Color(0.96f, 0.90f, 0.78f);
        t.enableWordWrapping = false;
        return t;
    }

    static Button NewButton(string name, Transform parent, string label)
    {
        var rt = NewRect(name, parent);
        var img = rt.gameObject.AddComponent<Image>();
        img.color = new Color(0.36f, 0.25f, 0.15f, 1f);
        var b = rt.gameObject.AddComponent<Button>();
        var cb = b.colors; cb.highlightedColor = new Color(0.5f, 0.37f, 0.22f); b.colors = cb;
        var lt = NewText("Label", rt, label, 26, TextAlignmentOptions.Center);
        SetRect(lt.rectTransform, Vector2.zero, Vector2.one, new Vector2(.5f, .5f), Vector2.zero, Vector2.zero);
        return b;
    }

    static void SetRef(Component c, string field, Object value)
    {
        var so = new SerializedObject(c);
        var p = so.FindProperty(field);
        if (p == null) { Debug.LogError($"[MinigameSceneBuilder] missing field {field} on {c.GetType().Name}"); return; }
        p.objectReferenceValue = value;
        so.ApplyModifiedPropertiesWithoutUndo();
    }

    static void Wire(Button b, UnityAction action) =>
        UnityEventTools.AddPersistentListener(b.onClick, action);

    static Sprite LoadSprite(string path)
    {
        var s = AssetDatabase.LoadAssetAtPath<Sprite>(path);
        if (s != null) return s;
        foreach (var o in AssetDatabase.LoadAllAssetsAtPath(path))
            if (o is Sprite sp) return sp;
        return null;
    }

    static (Camera, GameObject) Boilerplate(Color bgColor)
    {
        var camGO = new GameObject("Main Camera") { tag = "MainCamera" };
        var cam = camGO.AddComponent<Camera>();
        cam.clearFlags = CameraClearFlags.SolidColor;
        cam.backgroundColor = bgColor;
        cam.orthographic = true;
        camGO.AddComponent<AudioListener>();

        var esGO = new GameObject("EventSystem");
        esGO.AddComponent<UnityEngine.EventSystems.EventSystem>();
        esGO.AddComponent<UnityEngine.InputSystem.UI.InputSystemUIInputModule>();

        var canvasGO = new GameObject("Canvas", typeof(RectTransform));
        var canvas = canvasGO.AddComponent<Canvas>();
        canvas.renderMode = RenderMode.ScreenSpaceOverlay;
        var scaler = canvasGO.AddComponent<CanvasScaler>();
        scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
        scaler.referenceResolution = new Vector2(1920, 1080);
        scaler.matchWidthOrHeight = 0.5f;
        canvasGO.AddComponent<GraphicRaycaster>();

        return (cam, canvasGO);
    }

    static void AddToBuildSettings(string scenePath)
    {
        var list = EditorBuildSettings.scenes.ToList();
        if (!list.Any(s => s.path == scenePath))
            list.Add(new EditorBuildSettingsScene(scenePath, true));
        EditorBuildSettings.scenes = list.ToArray();
    }

    // ---------------- PUZZLE ----------------
    [MenuItem("Tools/Minigames/Build Puzzle Scene")]
    public static void BuildPuzzleScene()
    {
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        var (_, canvasGO) = Boilerplate(new Color(0.08f, 0.06f, 0.05f));
        var canvas = canvasGO.transform;

        var bg = NewImage("BG", canvas, new Color(0.09f, 0.07f, 0.06f, 1f));
        SetRect(bg.rectTransform, Vector2.zero, Vector2.one, new Vector2(.5f, .5f), Vector2.zero, Vector2.zero);

        var title = NewText("Title", canvas, "JIGSAW PUZZLE", 46, TextAlignmentOptions.Center);
        title.color = new Color(0.86f, 0.70f, 0.32f); title.fontStyle = FontStyles.Bold;
        SetRect(title.rectTransform, new Vector2(.5f, 1f), new Vector2(.5f, 1f), new Vector2(.5f, 1f), new Vector2(800, 70), new Vector2(0, -30));

        var movesText = NewText("MovesText", canvas, "Moves: 0", 30, TextAlignmentOptions.Left);
        SetRect(movesText.rectTransform, new Vector2(0, 1), new Vector2(0, 1), new Vector2(0, 1), new Vector2(360, 50), new Vector2(40, -40));
        var timeText = NewText("TimeText", canvas, "Time: 00:00", 30, TextAlignmentOptions.Right);
        SetRect(timeText.rectTransform, new Vector2(1, 1), new Vector2(1, 1), new Vector2(1, 1), new Vector2(360, 50), new Vector2(-40, -40));

        var gameArea = NewImage("GameArea", canvas, new Color(0, 0, 0, 0.15f));
        SetRect(gameArea.rectTransform, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(1200, 900), new Vector2(0, 20));
        var container = NewRect("PuzzleContainer", gameArea.transform);
        SetRect(container, Vector2.zero, Vector2.one, new Vector2(.5f, .5f), Vector2.zero, Vector2.zero);

        var toolbar = NewRect("Toolbar", canvas);
        SetRect(toolbar, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(1200, 70), new Vector2(0, 30));
        var hlg = toolbar.gameObject.AddComponent<HorizontalLayoutGroup>();
        hlg.spacing = 14; hlg.childAlignment = TextAnchor.MiddleCenter;
        hlg.childForceExpandWidth = true; hlg.childForceExpandHeight = true;
        hlg.childControlWidth = true; hlg.childControlHeight = true;
        var easyBtn = NewButton("EasyBtn", toolbar, "Easy");
        var medBtn = NewButton("MediumBtn", toolbar, "Medium");
        var hardBtn = NewButton("HardBtn", toolbar, "Hard");
        var newImgBtn = NewButton("NewImageBtn", toolbar, "New Image");
        var backBtn = NewButton("BackBtn", toolbar, "Back to Town");

        var winPanel = NewImage("WinPanel", canvas, new Color(0, 0, 0, 0.78f));
        SetRect(winPanel.rectTransform, Vector2.zero, Vector2.one, new Vector2(.5f, .5f), Vector2.zero, Vector2.zero);
        var winBox = NewImage("Box", winPanel.transform, new Color(0.18f, 0.13f, 0.08f, 0.98f));
        SetRect(winBox.rectTransform, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(640, 460), Vector2.zero);
        var winTitle = NewText("WinTitle", winBox.transform, "Puzzle Complete!", 44, TextAlignmentOptions.Center);
        winTitle.color = new Color(0.86f, 0.70f, 0.32f); winTitle.fontStyle = FontStyles.Bold;
        SetRect(winTitle.rectTransform, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(600, 70), new Vector2(0, -30));
        var winMoves = NewText("WinMovesText", winBox.transform, "Moves: 0", 30, TextAlignmentOptions.Center);
        SetRect(winMoves.rectTransform, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(600, 50), new Vector2(0, -120));
        var winTime = NewText("WinTimeText", winBox.transform, "Time: 00:00", 30, TextAlignmentOptions.Center);
        SetRect(winTime.rectTransform, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(600, 50), new Vector2(0, -170));
        var rewardText = NewText("RewardText", winBox.transform, "+0 Gold", 36, TextAlignmentOptions.Center);
        rewardText.color = new Color(1f, 0.84f, 0.2f); rewardText.fontStyle = FontStyles.Bold;
        SetRect(rewardText.rectTransform, new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(.5f, 1), new Vector2(600, 60), new Vector2(0, -235));
        var replayBtn = NewButton("ReplayButton", winBox.transform, "Play Again");
        SetRect((RectTransform)replayBtn.transform, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(260, 64), new Vector2(-150, 40));
        var winBackBtn = NewButton("WinBackButton", winBox.transform, "Back to Town");
        SetRect((RectTransform)winBackBtn.transform, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(260, 64), new Vector2(150, 40));
        winPanel.gameObject.SetActive(false);

        // piece prefab
        if (!AssetDatabase.IsValidFolder("Assets/Script/Minigame/Puzzle Game/Prefabs"))
            AssetDatabase.CreateFolder("Assets/Script/Minigame/Puzzle Game", "Prefabs");
        var pieceGO = new GameObject("PuzzlePiece", typeof(RectTransform));
        pieceGO.AddComponent<Image>().raycastTarget = true;
        pieceGO.AddComponent<PuzzlePiece>();
        const string prefabPath = "Assets/Script/Minigame/Puzzle Game/Prefabs/PuzzlePiece.prefab";
        var piecePrefab = PrefabUtility.SaveAsPrefabAsset(pieceGO, prefabPath);
        Object.DestroyImmediate(pieceGO);

        // managers
        var managers = new GameObject("Managers");
        var puzzleManager = managers.AddComponent<PuzzleManager>();
        var gameUI = managers.AddComponent<GameUI>();
        var imageSelector = managers.AddComponent<PuzzleImageSelector>();
        var rewarder = managers.AddComponent<PuzzleRewarder>();
        var menu = managers.AddComponent<PuzzleMainMenu>();
        var exit = managers.AddComponent<MinigameExitButton>();
        var audioSrc = managers.AddComponent<AudioSource>(); audioSrc.playOnAwake = false;

        var spritePaths = new[]
        {
            "Assets/Sprite/Scene/Background/bg_okinawa_dream_00001_.png",
            "Assets/Sprite/Scene/Background/bg_sakura_park_night_00001_.png",
            "Assets/Sprite/Scene/Background/bg_apple_garden.png",
            "Assets/Sprite/Scene/Background/bg_village_square_00001_.png"
        };
        var sprites = spritePaths.Select(LoadSprite).Where(s => s != null).ToList();

        SetRef(puzzleManager, "piecePrefab", piecePrefab);
        SetRef(puzzleManager, "puzzleContainer", container);
        SetRef(puzzleManager, "gameUI", gameUI);
        SetRef(puzzleManager, "audioSource", audioSrc);
        SetRef(gameUI, "movesText", movesText);
        SetRef(gameUI, "timeText", timeText);
        SetRef(gameUI, "winPanel", winPanel.gameObject);
        SetRef(gameUI, "winMovesText", winMoves);
        SetRef(gameUI, "winTimeText", winTime);
        SetRef(gameUI, "imageSelector", imageSelector);
        SetRef(rewarder, "rewardText", rewardText);
        {
            var so = new SerializedObject(imageSelector);
            var pr = so.FindProperty("puzzleImages");
            pr.arraySize = sprites.Count;
            for (int i = 0; i < sprites.Count; i++)
                pr.GetArrayElementAtIndex(i).objectReferenceValue = sprites[i];
            so.FindProperty("randomizeOnStart").boolValue = true;
            so.ApplyModifiedPropertiesWithoutUndo();
        }

        Wire(easyBtn, menu.Easy);
        Wire(medBtn, menu.Medium);
        Wire(hardBtn, menu.Hard);
        Wire(newImgBtn, gameUI.Replay);
        Wire(backBtn, exit.ExitToGame);
        Wire(replayBtn, gameUI.Replay);
        Wire(winBackBtn, exit.ExitToGame);

        const string scenePath = "Assets/Scene/PuzzleGame.unity";
        EditorSceneManager.SaveScene(scene, scenePath);
        AddToBuildSettings(scenePath);
        AssetDatabase.SaveAssets();
        Debug.Log($"[MinigameSceneBuilder] Puzzle scene built with {sprites.Count} images at {scenePath}");
    }

    // ---------------- DRAWING ----------------
    static Button NewSwatch(Transform parent, Color c)
    {
        var rt = NewRect("Swatch", parent);
        var img = rt.gameObject.AddComponent<Image>();
        img.color = c;
        return rt.gameObject.AddComponent<Button>();
    }

    [MenuItem("Tools/Minigames/Build Drawing Scene")]
    public static void BuildDrawingScene()
    {
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        var (_, canvasGO) = Boilerplate(new Color(0.10f, 0.09f, 0.08f));
        var canvas = canvasGO.transform;

        var bg = NewImage("BG", canvas, new Color(0.12f, 0.10f, 0.09f, 1f));
        SetRect(bg.rectTransform, Vector2.zero, Vector2.one, new Vector2(.5f, .5f), Vector2.zero, Vector2.zero);

        var title = NewText("Title", canvas, "SKETCHBOOK", 40, TextAlignmentOptions.Center);
        title.color = new Color(0.86f, 0.70f, 0.32f); title.fontStyle = FontStyles.Bold;
        SetRect(title.rectTransform, new Vector2(.5f, 1f), new Vector2(.5f, 1f), new Vector2(.5f, 1f), new Vector2(700, 60), new Vector2(0, -24));

        // Drawing surface (RawImage + DrawingCanvas). Displayed area maps to the
        // internal canvas texture in DrawingCanvas.GetCanvasPos.
        var surfaceRT = NewRect("DrawingSurface", canvas);
        var raw = surfaceRT.gameObject.AddComponent<RawImage>();
        raw.color = Color.white; raw.raycastTarget = true;
        SetRect(surfaceRT, new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(1280, 720), new Vector2(0, 10));
        var drawingCanvas = surfaceRT.gameObject.AddComponent<DrawingCanvas>();

        // BrushSettings asset
        const string brushPath = "Assets/Script/Minigame/Drawing App/BrushSettings.asset";
        var brush = AssetDatabase.LoadAssetAtPath<BrushSettings>(brushPath);
        if (brush == null)
        {
            brush = ScriptableObject.CreateInstance<BrushSettings>();
            AssetDatabase.CreateAsset(brush, brushPath);
        }

        // Managers
        var managers = new GameObject("Managers");
        var layerMgr = managers.AddComponent<LayerManager>();
        layerMgr.canvasWidth = 1024; layerMgr.canvasHeight = 576;
        managers.AddComponent<UndoRedoManager>();
        managers.AddComponent<SaveManager>();
        managers.AddComponent<AudioManager>();   // Drawing App's own scene-scoped AudioManager
        var bootstrap = managers.AddComponent<DrawingAppBootstrap>();
        SetRef(bootstrap, "brushSettings", brush);
        var exit = managers.AddComponent<MinigameExitButton>();

        // Toolbar (left column of tool buttons)
        var toolbar = NewRect("Toolbar", canvas);
        SetRect(toolbar, new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(190, 560), new Vector2(20, 10));
        var vlg = toolbar.gameObject.AddComponent<VerticalLayoutGroup>();
        vlg.spacing = 10; vlg.childAlignment = TextAnchor.UpperCenter;
        vlg.childForceExpandWidth = true; vlg.childForceExpandHeight = false;
        vlg.childControlWidth = true; vlg.childControlHeight = true;
        var le = toolbar.gameObject.AddComponent<LayoutElement>();
        var brushBtn = NewButton("BrushBtn", toolbar, "Brush (B)");
        var eraserBtn = NewButton("EraserBtn", toolbar, "Eraser (E)");
        var fillBtn = NewButton("FillBtn", toolbar, "Fill (F)");
        var eyeBtn = NewButton("EyedropperBtn", toolbar, "Pick (I)");
        var undoBtn = NewButton("UndoBtn", toolbar, "Undo");
        var redoBtn = NewButton("RedoBtn", toolbar, "Redo");
        var clearBtn = NewButton("ClearBtn", toolbar, "Clear");
        var saveBtn = NewButton("SavePNGBtn", toolbar, "Save PNG");
        foreach (Transform child in toolbar)
        {
            var cle = child.gameObject.GetComponent<LayoutElement>() ?? child.gameObject.AddComponent<LayoutElement>();
            cle.preferredHeight = 56;
        }

        // Color palette (right column)
        var palette = NewRect("Palette", canvas);
        SetRect(palette, new Vector2(1, .5f), new Vector2(1, .5f), new Vector2(1, .5f), new Vector2(120, 560), new Vector2(-20, 10));
        var pvlg = palette.gameObject.AddComponent<VerticalLayoutGroup>();
        pvlg.spacing = 8; pvlg.childAlignment = TextAnchor.UpperCenter;
        pvlg.childForceExpandWidth = true; pvlg.childForceExpandHeight = false;
        pvlg.childControlWidth = true; pvlg.childControlHeight = true;
        var preview = NewImage("ColorPreview", palette, Color.black);
        var paletteColors = new[]
        {
            Color.black, Color.white, new Color(0.8f,0.1f,0.1f), new Color(0.1f,0.6f,0.2f),
            new Color(0.15f,0.35f,0.8f), new Color(0.95f,0.8f,0.2f), new Color(0.55f,0.35f,0.18f),
            new Color(0.6f,0.2f,0.7f)
        };
        var swatches = new List<Button>();
        foreach (var col in paletteColors) swatches.Add(NewSwatch(palette, col));
        foreach (Transform child in palette)
        {
            var cle = child.gameObject.GetComponent<LayoutElement>() ?? child.gameObject.AddComponent<LayoutElement>();
            cle.preferredHeight = child.name == "ColorPreview" ? 64 : 48;
        }

        // Back button (bottom-left under toolbar)
        var backBtn = NewButton("BackBtn", canvas, "Back to Town");
        SetRect((RectTransform)backBtn.transform, new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(.5f, 0), new Vector2(260, 60), new Vector2(0, 24));
        Wire(backBtn, exit.ExitToGame);

        // UIManager wires tool/palette buttons at runtime; we just hand it the refs.
        var uiManager = managers.AddComponent<UIManager>();
        var so = new SerializedObject(uiManager);
        void Set(string field, Object val) { var p = so.FindProperty(field); if (p != null) p.objectReferenceValue = val; }
        Set("brushBtn", brushBtn); Set("eraserBtn", eraserBtn); Set("fillBtn", fillBtn);
        Set("eyedropperBtn", eyeBtn); Set("undoBtn", undoBtn); Set("redoBtn", redoBtn);
        Set("clearBtn", clearBtn); Set("savePNGBtn", saveBtn); Set("colorPreview", preview);
        var palProp = so.FindProperty("paletteButtons");
        palProp.arraySize = swatches.Count;
        for (int i = 0; i < swatches.Count; i++) palProp.GetArrayElementAtIndex(i).objectReferenceValue = swatches[i];
        so.ApplyModifiedPropertiesWithoutUndo();

        const string scenePath = "Assets/Scene/DrawingApp.unity";
        EditorSceneManager.SaveScene(scene, scenePath);
        AddToBuildSettings(scenePath);
        AssetDatabase.SaveAssets();
        Debug.Log($"[MinigameSceneBuilder] Drawing scene built at {scenePath}");
    }

    // ---------------- GAMESCENE LAUNCH POINTS ----------------
    [MenuItem("Tools/Minigames/Wire GameScene Launchers")]
    public static void WireGameSceneLaunchers()
    {
        var scene = EditorSceneManager.GetActiveScene();
        if (scene.name != "GameScene")
        {
            scene = EditorSceneManager.OpenScene("Assets/Scene/GameScene.unity", OpenSceneMode.Single);
        }

        // 1) MinigameLauncher manager (DontDestroyOnLoad bridge).
        if (Object.FindFirstObjectByType<MinigameLauncher>() == null)
        {
            var launcherGO = new GameObject("MinigameLauncher");
            launcherGO.AddComponent<MinigameLauncher>();
        }

        // 2) Launch panel. Remove any previous build first so re-running is idempotent.
        var existing = GameObject.Find("MinigameLaunchCanvas");
        if (existing != null) Object.DestroyImmediate(existing);

        var canvasGO = new GameObject("MinigameLaunchCanvas", typeof(RectTransform));
        var canvas = canvasGO.AddComponent<Canvas>();
        canvas.renderMode = RenderMode.ScreenSpaceOverlay;
        canvas.sortingOrder = 30;
        var scaler = canvasGO.AddComponent<CanvasScaler>();
        scaler.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
        scaler.referenceResolution = new Vector2(1920, 1080);
        scaler.matchWidthOrHeight = 0.5f;
        canvasGO.AddComponent<GraphicRaycaster>();

        var panel = NewRect("DiversionsPanel", canvasGO.transform);
        SetRect(panel, new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(0, .5f), new Vector2(190, 240), new Vector2(16, -40));
        var vlg = panel.gameObject.AddComponent<VerticalLayoutGroup>();
        vlg.spacing = 12; vlg.childAlignment = TextAnchor.MiddleCenter;
        vlg.childForceExpandWidth = true; vlg.childForceExpandHeight = false;
        vlg.childControlWidth = true; vlg.childControlHeight = true;
        vlg.padding = new RectOffset(8, 8, 8, 8);

        var header = NewText("Header", panel, "Diversions", 22, TextAlignmentOptions.Center);
        header.color = new Color(0.86f, 0.70f, 0.32f); header.fontStyle = FontStyles.Bold;
        header.gameObject.AddComponent<LayoutElement>().preferredHeight = 30;

        MakeLaunchButton(panel, "Puzzle", 0);
        MakeLaunchButton(panel, "Sketch", 1);

        EditorSceneManager.MarkSceneDirty(scene);
        EditorSceneManager.SaveScene(scene);
        Debug.Log("[MinigameSceneBuilder] GameScene launchers wired (MinigameLauncher + MinigameLaunchCanvas).");
    }

    static void MakeLaunchButton(Transform parent, string label, int targetEnumIndex)
    {
        var btn = NewButton(label + "Launch", parent, label);
        btn.gameObject.AddComponent<LayoutElement>().preferredHeight = 70;
        btn.gameObject.AddComponent<ClickableIcon>();
        var launch = btn.gameObject.AddComponent<MinigameLaunchButton>();
        var so = new SerializedObject(launch);
        var p = so.FindProperty("target");
        if (p != null) p.enumValueIndex = targetEnumIndex;
        so.ApplyModifiedPropertiesWithoutUndo();
    }
}
