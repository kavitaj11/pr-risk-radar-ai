import cv2
import numpy as np
from pathlib import Path


out_path = Path("docs/demo/assets/pr-risk-radar-demo.mp4")
out_path.parent.mkdir(parents=True, exist_ok=True)

W, H = 1920, 1080
FPS = 30

scenes = [
    ("PR Risk Radar for AI Apps", "Reusable GitHub integration for responsible AI pull request governance", 8),
    ("1) Install in 60 seconds", "Add uses: K11-Software-Solutions/pr-risk-radar-ai@v0 in your PR workflow", 10),
    ("2) Risk decision output", "Score + band + action posted to PR comment and check run", 10),
    ("3) Explainable evidence", "Top triggered risk factors and score trace are rendered automatically", 10),
    ("4) Audit artifact", "Versioned JSON artifacts support compliance and release reviews", 10),
    ("5) Policy-driven gate", "Actions: pass, warning, review_required, block", 10),
    ("Get started today", "Star the repo and adopt @v0 or pin @v0.1.0", 8),
]


def draw_gradient(frame: np.ndarray) -> None:
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    x = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    r = (18 + 20 * x + 10 * y).astype(np.uint8)
    g = (28 + 80 * y).astype(np.uint8)
    b = (42 + 90 * (1 - x)).astype(np.uint8)
    frame[..., 2] = r
    frame[..., 1] = g
    frame[..., 0] = b


fourcc = cv2.VideoWriter_fourcc(*"mp4v")
writer = cv2.VideoWriter(str(out_path), fourcc, FPS, (W, H))

if not writer.isOpened():
    raise SystemExit("Could not open video writer for MP4 output")

font = cv2.FONT_HERSHEY_DUPLEX
small_font = cv2.FONT_HERSHEY_SIMPLEX

for idx, (title, subtitle, seconds) in enumerate(scenes, start=1):
    total = int(seconds * FPS)
    for i in range(total):
        frame = np.zeros((H, W, 3), dtype=np.uint8)
        draw_gradient(frame)

        cv2.rectangle(frame, (120, 180), (W - 120, H - 220), (245, 248, 252), thickness=-1)
        cv2.rectangle(frame, (120, 180), (W - 120, H - 220), (180, 190, 200), thickness=2)

        bar_w = int((W - 300) * (i / max(total - 1, 1)))
        cv2.rectangle(frame, (150, H - 190), (150 + bar_w, H - 160), (10, 170, 190), thickness=-1)
        cv2.rectangle(frame, (150, H - 190), (W - 150, H - 160), (190, 200, 210), thickness=2)

        cv2.putText(frame, f"Scene {idx}/{len(scenes)}", (160, 250), small_font, 1.0, (35, 55, 75), 2, cv2.LINE_AA)
        cv2.putText(frame, title, (160, 390), font, 1.5, (20, 35, 55), 3, cv2.LINE_AA)
        cv2.putText(frame, subtitle, (160, 470), small_font, 1.05, (55, 75, 95), 2, cv2.LINE_AA)

        cv2.putText(frame, "K11-Software-Solutions/pr-risk-radar-ai", (160, H - 110), small_font, 0.9, (65, 85, 105), 2, cv2.LINE_AA)
        cv2.putText(frame, "Responsible AI CI/CD integration", (W - 720, H - 110), small_font, 0.9, (65, 85, 105), 2, cv2.LINE_AA)

        writer.write(frame)

writer.release()
print(str(out_path))
