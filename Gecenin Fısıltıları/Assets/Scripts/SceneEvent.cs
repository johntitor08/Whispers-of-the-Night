using UnityEngine;

public class SceneEvent : MonoBehaviour
{
    public GameObject bg1;
    public GameObject bg2;

    public void Trigger()
    {
        bg1.SetActive(false);
        bg2.SetActive(true);
    }
}
