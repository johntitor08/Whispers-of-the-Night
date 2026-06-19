using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;

// Swaps the scene background to the time-of-day variant of the CURRENT location.
// Each PhaseSet is one location's 4 sprites. The component watches the background Image:
// if its current sprite belongs to a set, it keeps it on the sprite matching the current TimePhase.
// This composes cleanly with SceneEvent.SetBackground (location) without fighting it — when the
// background isn't one of the known variants (a location with no set), it does nothing.
public class PhaseBackground : MonoBehaviour
{
    [System.Serializable]
    public class PhaseSet
    {
        public string label;
        public Sprite morning;
        public Sprite noon;
        public Sprite evening;
        public Sprite night;

        public bool Contains(Sprite s) => s != null && (s == morning || s == noon || s == evening || s == night);

        public Sprite For(TimePhase p) => p switch
        {
            TimePhase.Morning => morning,
            TimePhase.Noon => noon,
            TimePhase.Evening => evening,
            TimePhase.Night => night,
            _ => noon
        };
    }

    [Tooltip("The scene background Image (BackgroundCanvas/bg).")]
    public Image background;
    public List<PhaseSet> sets = new();

    void Update()
    {
        if (background == null || background.sprite == null || TimePhaseManager.Instance == null)
            return;

        var cur = background.sprite;

        foreach (var set in sets)
        {
            if (!set.Contains(cur))
                continue;

            var want = set.For(TimePhaseManager.Instance.currentPhase);
            if (want != null && cur != want)
                background.sprite = want;

            return;
        }
    }
}
