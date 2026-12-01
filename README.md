# PR Risk Radar for AI Apps

A reusable, CI-friendly component that scores pull request risk for AI systems and publishes explainable evidence.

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
  pull-requests: read
  issues: write
  checks: write

jobs:
  risk-radar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - id: radar
        uses: kavitaj11/pr-risk-radar-ai@v0
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          publish-to-github: "true"
          fail-on-block: "false"
```

For strict pinning, use the full release tag:

```yaml
uses: kavitaj11/pr-risk-radar-ai@v0.1.0
```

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

## License

Apache-2.0
