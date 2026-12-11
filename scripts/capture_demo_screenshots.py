from __future__ import annotations

import asyncio
from pathlib import Path

from playwright.async_api import async_playwright


OUT_DIR = Path("docs/demo/assets/screens")
OUT_DIR.mkdir(parents=True, exist_ok=True)


async def capture() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    local_demo = (repo_root / "docs" / "demo" / "index.html").resolve().as_uri()
    local_artifact = (repo_root / "docs" / "demo" / "assets" / "sample-audit-artifact.json").resolve().as_uri()

    targets = [
        ("scene-1-repo-home.png", "https://github.com/K11-Software-Solutions/pr-risk-radar-ai"),
        ("scene-2-readme-integration.png", "https://github.com/K11-Software-Solutions/pr-risk-radar-ai#github-integration"),
        ("scene-3-marketplace-action.png", "https://github.com/marketplace/actions/pr-risk-radar"),
        ("scene-4-action-yml.png", "https://github.com/K11-Software-Solutions/pr-risk-radar-ai/blob/main/action.yml"),
        ("scene-5-audit-artifact.png", local_artifact),
        ("scene-6-integration-workflow.png", "https://github.com/K11-Software-Solutions/pr-risk-radar-ai/blob/main/.github/workflows/integration-example.yml"),
        ("scene-7-readme-top.png", "https://github.com/K11-Software-Solutions/pr-risk-radar-ai#pr-risk-radar-for-ai-apps"),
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
