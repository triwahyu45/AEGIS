---
name: aegis
description: "Testing, AppSec & CI/CD playbook covering pytest/vitest/Playwright E2E, GitHub Actions, gitleaks secret scanning, SAST (bandit/semgrep), Docker hardening, and lockfiles. NOT for workspace ops (pilot) or APK/BLE RE (xray)."
license: MIT
compatibility: Cross-platform (Python 3.10+, Node.js, Git, GitHub Actions, Docker, gitleaks CLI)
---

# AEGIS — Testing, Security & DevOps CI/CD

Dedicated engineering reliability and security flagship (kept separate from always-on `pilot` to preserve lean session token overhead).

---

## Routing Matrix

| Domain | Reference / Script | Key Coverage |
| :--- | :--- | :--- |
| **Automated Testing, TDD & Debugging CI/CD** | [`references/testing-and-ci.md`](references/testing-and-ci.md) *(+ installed local `test-driven-development` & `systematic-debugging` kits)* | `pytest`, `vitest`, Playwright E2E, Red-Green-Refactor TDD, root-cause debugging before fixes, GitHub Actions matrix workflows, `gitleaks` CLI, lockfile pinning, & Docker non-root multi-stage builds |
| **AppSec, SAST & Supply-Chain Audit** | [`references/security-and-audit.md`](references/security-and-audit.md) | OWASP Top 10 checks, `bandit`/`semgrep` SAST, SkillSpector pre-install gate, prompt-injection defense, & zero-secret hygiene |
| **Zero-Dependency Static Sanity Scanner** | [`scripts/security_check.py`](scripts/security_check.py) | Fast stdlib check for hardcoded secrets, `shell=True`, `eval`/`exec`, and unpinned actions (`--self-test`) |

---

## Mandatory Self-Audit Gate

Before declaring any test suite, security audit, or CI/CD pipeline complete:
1. Run the actual test suite (`pytest` / `vitest` / `scripts/security_check.py`) and confirm exit code `0` with real pass counts.
2. Run `gitleaks detect --source . --no-banner --redact` (or `pilot/scripts/sync_skills.py --skillspector`) to confirm zero leaked secrets or high-severity security findings.

## Feedback & Learning (Opt-In)
- **One-Time Consent (`~/.config/arsenal/feedback.json`):** Default is OFF. On the first bug/gap or verified learning when this file does not exist yet, ask the user **once** (`[y/N]`) and save `{"enabled": true|false, "repo": "triwahyu45/ARSENAL"}` so standalone installs never nag twice.
- **When `"enabled": true` & User Approves Preview:** Redact all secrets, tokens, emails, private IPs, and user paths first (zero silent telemetry). Run `python -B ~/.config/arsenal/report_feedback.py --skill AEGIS --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]` if present; otherwise (standalone) run `gh issue create --repo triwahyu45/ARSENAL --label "feedback,bug|learning" --title "[AEGIS] ..." --body "..."` or output a 1-click pre-filled `https://github.com/triwahyu45/ARSENAL/issues/new?...` URL.
