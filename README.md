# Agentic Test — manual-test-case-to-Playwright automation

Generic, extensible infrastructure that turns manual test cases into
automated Python/Playwright/pytest UI tests via a four-agent chain:

```
discover-agent -> test-writer-agent -> test-runner-agent -> report-agent
```

orchestrated by `/automate-test-case test_cases/<TEST_CASE_ID>.md`.

See `CLAUDE.md` for the project-wide rules every agent and every generated
test must follow (Python-only, real data only, deterministic waits, no
hidden failures, etc).

## Stack

- Python 3.11+
- Playwright for Python
- pytest / pytest-playwright
- python-dotenv

No TypeScript/JavaScript anywhere in this repo.

## Project layout

```
.claude/
├── agents/
│   ├── discover-agent.md       # explores the app, writes discovery + test data
│   ├── test-writer-agent.md    # writes the pytest test from discovery + test data
│   ├── test-runner-agent.md    # runs the test, fixes automation defects, records execution result
│   └── report-agent.md         # reads artifacts, writes the human-readable report
├── commands/
│   └── automate-test-case.md   # orchestrates the four agents in sequence
└── settings.json

CLAUDE.md                        # rules every agent/test must follow

test_cases/
├── README.md                    # how to add a new test case (format spec)
├── examples/example-test-case.md
└── <TEST_CASE_ID>.md             # one file per manual test case

pages/                            # Page Object Model, reusable across test cases
├── base_page.py                  # generic locator/wait helpers, no app-specific code
├── login_page.py
└── bsa_finder_page.py

tests/                            # generated pytest files, one per test case
test_data/                        # <TEST_CASE_ID>.json, real data derived by discover-agent
scripts/
├── test_case_utils.py            # test case parsing, ID normalization, env var helpers
└── discover_cadm_lpm_2825.py     # concrete discovery script for CADM-LPM-2825

reports/                          # <TEST_CASE_ID>-report.md, one per test case
artifacts/
├── discovery/                    # <TEST_CASE_ID>-discovery.json + discovery screenshots
├── screenshots/                  # failure screenshots from test runs
├── traces/                       # Playwright traces from failed test runs
├── videos/                       # videos from failed test runs (if enabled)
└── execution/                    # <TEST_CASE_ID>-execution.json, machine-readable run result

requirements.txt / pytest.ini / conftest.py / .env.example / .gitignore
```

## Setup

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env   # then fill in credentials for whichever apps you'll test
```

Every test case's frontmatter names the env vars it needs
(`base_url_env`, `username_env`, `password_env`) — add a matching block to
`.env.example`/`.env` for each application under test. Credentials are
never hardcoded or committed.

## Adding a new test case

See `test_cases/README.md` for the full format spec. Short version:

1. Copy `test_cases/examples/example-test-case.md` to
   `test_cases/<YOUR_ID>.md` and fill it in.
2. Make sure its env vars exist in `.env`.
3. Run:
   ```
   /automate-test-case test_cases/<YOUR_ID>.md
   ```
4. Read `reports/<YOUR_ID>-report.md`.

The pipeline produces (and owns) everything else:
`artifacts/discovery/<id>-discovery.json`, `test_data/<id>.json`,
`tests/test_<normalized_id>.py`,
`artifacts/execution/<id>-execution.json`,
`reports/<id>-report.md`.

## What each agent is responsible for

| Agent | Does | Never does |
|---|---|---|
| `discover-agent` | Opens the real app, finds real locators/control types/data, writes discovery + test-data JSON | Write test code, run tests, invent data |
| `test-writer-agent` | Writes the pytest file + page objects from discovery/test-data only | Open a browser, invent locators, run tests |
| `test-runner-agent` | Runs the test, fixes automation-only bugs, collects artifacts, classifies failures | Weaken assertions, hide application defects |
| `report-agent` | Reads existing artifacts, writes the Markdown report | Open the app, change code, re-run tests |

Each has its own `.claude/agents/*.md` definition with a strict output
contract — see those files for the full detail (discovery JSON schema,
execution JSON schema, report structure).

## Running an already-generated test directly

```bash
python -m pytest tests/test_<normalized_test_case_id>.py -v
```

e.g. for `CADM-LPM-2825`:

```bash
python -m pytest tests/test_cadm_lpm_2825.py -v
```

## Running discovery directly

```bash
python scripts/discover_cadm_lpm_2825.py
```

(writes/refreshes `artifacts/discovery/CADM-LPM-2825-discovery.json`)

## Documentation

See `docs/QA.md` for a plain-language walkthrough of the CADM-LPM-2825
test case specifically (what `wide_range`/`narrow_range` mean, how each
Custom Criteria field is filled, how results are validated, and proof
that filtering actually narrows results step by step).
