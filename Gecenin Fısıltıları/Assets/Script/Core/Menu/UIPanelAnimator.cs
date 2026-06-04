using System.Collections;
using UnityEngine;

/// <summary>
/// Reusable open/close animation for a UI panel. Add it to a panel root GameObject
/// (it pulls in a CanvasGroup automatically). The panel fades + slightly scales in
/// whenever it is enabled via SetActive(true), so existing toggle code gets smooth
/// opens for free. Call <see cref="PlayClose"/> to animate out before deactivating.
///
/// Uses UNSCALED time, so it still animates while the game is paused (Time.timeScale == 0).
/// </summary>
[RequireComponent(typeof(CanvasGroup))]
[DisallowMultipleComponent]
public class UIPanelAnimator : MonoBehaviour
{
    [Tooltip("Animation duration in seconds (unscaled time).")]
    public float duration = 0.14f;

    [Tooltip("Animate a slight scale pop alongside the fade.")]
    public bool animateScale = true;

    [Tooltip("Starting scale for the open animation (1 = no scale).")]
    [Range(0.5f, 1f)] public float startScale = 0.94f;

    private CanvasGroup _cg;
    private RectTransform _rt;
    private Coroutine _routine;

    void Awake()
    {
        _cg = GetComponent<CanvasGroup>();
        _rt = transform as RectTransform;
    }

    void OnEnable()
    {
        // SetActive(true) -> play the open animation automatically.
        PlayOpen();
    }

    void OnDisable()
    {
        // Reset so the next enable starts clean even if we were deactivated mid-animation.
        _routine = null;

        if (_cg != null)
            _cg.alpha = 1f;

        if (_rt != null)
            _rt.localScale = Vector3.one;
    }

    public void PlayOpen()
    {
        if (_cg == null) _cg = GetComponent<CanvasGroup>();
        if (!gameObject.activeInHierarchy)
            return;

        StopRoutine();
        _cg.alpha = 0f; // avoid a one-frame flash at full opacity
        _routine = StartCoroutine(Animate(0f, 1f, true, null));
    }

    /// <summary>
    /// Animate out, then invoke <paramref name="onComplete"/> (e.g. to SetActive(false)).
    /// If the object is already inactive, the callback fires immediately.
    /// </summary>
    public void PlayClose(System.Action onComplete)
    {
        if (_cg == null) _cg = GetComponent<CanvasGroup>();

        if (!gameObject.activeInHierarchy)
        {
            onComplete?.Invoke();
            return;
        }

        StopRoutine();
        _routine = StartCoroutine(Animate(_cg.alpha, 0f, false, onComplete));
    }

    IEnumerator Animate(float from, float to, bool opening, System.Action onComplete)
    {
        if (_rt == null) _rt = transform as RectTransform;

        // Block clicks while animating; restore interactable state at the end.
        _cg.blocksRaycasts = true;
        _cg.interactable = false;

        float t = 0f;
        float dur = Mathf.Max(0.0001f, duration);

        while (t < dur)
        {
            t += Time.unscaledDeltaTime;
            float k = Mathf.Clamp01(t / dur);
            // easeOutQuad opening, easeInQuad closing
            float eased = opening ? 1f - (1f - k) * (1f - k) : k * k;

            _cg.alpha = Mathf.Lerp(from, to, eased);

            if (animateScale && _rt != null)
            {
                float s = opening ? Mathf.Lerp(startScale, 1f, eased) : Mathf.Lerp(1f, startScale, eased);
                _rt.localScale = new Vector3(s, s, 1f);
            }

            yield return null;
        }

        _cg.alpha = to;

        if (animateScale && _rt != null)
            _rt.localScale = Vector3.one;

        _cg.interactable = opening;
        _cg.blocksRaycasts = opening;
        _routine = null;

        onComplete?.Invoke();
    }

    void StopRoutine()
    {
        if (_routine != null)
        {
            StopCoroutine(_routine);
            _routine = null;
        }
    }
}
