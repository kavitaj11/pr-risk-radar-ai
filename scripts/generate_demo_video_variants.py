import cv2
import numpy as np
from pathlib import Path


W, H = 1920, 1080
FPS = 30

SCENES = [
    {
        "title": "PR Risk Radar for AI Apps",
        "subtitle": "Reusable GitHub integration for responsible AI pull request governance",
        "caption": "This is PR Risk Radar, a reusable GitHub Action for responsible AI PR governance.",
        "duration": 8,
    },
    {
        "title": "1) Install in 60 seconds",
        "subtitle": "Add uses: kavitaj11/pr-risk-radar-ai@v0 in your PR workflow",
        "caption": "Integration is one step, pinned to a stable version tag for safe adoption.",
        "duration": 10,
    },
    {
        "title": "2) Risk decision output",
        "subtitle": "Score + band + action posted to PR comment and check run",
        "caption": "Each run produces a score, risk band, and policy action for the PR.",
        "duration": 10,
    },
    {
        "title": "3) Explainable evidence",
        "subtitle": "Top triggered risk factors and score trace are rendered automatically",
        "caption": "The integration explains why it flagged risk with traceable evidence.",
        "duration": 10,
    },
    {
        "title": "4) Audit artifact",
        "subtitle": "Versioned JSON artifacts support compliance and release reviews",
        "caption": "Versioned JSON artifacts are generated for audit and governance workflows.",
        "duration": 10,
    },
    {
        "title": "5) Policy-driven gate",
        "subtitle": "Actions: pass, warning, review_required, block",
        "caption": "Policy decisions are deterministic: pass, warning, review required, or block.",
        "duration": 10,
    },
    {
        "title": "Get started today",
        "subtitle": "Star the repo and adopt @v0 or pin @v0.1.0",
        "caption": "Adopt in minutes and follow releases for new policy packs and integrations.",
        "duration": 8,
    },
]

SOCIAL_DURATIONS = [6, 7, 7, 7, 7, 7, 4]  # 45 seconds total


def draw_gradient(frame: np.ndarray) -> None:
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    x = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    r = (18 + 20 * x + 10 * y).astype(np.uint8)
    g = (28 + 80 * y).astype(np.uint8)
    b = (42 + 90 * (1 - x)).astype(np.uint8)
    frame[..., 2] = r
    frame[..., 1] = g
    frame[..., 0] = b


def wrap_text(text: str, max_chars: int = 78) -> list[str]:
    words = text.split()
    lines = []
    current = []
    length = 0
    for word in words:
        needed = len(word) + (1 if current else 0)
        if length + needed <= max_chars:
            current.append(word)
            length += needed
        else:
            lines.append(" ".join(current))
            current = [word]
            length = len(word)
    if current:
        lines.append(" ".join(current))
    return lines[:2]


def render_video(output_path: Path, durations: list[int], with_captions: bool) -> None:
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(str(output_path), fourcc, FPS, (W, H))
    if not writer.isOpened():
        raise SystemExit(f"Could not open video writer for {output_path}")

    title_font = cv2.FONT_HERSHEY_DUPLEX
    body_font = cv2.FONT_HERSHEY_SIMPLEX

    for idx, scene in enumerate(SCENES, start=1):
        seconds = durations[idx - 1]
        total = int(seconds * FPS)
        for i in range(total):
            frame = np.zeros((H, W, 3), dtype=np.uint8)
            draw_gradient(frame)

            cv2.rectangle(frame, (120, 140), (W - 120, H - 250), (245, 248, 252), thickness=-1)
            cv2.rectangle(frame, (120, 140), (W - 120, H - 250), (180, 190, 200), thickness=2)

            bar_w = int((W - 300) * (i / max(total - 1, 1)))
            cv2.rectangle(frame, (150, H - 220), (150 + bar_w, H - 185), (10, 170, 190), thickness=-1)
            cv2.rectangle(frame, (150, H - 220), (W - 150, H - 185), (190, 200, 210), thickness=2)

            cv2.putText(frame, f"Scene {idx}/{len(SCENES)}", (160, 220), body_font, 1.0, (35, 55, 75), 2, cv2.LINE_AA)
            cv2.putText(frame, scene["title"], (160, 350), title_font, 1.5, (20, 35, 55), 3, cv2.LINE_AA)
            cv2.putText(frame, scene["subtitle"], (160, 430), body_font, 1.05, (55, 75, 95), 2, cv2.LINE_AA)

            cv2.putText(frame, "kavitaj11/pr-risk-radar-ai", (160, H - 130), body_font, 0.9, (65, 85, 105), 2, cv2.LINE_AA)
            cv2.putText(frame, "Responsible AI CI/CD integration", (W - 720, H - 130), body_font, 0.9, (65, 85, 105), 2, cv2.LINE_AA)

            if with_captions:
                cv2.rectangle(frame, (80, H - 110), (W - 80, H - 40), (15, 20, 25), thickness=-1)
                cv2.rectangle(frame, (80, H - 110), (W - 80, H - 40), (70, 80, 90), thickness=1)
                lines = wrap_text(scene["caption"]) 
                for line_idx, line in enumerate(lines):
                    y = H - 82 + (line_idx * 28)
                    cv2.putText(frame, line, (105, y), body_font, 0.8, (235, 240, 245), 2, cv2.LINE_AA)

            writer.write(frame)

    writer.release()


def main() -> None:
    out_dir = Path("docs/demo/assets")
    out_dir.mkdir(parents=True, exist_ok=True)

    captioned = out_dir / "pr-risk-radar-demo-captioned.mp4"
    social = out_dir / "pr-risk-radar-demo-social-45s.mp4"

    # Captioned full-length variant
    render_video(captioned, [s["duration"] for s in SCENES], with_captions=True)

    # Short social cut with captions
    render_video(social, SOCIAL_DURATIONS, with_captions=True)

    print(str(captioned))
    print(str(social))


if __name__ == "__main__":
    main()
