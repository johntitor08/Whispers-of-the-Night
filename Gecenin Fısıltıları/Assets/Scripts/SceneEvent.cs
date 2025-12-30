using UnityEngine;
using UnityEngine.U2D;

[RequireComponent(typeof(Collider2D))]
public class SceneEvent : MonoBehaviour
{
    public GameObject bg1;
    public GameObject bg2;
    public Collider2D col;
    public LineRenderer outline;
    public SpriteShapeRenderer hoverEffect;
    [Range(0f, 1f)] public float hoverMaxAlpha = 0.6f;
    public float hoverFadeSpeed = 6f;

    public float drawSpeed = 2f;

    private float progress = 0f;
    private bool hovering = false;
    private Vector2[] points;

    void Start()
    {
        ExtractPoints();

        bg1.SetActive(true);
        bg2.SetActive(false);

        outline.positionCount = points.Length + 1;
        outline.startWidth = 0.04f;
        outline.endWidth = 0.04f;
        outline.useWorldSpace = true;

        outline.gameObject.SetActive(false);
        hoverEffect.color = new Color(hoverEffect.color.r, hoverEffect.color.g, hoverEffect.color.b, 0);
    }

    void Update()
    {
        Vector3 mouse = Camera.main.ScreenToWorldPoint(Input.mousePosition);
        Vector2 mouse2D = new(mouse.x, mouse.y);

        RaycastHit2D hit = Physics2D.Raycast(mouse2D, Vector2.zero);
        bool isHover = hit.collider != null && hit.collider == col;

        FadeHoverEffect(isHover ? 1f : 0f);

        if (!isHover)
        {
            hovering = false;
            outline.gameObject.SetActive(false);
            return;
        }

        if (!hovering)
        {
            hovering = true;
            progress = 0f;
            PrepareLine();
            outline.gameObject.SetActive(true);
        }

        progress = Mathf.MoveTowards(progress, 1f, Time.deltaTime * drawSpeed);
        DrawOutline(progress);

        if (Input.GetMouseButtonDown(0))
        {
            bg1.SetActive(false);
            bg2.SetActive(true);
            gameObject.SetActive(false);
        }
    }

    void PrepareLine()
    {
        outline.positionCount = points.Length + 1;

        Vector3 start = col.transform.TransformPoint(points[0]);
        for (int i = 0; i <= points.Length; i++)
            outline.SetPosition(i, start);
    }

    void FadeHoverEffect(float target)
    {
        Color baseColor = hoverEffect.color;

        float a = Mathf.MoveTowards(baseColor.a, target * 0.4f, Time.deltaTime * 6f);
        baseColor.a = a;
        hoverEffect.color = baseColor;

        Color lineColor = baseColor;
        lineColor.a = Mathf.Max(a, 0.15f);
        outline.startColor = lineColor;
        outline.endColor = lineColor;
    }

    void ExtractPoints()
    {
        if (col is PolygonCollider2D poly)
            points = poly.points;
        else if (col is BoxCollider2D box)
        {
            Vector2 s = box.size * 0.5f;
            points = new Vector2[]
            {
                new(-s.x,-s.y), new(-s.x,s.y),
                new(s.x,s.y), new(s.x,-s.y)
            };
        }
    }

    void DrawOutline(float t)
    {
        outline.startColor = hoverEffect.color;
        outline.endColor = hoverEffect.color;

        int count = Mathf.FloorToInt(points.Length * t);

        for (int i = 0; i <= count; i++)
        {
            Vector2 local = points[i % points.Length];
            Vector3 world = col.transform.TransformPoint(local);
            outline.SetPosition(i, world);
        }

        if (count >= points.Length - 1)
            outline.SetPosition(points.Length, outline.GetPosition(0));
    }
}
