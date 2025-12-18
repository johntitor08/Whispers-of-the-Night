using UnityEngine;

public class SceneEvent : MonoBehaviour
{
    public GameObject bg1;
    public GameObject bg2;
    public GameObject d1;
    public LineRenderer circle;
    public float radius = 2f;
    public int segments = 10;
    public float drawSpeed = 2f;
    private float drawProgress = 0f;
    private bool isHovering = false;

    void Start()
    {
        bg1.SetActive(true);
        bg2.SetActive(false);
        d1.SetActive(true);
        radius = GetColliderRadius(d1);
        circle.startWidth = 0.05f;
        circle.endWidth = 0.05f;
        Color c = new Color(1f, 1f, 1f, 0.4f);
        circle.startColor = c;
        circle.endColor = c;
        circle.positionCount = segments + 1;
        circle.gameObject.SetActive(false);
    }

    void Update()
    {
        Vector3 mouseWorldPos = Camera.main.ScreenToWorldPoint(Input.mousePosition);
        Vector2 mouse2D = new Vector2(mouseWorldPos.x, mouseWorldPos.y);
        RaycastHit2D hit = Physics2D.Raycast(mouse2D, Vector2.zero);
        bool hoveringNow = (hit.collider != null && hit.collider.gameObject == d1);

        if (hoveringNow)
        {
            if (!isHovering)
            {
                drawProgress = 0f;
                circle.gameObject.SetActive(true);
            }

            isHovering = true;
            drawProgress += Time.deltaTime * drawSpeed;
            drawProgress = Mathf.Clamp01(drawProgress);
            DrawAnimatedCircle(d1.transform.position, drawProgress);

            if (Input.GetMouseButtonDown(0))
            {
                bg1.SetActive(false);
                bg2.SetActive(true);
                d1.SetActive(false);
                circle.gameObject.SetActive(false);
            }
        }
        else
        {
            isHovering = false;
            circle.gameObject.SetActive(false);
        }
    }

    void DrawAnimatedCircle(Vector3 center, float progress)
    {
        int pointsToDraw = Mathf.FloorToInt(segments * progress);
        float step = 360f / segments;
        Vector3 lastPos = center;

        for (int i = 0; i <= pointsToDraw; i++)
        {
            float angle = Mathf.Deg2Rad * (step * i);
            float x = center.x + Mathf.Cos(angle) * radius;
            float y = center.y + Mathf.Sin(angle) * radius;
            Vector3 pos = new Vector3(x, y, 0);
            circle.SetPosition(i, pos);
            lastPos = pos;
        }

        for (int i = pointsToDraw + 1; i <= segments; i++)
        {
            circle.SetPosition(i, lastPos);
        }
    }

    float GetColliderRadius(GameObject obj)
    {
        Collider2D col = obj.GetComponent<Collider2D>();
        if (col == null) return 0.5f;
        if (col is BoxCollider2D box)
            return Mathf.Max(box.size.x, box.size.y) * 0.5f;
        if (col is CircleCollider2D circle)
            return circle.radius;
        if (col is PolygonCollider2D poly)
            return Mathf.Max(poly.bounds.extents.x, poly.bounds.extents.y);
        return 0.5f;
    }
}
