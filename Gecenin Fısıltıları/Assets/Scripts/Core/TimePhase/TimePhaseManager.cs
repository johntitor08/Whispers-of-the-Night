using UnityEngine;

public class TimePhaseManager : MonoBehaviour
{
    public static TimePhaseManager Instance;

    public TimePhase currentPhase = TimePhase.Morning;
    public event System.Action<TimePhase> OnPhaseChanged;

    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            DontDestroyOnLoad(gameObject);
        }
        else Destroy(gameObject);
    }

    // SaveSystem LoadGame zaten save.json'dan verileri okuyor.
    // TimePhase de SaveSystem içinde set ediliyor, burada sadece event tetikliyoruz.
    void Start()
    {
        OnPhaseChanged?.Invoke(currentPhase);
    }

    public void SetPhase(TimePhase newPhase)
    {
        if (currentPhase == newPhase) return;

        currentPhase = newPhase;
        OnPhaseChanged?.Invoke(currentPhase);
        SaveSystem.SaveGame();
    }

    public void NextPhase()
    {
        currentPhase = currentPhase switch
        {
            TimePhase.Morning => TimePhase.Noon,
            TimePhase.Noon => TimePhase.Evening,
            TimePhase.Evening => TimePhase.Night,
            TimePhase.Night => TimePhase.Morning,
            _ => TimePhase.Morning
        };

        OnPhaseChanged?.Invoke(currentPhase);
        SaveSystem.SaveGame();
    }
}
