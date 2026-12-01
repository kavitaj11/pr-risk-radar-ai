.PHONY: install test replay-demo run

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/ -q --asyncio-mode=auto

replay-demo:
	python -m pr_risk_radar.replay --input docs/fixtures/high-risk-payload.json --output-dir artifacts/pr-risk-radar
	python -m pr_risk_radar.replay --input docs/fixtures/low-risk-payload.json --output-dir artifacts/pr-risk-radar

run:
	uvicorn pr_risk_radar.app:app --host 0.0.0.0 --port 9100 --reload
