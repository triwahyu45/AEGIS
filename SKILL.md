---
name: aegis
description: Testing, Application Security & DevOps CI/CD playbook covering pytest/vitest/Playwright E2E, GitHub Actions CI, gitleaks CLI secret scanning, SAST (bandit/semgrep), Docker hardening, and supply-chain lockfiles. Use when designing test suites, hardening security, auditing dependencies, or building CI/CD pipelines. Do NOT use for workspace cleanliness/handoffs (use pilot) or APK/BLE reverse engineering (use xray).
license: MIT
compatibility: Cross-platform (Python 3.10+, Node.js, Git, GitHub Actions, Docker, gitleaks CLI)
---

# AEGIS — Testing, Security & DevOps CI/CD

Dedicated engineering reliability and security flagship (kept separate from always-on `pilot` to preserve lean session token overhead).

---

## Routing Matrix

| Domain | Reference / Script | Key Coverage |
| :--- | :--- | :--- |
| **Automated Testing & CI/CD** | [`references/testing-and-ci.md`](references/testing-and-ci.md) | `pytest`, `vitest`, Playwright E2E, GitHub Actions matrix workflows, `gitleaks` CLI, lockfile pinning, & Docker non-root multi-stage builds |
| **AppSec, SAST & Supply-Chain Audit** | [`references/security-and-audit.md`](references/security-and-audit.md) | OWASP Top 10 checks, `bandit`/`semgrep` SAST, SkillSpector pre-install gate, prompt-injection defense, & zero-secret hygiene |
| **Zero-Dependency Static Sanity Scanner** | [`scripts/security_check.py`](scripts/security_check.py) | Fast stdlib check for hardcoded secrets, `shell=True`, `eval`/`exec`, and unpinned actions (`--self-test`) |

---

## Mandatory Self-Audit Gate

Before declaring any test suite, security audit, or CI/CD pipeline complete:
1. Run the actual test suite (`pytest` / `vitest` / `scripts/security_check.py`) and confirm exit code `0` with real pass counts.
2. Run `gitleaks detect --source . --no-banner --redact` (or `pilot/scripts/sync_skills.py --skillspector`) to confirm zero leaked secrets or high-severity security findings.
