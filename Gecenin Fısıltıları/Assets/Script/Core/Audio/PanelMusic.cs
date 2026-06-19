using UnityEngine;

// Plays a track while this panel/object is active; restores the default track when it closes.
// Attach to a panel root (e.g. shop MarketPanel) and assign the music clip.
public class PanelMusic : MonoBehaviour
{
    public AudioClip music;

    void OnEnable()
    {
        if (GameAudioManager.Instance != null && music != null)
            GameAudioManager.Instance.PlayMusic(music);
    }

    void OnDisable()
    {
        var am = GameAudioManager.Instance;
        if (am != null && am.defaultMusic != null)
            am.PlayMusic(am.defaultMusic);
    }
}
