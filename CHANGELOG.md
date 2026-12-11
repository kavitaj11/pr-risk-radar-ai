# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

- Docs: the Action needs `pull-requests: write` to post its comment on a pull request. With only
  `read` the comment and check run were skipped with a 403 error.

## [0.2.2] - 2026-12-10

- Fix: the Action could not find its default scoring policy when run in another repository
  (`policy file not found: docs/v1-scoring-policy.yaml`). The default is now resolved from the Action's
  own folder.
- CI runs the Action's entry point from outside the repository on every push.

## [0.2.1] - 2026-12-10

- Fix: the Action failed on start with `ImportError: attempted relative import with no known parent
  package`. The entry point now runs as a module.
- Company product files: security policy, support, contributing guide, code of conduct, NOTICE,
  issue and pull request templates, CODEOWNERS, Dependabot and a release workflow.

## [0.2.0] - 2026-12-01

- GitHub Marketplace listing, demo page and demo videos.
- Audit artifact and check-run details link.

## [0.1.0] - 2026-12-01

- First release: deterministic AI risk rules, weighted scoring, policy decisions, PR comment and check run, audit artifact.
