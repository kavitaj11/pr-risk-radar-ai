# PR Risk Radar for AI Apps

Official K11 Software Solutions product for explainable AI pull request risk governance in CI/CD.

[![Release](https://img.shields.io/github/v/release/K11-Software-Solutions/pr-risk-radar-ai)](https://github.com/K11-Software-Solutions/pr-risk-radar-ai/releases)
[![CI](https://img.shields.io/github/actions/workflow/status/K11-Software-Solutions/pr-risk-radar-ai/ci.yml?branch=main&label=ci)](https://github.com/K11-Software-Solutions/pr-risk-radar-ai/actions/workflows/ci.yml)
[![Marketplace](https://img.shields.io/badge/Marketplace-PR%20Risk%20Radar-blue)](https://github.com/marketplace/actions/pr-risk-radar)
[![License](https://img.shields.io/github/license/K11-Software-Solutions/pr-risk-radar-ai)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

A reusable, CI-friendly K11 Software Solutions component that scores pull request risk for AI systems and publishes explainable evidence.

## Install in 60 seconds

Copy and paste this workflow into `.github/workflows/pr-risk-radar.yml`:

```yaml
name: PR Risk Radar

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write
  issues: write
  checks: write

jobs:
  risk-radar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - id: radar
        uses: K11-Software-Solutions/pr-risk-radar-ai@v0
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          publish-to-github: "true"
          fail-on-block: "false"
```

For immutable pinning:

```yaml
uses: K11-Software-Solutions/pr-risk-radar-ai@v0.1.0
```

## Who this is for

- Engineering leaders introducing Responsible AI controls in CI/CD.
- AI platform teams needing reusable PR governance across repositories.
- QA and security teams requiring explainable release-risk evidence.

## Why this project

`PR Risk Radar` helps teams catch risky AI changes before release by combining deterministic rule detection, weighted scoring, policy-based actions, and audit artifacts.

## Core capabilities

- Webhook ingestion for GitHub pull request events.
- Deterministic detection across 8 AI risk classes.
- Weighted scoring with policy bands: `pass`, `warning`, `review_required`, `block`.
- Canonical PR comment upsert and check-run publishing.
- Versioned JSON audit artifact emission.
- Replay harness for demos and repeatable validation.
- Reusable GitHub Action integration for any repository.

## GitHub integration

Use this component directly as a GitHub Action in any repository:

```yaml
name: PR Risk Radar

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write
  issues: write
  checks: write

jobs:
  risk-radar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - id: radar
        uses: K11-Software-Solutions/pr-risk-radar-ai@v0
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          publish-to-github: "true"
          fail-on-block: "false"
```

For strict pinning, use the full release tag:

```yaml
uses: K11-Software-Solutions/pr-risk-radar-ai@v0.1.0
```

### Required permissions

| Permission | Access | Why |
|---|---|---|
| `contents` | `read` | Read repository and workflow context |
| `pull-requests` | `write` | Read PR metadata and post the risk comment on the pull request |
| `issues` | `write` | Upsert the canonical comment (PR comments use the issues API) |
| `checks` | `write` | Publish check-run status and summary |

### Action inputs

| Input | Required | Default | Description |
|---|---|---|---|
| `github-token` | Yes | - | GitHub token for API calls |
| `publish-to-github` | No | `true` | Publish PR comment and check run |
| `fail-on-block` | No | `false` | Fail workflow when decision is `block` |
| `artifact-dir` | No | `artifacts/pr-risk-radar` | Artifact output directory |
| `policy-path` | No | empty | Custom policy file path |
| `details-url-base` | No | empty | Base URL for check-run details link |
| `api-base` | No | `https://api.github.com` | GitHub API base URL |

Action outputs:

- `status`
- `score`
- `action`
- `band`
- `artifact-path`

## Quickstart

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python -m pr_risk_radar.replay --input docs/fixtures/high-risk-payload.json --output-dir artifacts/pr-risk-radar
python -m pr_risk_radar.replay --input docs/fixtures/low-risk-payload.json --output-dir artifacts/pr-risk-radar
```

Start the webhook service:

```bash
uvicorn pr_risk_radar.app:app --host 0.0.0.0 --port 9100 --reload
```

## Demo page and video

- HTML demo page: `docs/demo/index.html`
- Video script: `docs/demo/video-script.md`
- Video file location: `docs/demo/assets/pr-risk-radar-demo.mp4`

Open the page locally in your browser and record your walkthrough while following the script.

## Reusable package layout

- `pr_risk_radar/app.py`: webhook service
- `pr_risk_radar/rules.py`: deterministic rule engine
- `pr_risk_radar/scoring.py`: score + policy decision
- `pr_risk_radar/github_publish.py`: PR comment + check-run publisher
- `pr_risk_radar/artifact.py`: audit artifact serializer
- `pr_risk_radar/replay.py`: fixture replay command

## Marketing positioning

Ideal for:

- AI QA engineers building governance in CI
- Responsible AI leaders needing traceable release controls
- Platform teams creating reusable quality gates across repos

## Environment variables

- `PR_RISK_RADAR_POLICY_PATH`: override policy file path
- `PR_RISK_RADAR_ARTIFACT_DIR`: artifact output directory
- `PR_RISK_RADAR_PUBLISH_TO_GITHUB`: set `true` to publish comments/checks
- `GITHUB_TOKEN`: required when publish is enabled
- `GITHUB_WEBHOOK_SECRET`: enable webhook signature verification
- `PR_RISK_RADAR_DETAILS_URL_BASE`: optional check-run details URL base

## Related K11 tools

- [LLM Eval Drift Watcher](https://github.com/K11-Software-Solutions/llm-eval-drift-watcher): quality drift across releases
- [MCP Trust Scanner](https://github.com/K11-Software-Solutions/mcp-trust-scanner): security scoring for MCP server configs
- [Prompt Regression Studio](https://github.com/K11-Software-Solutions/prompt-regression-studio): replay prompt suites across models
- [RAI Policy-as-Code](https://github.com/K11-Software-Solutions/rai-policy-as-code): Responsible AI merge gates

See all five working together on one AI app in the [AI Assurance Demo](https://github.com/K11-Software-Solutions/ai-assurance-demo).

## Support

- Questions and bugs: [GitHub issues](https://github.com/K11-Software-Solutions/pr-risk-radar-ai/issues) · see [SUPPORT.md](SUPPORT.md)
- Security reports: [SECURITY.md](SECURITY.md)
- Commercial support and onboarding: K11 Software Solutions, [k11softwaresolutions.com](https://k11softwaresolutions.com)

Contributions are welcome: read [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).
Release history is in [CHANGELOG.md](CHANGELOG.md).

## License

Apache-2.0. Copyright 2026 K11 Software Solutions. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

---

**PR Risk Radar** is a product of [K11 Software Solutions](https://k11softwaresolutions.com).
