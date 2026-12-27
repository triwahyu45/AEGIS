# Automated Testing, GitHub Actions CI & Docker Hardening

## 1. Test Pyramid Defaults
- **Unit (`pytest` / `vitest`)**: Pure deterministic logic, fast (<5 s), zero external network calls (use fixtures/fakes).
- **Integration / CLI**: Test real CLI entrypoints against temporary directories (`tempfile.TemporaryDirectory()`), asserting exit codes and output schemas.
- **E2E (`Playwright`)**: Run headless (`chromium.launch(headless=True)`), assert 0 console errors, 0 failed network requests, and visual parity on critical routes.

## 2. GitHub Actions CI Hygiene

- For tracked-file privacy tests, build the search pattern at runtime so the scanner source cannot match its own pattern. With `git grep -q`, require exit code 1 for zero matches. Exit code 0 means a match, and a higher exit code means the scan failed.
- Pin third-party Actions to major tags or full commit SHAs; set minimal `permissions: { contents: read }`.
- Use **`gitleaks` CLI** (free MIT binary) instead of commercial `gitleaks-action v2+` for organization repos.
- Always commit lockfiles (`skills.lock`, `package-lock.json`, `uv.lock`) so CI builds are reproducible.

## 3. Docker Hardening Checklist
- Use multi-stage builds (`builder` -> `slim`/`distroless` runtime) to strip compilers and build secrets.
- Always add a non-root `USER` (`adduser --disabled-password appuser`), pin base image digests/versions, and add `.dockerignore` excluding `.env`, `.git`, and caches.

## 4. Contract-First & Anti-Cheat Verification (Distilled from Rattle)
Borrowed from formal-verification workflows (`anthropics/rattle`) — applies to Python, TS, Rust, C++, and embedded without installing Rattle:
- **Contracts First (`requires` / `ensures`):** State preconditions, postconditions, and tricky loop/state invariants *before* writing code; callers must never rely on hidden implementation details.
- **Never Cheat a Pass (Anti-Reward-Hacking):** Never force green CI/tests by weakening assertions/contracts, tightening preconditions to dodge edge cases, silencing checks (`@ts-ignore`, `eslint-disable`, `# noqa`, `skip`/`xfail`), or fabricating mocks/axioms unless explicitly approved. Report the exact open failure and why instead.
- **Explicit Trusted Base (TCB) & Foreign Boundaries:** Every external API, FFI call, third-party binary, or OS assumption acts as an unverified axiom — document what is verified vs assumed, because one bad assumption voids downstream guarantees.
- **Kill Stale Caches Before Final Verdict:** Stale caches can yield false passes after contract/schema/config edits. Fast targeted runs are for iterating only; clear relevant caches and run the **full clean test/build gate** before declaring done.
- **Always Execute for Real Progress:** Even logically valid code can fail on stack overflow, OOM, deadlocks, or timeouts — run the real artifact under realistic limits to prove progress.

## 5. Stretch-Target & Prove-the-Limit Optimization Loop
Inspired by the *"Make it faster" → "Make it 100× faster" → "Prove it"* benchmark principle:
1. **Baseline First:** Measure real wall-clock time, memory, payload bytes, FPS, or draw calls on a realistic workload before editing.
2. **Set an Ambitious Target:** Do not settle for the first micro-optimization; compare current numbers against the **theoretical floor** (memory bandwidth, algorithm complexity, network RTT, hardware limit).
3. **Profile, Don't Guess:** Isolate the single hottest bottleneck (flamegraph, SQL `EXPLAIN`, browser profiler, or `time.perf_counter()`), fix the architecture/algorithm before tweaking syntax.
4. **"Prove It" Gate Before Stopping:** Whenever claiming *"this is the limit"*, show measured proof (bottleneck share + theoretical bound + why further changes trade off correctness or hardware limits) — never stop on intuition.
5. **Preserve Correctness:** Verify exact output parity / tests pass after every optimization step, and report honest `before -> after` numbers.

## 6. API Load & Performance Testing (`Grafana k6`)
Starter template: [`templates/k6_api_load_test.js`](../templates/k6_api_load_test.js) (for Laravel, Rust/Axum, Node, or FastAPI endpoints; never stress-test unauthorized external hosts).
- **4 Standard Profiles:**
  - **Smoke (`1–2 VUs`):** sanity-check script & endpoint before heavy runs.
  - **Load:** gradual ramp → sustained expected plateau → ramp-down.
  - **Stress:** progressive steps past normal capacity to locate breaking points / bottlenecks.
  - **Spike:** sudden surge + quick drop to measure crash resilience & recovery time.
- **CI Pass/Fail Thresholds:** assert SLOs explicitly (`http_req_failed: ['rate<0.01']`, `http_req_duration: ['p(95)<200']`); k6 exits non-zero on threshold breach so CI blocks regressions automatically.
- **Official Docs:** [k6 Thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/) · [k6 Test Types](https://grafana.com/docs/k6/latest/testing-guides/test-types/)
