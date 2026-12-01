from __future__ import annotations

import asyncio
from pathlib import Path

from playwright.async_api import async_playwright


OUT_DIR = Path("docs/demo/assets/screens")
OUT_DIR.mkdir(parents=True, exist_ok=True)


async def capture() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    local_demo = (repo_root / "docs" / "demo" / "index.html").resolve().as_uri()

    targets = [
        ("scene-1-repo-home.png", "https://github.com/kavitaj11/pr-risk-radar-ai"),
        ("scene-2-readme-integration.png", "https://github.com/kavitaj11/pr-risk-radar-ai#github-integration"),
        ("scene-3-release-page.png", "https://github.com/kavitaj11/pr-risk-radar-ai/releases/tag/v0.1.0"),
        ("scene-4-action-yml.png", "https://github.com/kavitaj11/pr-risk-radar-ai/blob/main/action.yml"),
        ("scene-5-demo-page.png", local_demo + "?video=captioned"),
        ("scene-6-integration-workflow.png", "https://github.com/kavitaj11/pr-risk-radar-ai/blob/main/.github/workflows/integration-example.yml"),
        ("scene-7-readme-top.png", "https://github.com/kavitaj11/pr-risk-radar-ai#pr-risk-radar-for-ai-apps"),
    ]

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1600, "height": 900})
        page = await context.new_page()

        for filename, url in targets:
            await page.goto(url, wait_until="domcontentloaded", timeout=90000)
            await page.wait_for_timeout(1200)
            await page.screenshot(path=str(OUT_DIR / filename), full_page=False)
            print(str(OUT_DIR / filename))

        await context.close()
        await browser.close()


if __name__ == "__main__":
    asyncio.run(capture())
