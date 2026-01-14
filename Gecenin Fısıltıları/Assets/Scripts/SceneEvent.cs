using UnityEngine;

public class SceneEvent : MonoBehaviour
{
    public static SceneEvent Instance { get; private set; }

    public GameObject bg1;
    public GameObject bg2;
    public GameObject char1;

    private void Awake()
    {
        // Singleton pattern
        if (Instance != null && Instance != this)
        {
            Destroy(gameObject);
            return;
        }

        Instance = this;
        DontDestroyOnLoad(gameObject); // remove this if you want it per-scene only
    }

    private void Start()
    {
        bg1.SetActive(true);
        bg2.SetActive(false);
        char1.SetActive(true);
    }

    private void Update()
    {
        if (bg2.activeInHierarchy)
        {
            char1.SetActive(false);
        }
    }

    public void Trigger()
    {
        bg1.SetActive(false);
        bg2.SetActive(true);
    }
}
