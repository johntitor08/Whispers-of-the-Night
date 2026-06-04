using System.Collections.Generic;
using UnityEngine;
using UnityEngine.EventSystems;

/// <summary>
/// Lightweight, decoupled coordinator for the gameplay HUD windows
/// (Inventory, Equipment, Quest, Market, ...). It operates purely on panel
/// root GameObjects assigned in the Inspector, so it references none of the
/// individual UI scripts' internals. If left unwired it does nothing and
/// existing behaviour is unchanged.
///
/// Responsibilities:
///   * ESC back-out  - GameMenuManager calls CloseOpenPanels() before pausing.
///   * Mutual exclusion - when one window opens, the others auto-close.
///   * Default focus - optionally selects a control on open for keyboard/gamepad nav.
/// </summary>
public class UIPanelManager : MonoBehaviour
{
    public static UIPanelManager Instance { get; private set; }

    [System.Serializable]
    public class PanelEntry
    {
        [Tooltip("Root GameObject of the window (e.g. InventoryUI.panel, EquipmentUI.equipmentPanel).")]
        public GameObject root;

        [Tooltip("Companion objects that open/close together with the root (e.g. Quest log + details panels).")]
        public GameObject[] companions;

        [Tooltip("Optional: control to focus when this panel opens (keyboard/gamepad navigation start point).")]
        public GameObject firstSelected;

        [System.NonSerialized] public bool wasActive;
        [System.NonSerialized] public UIPanelAnimator animator;
        [System.NonSerialized] public bool animatorResolved;
    }

    [Tooltip("All gameplay HUD windows that should be mutually exclusive and ESC-closable.")]
    public List<PanelEntry> panels = new();

    [Tooltip("When a panel opens, automatically close the others.")]
    public bool enforceMutualExclusion = true;

    void Awake()
    {
        if (Instance != null && Instance != this)
        {
            Destroy(this);
            return;
        }

        Instance = this;

        if (panels != null)
        {
            foreach (var entry in panels)
                if (entry != null && entry.root != null)
                    entry.wasActive = entry.root.activeSelf;
        }
    }

    void OnDestroy()
    {
        if (Instance == this)
            Instance = null;
    }

    void Update()
    {
        if (!enforceMutualExclusion || panels == null)
            return;

        // React to fresh opens (inactive -> active), regardless of which UI toggled the panel.
        for (int i = 0; i < panels.Count; i++)
        {
            var entry = panels[i];

            if (entry == null || entry.root == null)
                continue;

            bool isActive = entry.root.activeSelf;

            if (isActive && !entry.wasActive)
            {
                CloseOthers(entry);
                FocusEntry(entry);
            }

            entry.wasActive = isActive;
        }
    }

    /// <summary>Closes any open gameplay panels. Returns true if something was closed.</summary>
    public bool CloseOpenPanels()
    {
        if (panels == null)
            return false;

        bool closedAny = false;

        foreach (var entry in panels)
        {
            if (entry == null || entry.root == null)
                continue;

            if (entry.root.activeSelf)
            {
                SetEntryActive(entry, false);
                closedAny = true;
            }
        }

        return closedAny;
    }

    /// <summary>True if any registered panel is currently open.</summary>
    public bool AnyPanelOpen()
    {
        if (panels == null)
            return false;

        foreach (var entry in panels)
            if (entry != null && entry.root != null && entry.root.activeSelf)
                return true;

        return false;
    }

    void CloseOthers(PanelEntry keep)
    {
        foreach (var entry in panels)
        {
            if (entry == null || entry == keep || entry.root == null)
                continue;

            if (entry.root.activeSelf)
                SetEntryActive(entry, false);
        }
    }

    void SetEntryActive(PanelEntry entry, bool active)
    {
        if (active)
        {
            if (entry.root != null && !entry.root.activeSelf)
                entry.root.SetActive(true);

            SetCompanions(entry, true);
            entry.wasActive = true;
            return;
        }

        // Closing: animate out via UIPanelAnimator if present, then deactivate.
        var animator = ResolveAnimator(entry);

        if (animator != null && entry.root != null && entry.root.activeInHierarchy)
        {
            var root = entry.root;
            var captured = entry;
            animator.PlayClose(() =>
            {
                if (root != null)
                    root.SetActive(false);

                SetCompanions(captured, false);
            });
            // Leave entry.wasActive as-is; Update() flips it to false once the root
            // actually deactivates, avoiding a false "re-open" detection mid-animation.
            return;
        }

        if (entry.root != null && entry.root.activeSelf)
            entry.root.SetActive(false);

        SetCompanions(entry, false);
        entry.wasActive = false;
    }

    void SetCompanions(PanelEntry entry, bool active)
    {
        if (entry.companions == null)
            return;

        foreach (var companion in entry.companions)
            if (companion != null && companion.activeSelf != active)
                companion.SetActive(active);
    }

    UIPanelAnimator ResolveAnimator(PanelEntry entry)
    {
        if (!entry.animatorResolved)
        {
            if (entry.root != null)
                entry.animator = entry.root.GetComponent<UIPanelAnimator>();

            entry.animatorResolved = true;
        }

        return entry.animator;
    }

    void FocusEntry(PanelEntry entry)
    {
        if (entry.firstSelected == null || EventSystem.current == null)
            return;

        EventSystem.current.SetSelectedGameObject(null);
        EventSystem.current.SetSelectedGameObject(entry.firstSelected);
    }
}
