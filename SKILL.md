---
name: aegis
description: "Testing, AppSec & CI/CD playbook covering pytest/vitest/Playwright E2E, GitHub Actions, gitleaks secret scanning, SAST (bandit/semgrep), Docker hardening, and lockfiles. Use when writing tests, auditing security, or setting up CI/CD gates. NOT for workspace ops (pilot) or APK/BLE RE (xray)."
license: MIT
compatibility: Cross-platform (Python 3.10+, Node.js, Git, GitHub Actions, Docker, gitleaks CLI)
---

# AEGIS — Testing, Security & DevOps CI/CD

Dedicated engineering reliability and security flagship (kept separate from always-on `pilot` to preserve lean session token overhead).

---

## Routing Matrix
- **Golden Starter**: [`templates/ci_security_gate.yml`](templates/ci_security_gate.yml) (GitHub Actions `gitleaks` secret scan + Python/Node test gate).

| Domain | Reference / Script | Key Coverage |
| :--- | :--- | :--- |
| **Automated Testing, TDD & Debugging CI/CD** | [`references/testing-and-ci.md`](references/testing-and-ci.md) *(+ installed local `test-driven-development` & `systematic-debugging` kits)* | `pytest`, `vitest`, Playwright E2E, Red-Green-Refactor TDD, root-cause debugging before fixes, GitHub Actions matrix workflows, `gitleaks` CLI, lockfile pinning, & Docker non-root multi-stage builds |
| **AppSec, SAST & Supply-Chain Audit** | [`references/security-and-audit.md`](references/security-and-audit.md) | OWASP Top 10 checks, `bandit`/`semgrep` SAST, SkillSpector pre-install gate, prompt-injection defense, zero-secret hygiene, & Cloudflare Free defensive bot/AI-scraper protection checklist |
| **Zero-Dependency Static Sanity Scanner** | [`scripts/security_check.py`](scripts/security_check.py) | Fast stdlib check for hardcoded secrets, `shell=True`, `eval`/`exec`, and unpinned actions (`--self-test`) |
| **API Load Testing (`Grafana k6`)** | [`templates/k6_api_load_test.js`](templates/k6_api_load_test.js), [`references/testing-and-ci.md`](references/testing-and-ci.md) §6 | `smoke`/`load`/`stress`/`spike` stages, CI fail thresholds (`rate<0.01`, `p(95)<200 ms`) for Laravel/Rust/Node/Python APIs |

---

## Quick Workflow

1. Identify risk surface and test contract (unit, E2E, SAST, or secret scan).
2. Repro bugs with a failing test first (Red-Green-Refactor) before patching code.
3. Run full test suite + `scripts/security_check.py` + `gitleaks` with zero suppressions.
4. Wire [`templates/ci_security_gate.yml`](templates/ci_security_gate.yml) into CI and report exact pass/fail counts.

## Top Pitfalls

- **Proxy passes:** Accepting "it compiles" or mocked checks instead of testing the live artifact.
- **Weakened contracts:** Silencing failures with `@ts-ignore`, `noqa`, or skipped assertions.
- **Unpinned CI actions / `shell=True`:** Always pin commit SHAs and avoid shell string interpolation.
- **Secret leaks in fixtures/logs:** Use env var placeholders (`${VAR}`), never literal tokens.

## Example Prompt → Output

- *Prompt:* "Audit this repo and add a CI security gate."
- *Output:* Findings report + `python -B scripts/security_check.py` exit `0` + `.github/workflows/ci_security_gate.yml` copied from template with `gitleaks` and tests green.

## Mandatory Self-Audit Gate

Before declaring any test suite, security audit, or CI/CD pipeline complete:
1. **Prove It Works (No Proxy Checks):** Verify against the real running artifact or live output — never rely on "it compiles", file timestamps, or self-reports; script deterministic checks when repeatable.
2. **Never Cheat a Pass (Contract-First):** Do **not** force green checks by weakening assertions/contracts, tightening preconditions to dodge edge cases, adding blind skips/mocks, or stripping checks via suppressions (`@ts-ignore`/`eslint-disable`/`noqa`). Call out every unverified external boundary (TCB assumption), clear stale caches after contract/schema edits, and run the **full clean verdict** (not just partial dev checks). *(See [`references/testing-and-ci.md`](references/testing-and-ci.md) §4.)*
3. Run the actual test suite (`pytest` / `vitest` / `scripts/security_check.py`) and confirm exit code `0` with real pass counts; check touched diffs for dead code or unjustified suppressions.
4. Run `gitleaks detect --source . --no-banner --redact` (or `pilot/scripts/sync_skills.py --skillspector`) to confirm zero leaked secrets or high-severity security findings. For long unattended runs, keep an append-only `decisions.tsv` (`ts`, `phase`, `decision`, `why`, `evidence`, `result`).

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. stack (`pytest / vitest / Playwright`), audit depth (`quick / full SAST+secrets`), and CI target) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: AEGIS` (or `Skill: AEGIS (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary/secret `.gitignore` (`node_modules/`, `.venv/`, coverage, `.env*`) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified test, audit, or CI/CD iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill AEGIS --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).