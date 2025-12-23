using UnityEngine;
using UnityEngine.EventSystems;

public class UIHoverRegion : MonoBehaviour,
    IPointerEnterHandler,
    IPointerExitHandler
{
    public GameObject hoverEffect;

    void Start()
    {
        hoverEffect.SetActive(false);
    }

    public void OnPointerEnter(PointerEventData eventData)
    {
        hoverEffect.SetActive(true);
        hoverEffect.transform.localScale = Vector3.one * 1.1f;
    }

    public void OnPointerExit(PointerEventData eventData)
    {
        hoverEffect.SetActive(false);
        hoverEffect.transform.localScale = Vector3.one;
    }
}
