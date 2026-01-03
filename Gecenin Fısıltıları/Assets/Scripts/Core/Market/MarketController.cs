using UnityEngine;

public class MarketController : MonoBehaviour
{
    public GameObject marketOpenUI;
    public GameObject marketClosedUI;

    public TimePhase openPhase = TimePhase.Morning;
    public TimePhase closePhase = TimePhase.Evening;

    void Start()
    {
        TimePhaseManager.Instance.OnPhaseChanged += OnPhaseChanged;
        OnPhaseChanged(TimePhaseManager.Instance.currentPhase);
    }

    void OnPhaseChanged(TimePhase phase)
    {
        bool isOpen =
            phase == TimePhase.Morning ||
            phase == TimePhase.Noon;

        marketOpenUI.SetActive(isOpen);
        marketClosedUI.SetActive(!isOpen);
    }
}
