from __future__ import annotations

import asyncio
import json
import os
from typing import Any

from .github_integration import run_from_github_event


def _to_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _write_outputs(result: dict[str, Any]) -> None:
    out_path = os.getenv("GITHUB_OUTPUT", "")
    if not out_path:
        return

    lines = [
        f"status={result.get('status', '')}",
        f"score={result.get('score', '')}",
        f"action={result.get('decision', {}).get('action', '')}",
        f"band={result.get('decision', {}).get('band', '')}",
        f"artifact-path={result.get('artifact', {}).get('path', '')}",
    ]

    with open(out_path, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def _write_summary(result: dict[str, Any]) -> None:
    summary_path = os.getenv("GITHUB_STEP_SUMMARY", "")
    if not summary_path:
        return

    decision = result.get("decision", {})
    publish = result.get("publish", {})
    with open(summary_path, "a", encoding="utf-8") as fh:
        fh.write("## PR Risk Radar Result\n\n")
        fh.write(f"- Status: **{result.get('status', 'unknown')}**\n")
        fh.write(f"- Score: **{result.get('score', 'n/a')}**\n")
        fh.write(f"- Band: **{decision.get('band', 'n/a')}**\n")
        fh.write(f"- Action: **{decision.get('action', 'n/a')}**\n")
        fh.write(f"- Artifact: `{result.get('artifact', {}).get('path', '')}`\n")
        if publish.get("comment_url"):
            fh.write(f"- Comment: {publish.get('comment_url')}\n")
        if publish.get("check_run_url"):
            fh.write(f"- Check run: {publish.get('check_run_url')}\n")
        if publish.get("error"):
            fh.write(f"- Publish error: {publish.get('error')}\n")


def main() -> None:
    event_path = os.getenv("GITHUB_EVENT_PATH", "").strip()
    github_token = os.getenv("INPUT_GITHUB_TOKEN", "").strip()
    artifact_dir = os.getenv("INPUT_ARTIFACT_DIR", "artifacts/pr-risk-radar").strip()
    details_url_base = os.getenv("INPUT_DETAILS_URL_BASE", "").strip() or None
    api_base = os.getenv("INPUT_API_BASE", "https://api.github.com").strip()
    publish_to_github = _to_bool(os.getenv("INPUT_PUBLISH_TO_GITHUB", "true"))
    fail_on_block = _to_bool(os.getenv("INPUT_FAIL_ON_BLOCK", "false"))
    policy_path = os.getenv("INPUT_POLICY_PATH", "").strip()

    if not event_path:
        raise SystemExit("GITHUB_EVENT_PATH is required")

    if policy_path:
        os.environ["PR_RISK_RADAR_POLICY_PATH"] = policy_path

    result = asyncio.run(
        run_from_github_event(
            event_path=event_path,
            github_token=github_token,
            publish_to_github=publish_to_github,
            artifact_dir=artifact_dir,
            details_url_base=details_url_base,
            api_base=api_base,
        )
    )

    print(json.dumps(result, indent=2))
    _write_outputs(result)
    _write_summary(result)

    action = result.get("decision", {}).get("action")
    if fail_on_block and action == "block":
        raise SystemExit("PR Risk Radar returned block action")


if __name__ == "__main__":
    main()
