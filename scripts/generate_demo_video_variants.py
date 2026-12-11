import cv2
import numpy as np
from pathlib import Path


W, H = 1920, 1080
FPS = 30
SCREEN_W = 1180
SCREEN_H = 520

SCENES = [
    {
        "title": "1) PR Risk Radar for AI Apps",
        "subtitle": "Reusable GitHub integration for responsible AI pull request governance",
        "caption": "This is PR Risk Radar, a reusable GitHub Action for responsible AI PR governance.",
        "duration": 8,
        "screen": "scene-1-repo-home.png",
    },
    {
        "title": "2) Install in 60 seconds",
        "subtitle": "Add uses: K11-Software-Solutions/pr-risk-radar-ai@v0 in your PR workflow",
        "caption": "Integration is one step, pinned to a stable version tag for safe adoption.",
        "duration": 10,
        "screen": "scene-2-readme-integration.png",
    },
    {
        "title": "3) Live on GitHub Marketplace",
        "subtitle": "Discover and install PR Risk Radar directly from the Actions Marketplace",
        "caption": "The action is live on GitHub Marketplace for faster team adoption.",
        "duration": 10,
        "screen": "scene-3-marketplace-action.png",
    },
    {
        "title": "4) Explainable evidence",
        "subtitle": "Top triggered risk factors and score trace are rendered automatically",
        "caption": "The integration explains why it flagged risk with traceable evidence.",
        "duration": 10,
        "screen": "scene-4-action-yml.png",
    },
    {
        "title": "5) Audit artifact",
        "subtitle": "Versioned JSON artifacts support compliance and release reviews",
        "caption": "Versioned JSON artifacts are generated for audit and governance workflows.",
        "duration": 10,
        "screen": "scene-5-audit-artifact.png",
    },
    {
        "title": "6) Policy-driven gate",
        "subtitle": "Actions: pass, warning, review_required, block",
        "caption": "Policy decisions are deterministic: pass, warning, review required, or block.",
        "duration": 10,
        "screen": "scene-6-integration-workflow.png",
    },
    {
        "title": "7) Get started today",
        "subtitle": "Star the repo and adopt @v0 or pin @v0.1.0",
        "caption": "Adopt in minutes and follow releases for new policy packs and integrations.",
        "duration": 8,
        "screen": "scene-7-readme-top.png",
    },
]

SOCIAL_DURATIONS = [6, 7, 7, 7, 7, 7, 4]  # 45 seconds total


def open_video_writer(output_path: Path, width: int, height: int) -> cv2.VideoWriter:
    ext = output_path.suffix.lower()
    candidates = ["mp4v"]
    if ext == ".webm":
        candidates = ["VP80"]

    for code in candidates:
        writer = cv2.VideoWriter(str(output_path), cv2.VideoWriter_fourcc(*code), FPS, (width, height))
        if writer.isOpened():
            return writer
        writer.release()

    raise SystemExit(f"Could not open video writer for {output_path} with codecs {candidates}")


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


def load_scene_screens() -> dict[str, np.ndarray]:
    screens_dir = Path("docs/demo/assets/screens")
    loaded: dict[str, np.ndarray] = {}
    for scene in SCENES:
        name = scene.get("screen")
        if not name:
            continue
        path = screens_dir / str(name)
        if not path.exists():
            continue
        image = cv2.imread(str(path))
        if image is None:
            continue
        loaded[str(name)] = image
    return loaded


def draw_screen_card(frame: np.ndarray, image: np.ndarray) -> None:
    card_x1, card_y1 = 180, 240
    card_x2, card_y2 = card_x1 + SCREEN_W, card_y1 + SCREEN_H

    cv2.rectangle(frame, (card_x1 - 20, card_y1 - 20), (card_x2 + 20, card_y2 + 20), (245, 248, 252), thickness=-1)
    cv2.rectangle(frame, (card_x1 - 20, card_y1 - 20), (card_x2 + 20, card_y2 + 20), (165, 175, 188), thickness=2)

    h, w = image.shape[:2]
    scale = min(SCREEN_W / w, SCREEN_H / h)
    nw, nh = int(w * scale), int(h * scale)
    resized = cv2.resize(image, (nw, nh), interpolation=cv2.INTER_AREA)

    x = card_x1 + (SCREEN_W - nw) // 2
    y = card_y1 + (SCREEN_H - nh) // 2
    frame[y:y + nh, x:x + nw] = resized

    cv2.rectangle(frame, (card_x1, card_y1), (card_x2, card_y2), (25, 35, 45), thickness=2)


def render_video(output_path: Path, durations: list[int], with_captions: bool) -> None:
    out_w, out_h = W, H
    if output_path.suffix.lower() == ".webm":
        out_w, out_h = 1280, 720

    writer = open_video_writer(output_path, out_w, out_h)

    title_font = cv2.FONT_HERSHEY_DUPLEX
    body_font = cv2.FONT_HERSHEY_SIMPLEX
    screens = load_scene_screens()

    for idx, scene in enumerate(SCENES, start=1):
        seconds = durations[idx - 1]
        total = int(seconds * FPS)
        for i in range(total):
            frame = np.zeros((H, W, 3), dtype=np.uint8)
            draw_gradient(frame)

            screen_name = scene.get("screen")
            if screen_name and str(screen_name) in screens:
                draw_screen_card(frame, screens[str(screen_name)])
            else:
                cv2.rectangle(frame, (120, 140), (W - 120, H - 250), (245, 248, 252), thickness=-1)
                cv2.rectangle(frame, (120, 140), (W - 120, H - 250), (180, 190, 200), thickness=2)

            bar_w = int((W - 300) * (i / max(total - 1, 1)))
            cv2.rectangle(frame, (150, H - 220), (150 + bar_w, H - 185), (10, 170, 190), thickness=-1)
            cv2.rectangle(frame, (150, H - 220), (W - 150, H - 185), (190, 200, 210), thickness=2)

            cv2.putText(frame, f"Scene {idx}/{len(SCENES)}", (160, 130), body_font, 1.0, (235, 240, 245), 2, cv2.LINE_AA)
            cv2.putText(frame, scene["title"], (160, 200), title_font, 1.2, (235, 240, 245), 3, cv2.LINE_AA)
            cv2.putText(frame, scene["subtitle"], (160, 238), body_font, 0.9, (220, 228, 235), 2, cv2.LINE_AA)

            cv2.putText(frame, "K11-Software-Solutions/pr-risk-radar-ai", (160, H - 130), body_font, 0.9, (65, 85, 105), 2, cv2.LINE_AA)
            cv2.putText(frame, "Responsible AI CI/CD integration", (W - 720, H - 130), body_font, 0.9, (65, 85, 105), 2, cv2.LINE_AA)

            if with_captions:
                cv2.rectangle(frame, (80, H - 110), (W - 80, H - 40), (15, 20, 25), thickness=-1)
                cv2.rectangle(frame, (80, H - 110), (W - 80, H - 40), (70, 80, 90), thickness=1)
                lines = wrap_text(scene["caption"]) 
                for line_idx, line in enumerate(lines):
                    y = H - 82 + (line_idx * 28)
                    cv2.putText(frame, line, (105, y), body_font, 0.8, (235, 240, 245), 2, cv2.LINE_AA)

            if out_w != W or out_h != H:
                frame = cv2.resize(frame, (out_w, out_h), interpolation=cv2.INTER_AREA)
            writer.write(frame)

    writer.release()


def main() -> None:
    out_dir = Path("docs/demo/assets")
    out_dir.mkdir(parents=True, exist_ok=True)

    original_mp4 = out_dir / "pr-risk-radar-demo.mp4"
    captioned_mp4 = out_dir / "pr-risk-radar-demo-captioned.mp4"
    social_mp4 = out_dir / "pr-risk-radar-demo-social-45s.mp4"

    original_webm = out_dir / "pr-risk-radar-demo.webm"
    captioned_webm = out_dir / "pr-risk-radar-demo-captioned.webm"
    social_webm = out_dir / "pr-risk-radar-demo-social-45s.webm"

    # Original full-length variant with real screenshots and no burned captions
    render_video(original_mp4, [s["duration"] for s in SCENES], with_captions=False)
    render_video(original_webm, [s["duration"] for s in SCENES], with_captions=False)

    # Captioned full-length variant
    render_video(captioned_mp4, [s["duration"] for s in SCENES], with_captions=True)
    render_video(captioned_webm, [s["duration"] for s in SCENES], with_captions=True)

    # Short social cut with captions
    render_video(social_mp4, SOCIAL_DURATIONS, with_captions=True)
    render_video(social_webm, SOCIAL_DURATIONS, with_captions=True)

    print(str(original_mp4))
    print(str(captioned_mp4))
    print(str(social_mp4))
    print(str(original_webm))
    print(str(captioned_webm))
    print(str(social_webm))


if __name__ == "__main__":
    main()
