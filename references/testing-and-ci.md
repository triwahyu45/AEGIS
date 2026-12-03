# Automated Testing, GitHub Actions CI & Docker Hardening

## 1. Test Pyramid Defaults
- **Unit (`pytest` / `vitest`)**: Pure deterministic logic, fast (<5 s), zero external network calls (use fixtures/fakes).
- **Integration / CLI**: Test real CLI entrypoints against temporary directories (`tempfile.TemporaryDirectory()`), asserting exit codes and output schemas.
- **E2E (`Playwright`)**: Run headless (`chromium.launch(headless=True)`), assert 0 console errors, 0 failed network requests, and visual parity on critical routes.

## 2. GitHub Actions CI Hygiene
- Pin third-party Actions to major tags or full commit SHAs; set minimal `permissions: { contents: read }`.
- Use **`gitleaks` CLI** (free MIT binary) instead of commercial `gitleaks-action v2+` for organization repos.
- Always commit lockfiles (`skills.lock`, `package-lock.json`, `uv.lock`) so CI builds are reproducible.

## 3. Docker Hardening Checklist
- Use multi-stage builds (`builder` -> `slim`/`distroless` runtime) to strip compilers and build secrets.
- Always add a non-root `USER` (`adduser --disabled-password appuser`), pin base image digests/versions, and add `.dockerignore` excluding `.env`, `.git`, and caches.
