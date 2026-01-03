using UnityEngine;

public class PhaseLockedObject : MonoBehaviour
{
    public TimePhase requiredPhase;

    void Start()
    {
        TimePhaseManager.Instance.OnPhaseChanged += Check;
        Check(TimePhaseManager.Instance.currentPhase);
    }

    void Check(TimePhase phase)
    {
        gameObject.SetActive(phase == requiredPhase);
    }
}
