# Project rules

This project turns manual test cases (`test_cases/*.md`) into automated
Playwright UI tests via the agent chain `discover-agent -> test-writer-agent
-> test-runner-agent -> report-agent`, orchestrated by
`/automate-test-case`.

## Technology

- All UI automation is written in Python.
- Use Playwright for Python, pytest, and pytest-playwright.
- Never use TypeScript or JavaScript.

## Credentials and secrets

- Never hardcode credentials in source code.
- Read credentials from environment variables only (see `.env.example`).
- Never write credentials, cookies, tokens, or session data to logs,
  screenshots, traces, or reports.

## Test case workflow

- Every test case is a standalone Markdown file under `test_cases/` (see
  `test_cases/README.md` for the required format).
- Discovery must run before test writing for every test case. Never write
  a test from assumptions about the UI — only from a discovery artifact.
- Test data must never be randomly generated. Derive it from real data
  observed in the application (UI content or backend responses).
- Every test case is identified by its `id` field and that ID is used,
  normalized, for all related file and artifact names.

## Automation quality

- Never use `time.sleep()` or `page.wait_for_timeout()`. Use deterministic
  waits (`expect(...)`, `page.wait_for_response`, `page.wait_for_selector`,
  etc.).
- Locator priority: role > label > placeholder > text > test id > a stable
  CSS locator. Avoid brittle XPath and dynamic/generated CSS class names.
- Never remove or weaken an assertion, or swallow an error, to force a test
  to pass. A failing test must stay failing until the underlying issue is
  fixed or explicitly classified.
- When a test fails, classify the failure as one of: Application defect,
  Automation defect, Test data problem, Authorization problem, Environment
  problem, Test case ambiguity, Network problem, Unknown. Never blur this
  distinction in a report.
- Every generated test must actually be executed before being reported as
  done. Do not report untested code as working.

## Agent boundaries

- `discover-agent` only explores the app and writes discovery + test data
  artifacts. It never writes test/assertion code and never runs tests.
- `test-writer-agent` only writes Python test code from discovery + test
  data artifacts. It never explores the live app and never runs tests.
- `test-runner-agent` only runs tests, fixes automation-only issues, and
  collects artifacts. It never weakens assertions to hide application
  defects.
- `report-agent` only reads existing artifacts and writes the report. It
  never opens the app, changes code, or re-runs tests.
