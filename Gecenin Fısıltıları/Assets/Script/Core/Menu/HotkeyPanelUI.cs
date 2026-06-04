using UnityEngine;

/// <summary>
/// Shared base for HUD windows toggled by a hotkey. Centralizes the pause-state
/// guard the panels all share, so each UI's Update only needs `if (PanelInputBlocked()) return;`.
/// Subclasses keep their own additional gates (e.g. gameStarted, SaveSystem.IsLoading)
/// and their own toggle logic.
/// </summary>
public abstract class HotkeyPanelUI : MonoBehaviour
{
    /// <summary>True when panel hotkeys should be ignored (the pause menu is open).</summary>
    protected static bool PanelInputBlocked()
    {
        return GameMenuManager.Instance != null && GameMenuManager.Instance.IsPaused();
    }
}
