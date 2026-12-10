# Agent integrations: OpenAI, Claude, and skill security

This project keeps upstream tools as separately maintained dependencies. It records canonical sources and uses local security checks before relying on downloaded skills. It does not bundle or silently execute third-party agent code.

## Official agent capability sources

| Source | Purpose | Adoption decision |
|---|---|---|
| [Anthropic Skills](https://github.com/anthropics/skills) | Official public Agent Skills examples for Claude | Reference and install only selected skills after review. Snapshot checked 2026-12-10: `c82f95bc9d46711013adb11f692bcd915f559ce0`. |
| [OpenAI Plugins](https://github.com/openai/plugins) | Current OpenAI plugin examples and extension patterns | Use as the current OpenAI ecosystem reference; verify each plugin's permissions and tools before connecting. |
| [OpenAI Skills](https://github.com/openai/skills) | Older Codex skill catalog | Upstream README marks this repository deprecated. Do not treat it as the current installation source. |
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Cross-agent skill format and conventions | Use the open specification to keep this project's skill portable. |

Skills improve task-specific instructions and workflows; they do not increase ChatGPT or Claude subscription quotas, API credits, rate limits, or model context windows. Those are account/provider entitlements.

## Security projects adopted in CI

| Project | License / status checked | Role |
|---|---|---|
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) and [Scorecard Action](https://github.com/ossf/scorecard-action) | Apache-2.0; active | Public supply-chain security posture assessment and signed results. |
| [zizmor](https://github.com/zizmorcore/zizmor) and [zizmor-action](https://github.com/zizmorcore/zizmor-action) | MIT; active | Static analysis of GitHub Actions workflows for unsafe permissions, injection, and credential handling. |
| [Gitleaks](https://github.com/gitleaks/gitleaks) / [Gitleaks Action](https://github.com/gitleaks/gitleaks-action) | CLI MIT; action has separate license terms; active v3 | Detect accidental secrets in repository history and new changes. Personal-account usage is documented by upstream as not requiring an organization license. |
| [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0; v2.13.9 release checked | Static security review of agent skills, including prompt injection and data-exfiltration patterns. CI runs without LLM analysis or provider API keys. |
| [GitHub CodeQL](https://github.com/github/codeql) | GitHub-maintained | Static analysis for Python and JavaScript/TypeScript code. |

## CI workflows

- `.github/workflows/security.yml`: Gitleaks, zizmor, and SkillSpector.
- `.github/workflows/scorecard.yml`: weekly and push-triggered OpenSSF assessment; publishes public Scorecard results and SARIF.
- `.github/workflows/codeql.yml`: CodeQL scans on pushes, pull requests, and weekly schedule.
- `.github/dependabot.yml`: weekly update proposals for Actions, npm, and pip dependencies.

Actions in security-critical workflows are pinned to full commit SHAs. Dependabot is configured to propose updates; a human should review each diff before merging.

## Local SkillSpector scan

Install the reviewed release in a disposable Python environment:

```bash
python -m pip install "skillspector==2.13.9"
skillspector scan .agents/skills/creative-production --no-llm --format markdown --output skill-report.md
```

Scan a downloaded upstream skill directory before installing it. Use `--fail-on-incomplete` in automation when partial inspection must fail the job. A clean static scan is not proof of safety; review the source and requested permissions.

## Credits and usage limits

No GitHub repository can legitimately grant extra credits to a ChatGPT or Claude account. ChatGPT plan limits, OpenAI API billing, Claude plan limits, and Anthropic API credits are controlled by their respective providers. Skills and plugins can improve workflow efficiency, reduce repeated prompting, and help route work to suitable tools, but they cannot bypass account quotas or billing.
