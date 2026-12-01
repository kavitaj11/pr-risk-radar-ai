from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx

from .app import _details_url, _extract_context
from .artifact import emit_artifact
from .github_publish import GitHubPublisher
from .observability import build_run_key, elapsed_ms, start_timer
from .render import render_pr_comment
from .scoring import evaluate_pull_request, run_metadata
from .security import redact_text

_SUPPORTED_ACTIONS = {"opened", "synchronize", "reopened"}


async def run_from_github_event(
    *,
    event_path: str,
    github_token: str,
    publish_to_github: bool,
    artifact_dir: str,
    details_url_base: str | None = None,
    api_base: str = "https://api.github.com",
) -> dict[str, Any]:
    started_at = start_timer()
    payload = json.loads(Path(event_path).read_text(encoding="utf-8"))

    if "pull_request" not in payload:
        return {"status": "ignored", "reason": "not_pull_request_event"}

    action = str(payload.get("action", "")).strip().lower()
    if action not in _SUPPORTED_ACTIONS:
        return {"status": "ignored", "reason": f"unsupported_action:{action}"}

    repository = str(payload.get("repository", {}).get("full_name", "")).strip()
    pr_number = int(payload.get("pull_request", {}).get("number", 0))
    head_sha = str(payload.get("pull_request", {}).get("head", {}).get("sha", "")).strip()
    run_key = build_run_key(repository, pr_number, head_sha)

    files = payload.get("files")
    if not files:
        files = await _fetch_pr_files(
            repository=repository,
            pr_number=pr_number,
            github_token=github_token,
            api_base=api_base,
        )

    enriched_payload = dict(payload)
    enriched_payload["files"] = files

    context = _extract_context(enriched_payload)
    evaluation = evaluate_pull_request(context)
    metadata = run_metadata()
    artifact_path = emit_artifact(
        repository=repository,
        pr_number=pr_number,
        context=context,
        evaluation=evaluation,
        run_meta=metadata,
        output_dir=artifact_dir,
    )

    publish_result: dict[str, Any] = {
        "enabled": publish_to_github,
        "comment_url": None,
        "check_run_url": None,
        "error": None,
    }

    if publish_to_github:
        if not github_token:
            publish_result["error"] = "GITHUB_TOKEN is required to publish comment/check-run"
        elif not head_sha:
            publish_result["error"] = "pull_request.head.sha is required for check run creation"
        else:
            try:
                publisher = GitHubPublisher(token=github_token, api_base=api_base)
                if details_url_base:
                    import os

                    os.environ["PR_RISK_RADAR_DETAILS_URL_BASE"] = details_url_base
                published = await publisher.publish(
                    repository=repository,
                    pr_number=pr_number,
                    head_sha=head_sha,
                    comment_body=render_pr_comment(evaluation),
                    action=evaluation.decision.action,
                    details_url=_details_url(pr_number) if details_url_base else None,
                )
                publish_result["comment_url"] = published.comment_url
                publish_result["check_run_url"] = published.check_run_url
            except Exception as exc:
                publish_result["error"] = redact_text(str(exc))

    latency_ms = round(elapsed_ms(started_at), 2)
    return {
        "status": "processed",
        "repository": repository,
        "pr_number": pr_number,
        "score": evaluation.score,
        "decision": evaluation.decision.model_dump(),
        "score_trace": evaluation.score_trace.model_dump(),
        "artifact": {"path": str(artifact_path)},
        "publish": publish_result,
        "metadata": {
            **metadata,
            "run_key": run_key,
            "latency_ms": latency_ms,
        },
    }


async def _fetch_pr_files(
    *,
    repository: str,
    pr_number: int,
    github_token: str,
    api_base: str,
) -> list[dict[str, Any]]:
    if not repository or not pr_number:
        return []

    owner, repo = repository.split("/", 1)
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"

    files: list[dict[str, Any]] = []
    page = 1
    async with httpx.AsyncClient(base_url=api_base, timeout=30.0) as client:
        while True:
            resp = await client.get(
                f"/repos/{owner}/{repo}/pulls/{pr_number}/files",
                headers=headers,
                params={"per_page": 100, "page": page},
            )
            resp.raise_for_status()
            batch = resp.json()
            if not batch:
                break

            for item in batch:
                files.append(
                    {
                        "filename": item.get("filename", ""),
                        "patch": item.get("patch", ""),
                    }
                )

            if len(batch) < 100:
                break
            page += 1

    return files
