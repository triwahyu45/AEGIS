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

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

