import json
from pathlib import Path

import httpx
import pytest

from pr_risk_radar.github_integration import run_from_github_event


@pytest.mark.asyncio
async def test_run_from_github_event_ignored_non_pr(tmp_path):
    event_path = tmp_path / "event.json"
    event_path.write_text(json.dumps({"action": "opened"}), encoding="utf-8")

    result = await run_from_github_event(
        event_path=str(event_path),
        github_token="",
        publish_to_github=False,
        artifact_dir=str(tmp_path / "artifacts"),
    )

    assert result["status"] == "ignored"


@pytest.mark.asyncio
async def test_run_from_github_event_fetches_files_and_scores(tmp_path, monkeypatch):
    event_payload = {
        "action": "opened",
        "repository": {"full_name": "org/repo"},
        "pull_request": {
            "number": 5,
            "title": "Auth and model updates",
            "body": "Risky update",
            "changed_files": 2,
            "additions": 20,
            "deletions": 3,
            "head": {"sha": "abc123"},
        },
    }
    event_path = tmp_path / "event.json"
    event_path.write_text(json.dumps(event_payload), encoding="utf-8")

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/repos/org/repo/pulls/5/files":
            return httpx.Response(
                200,
                json=[
                    {
                        "filename": "pipeline/model_router.py",
                        "patch": '+ model = "gpt-5"',
                    },
                    {
                        "filename": "pipeline/auth_guard.py",
                        "patch": '+ token = "abc"',
                    },
                ],
            )
        return httpx.Response(404, json={"error": "unexpected route"})

    transport = httpx.MockTransport(handler)
    original_async_client = httpx.AsyncClient

    def patched_async_client(*args, **kwargs):
        kwargs["transport"] = transport
        return original_async_client(*args, **kwargs)

    import pr_risk_radar.github_integration as module

    monkeypatch.setattr(module.httpx, "AsyncClient", patched_async_client)

    result = await run_from_github_event(
        event_path=str(event_path),
        github_token="ghs_test",
        publish_to_github=False,
        artifact_dir=str(tmp_path / "artifacts"),
    )

    assert result["status"] == "processed"
    assert result["pr_number"] == 5
    assert 0.0 <= result["score"] <= 1.0
    assert Path(result["artifact"]["path"]).exists()
    assert result["publish"]["enabled"] is False
