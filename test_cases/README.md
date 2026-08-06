# Test cases

Each manual test case is a single Markdown file in this directory, named
after its ID (e.g. `CADM-LPM-2825.md`). This file is the single source of
truth the agent chain (`discover-agent -> test-writer-agent ->
test-runner-agent -> report-agent`) automates — see the root `CLAUDE.md`
and `.claude/commands/automate-test-case.md`.

## Adding a new test case

1. Copy `examples/example-test-case.md` to `test_cases/<YOUR_ID>.md`.
2. Fill in the frontmatter and sections (format below).
3. Make sure the environment variables named in the frontmatter
   (`base_url_env`, `username_env`, `password_env`) are documented in
   `.env.example` and set in your local `.env`.
4. Run `/automate-test-case test_cases/<YOUR_ID>.md`.
5. Check `reports/<YOUR_ID>-report.md` for the result.

Do not hand-write `tests/test_<id>.py`, `test_data/<id>.json`, or
`artifacts/discovery/<id>-discovery.json` yourself — those are the
pipeline's output. If you already know real values you want used as test
data, put them in the test case's "Notes" section as guidance; discovery
still has to confirm them against the live app.

## Required format

```markdown
---
id: CADM-LPM-2825
title: User can filter date with Reference Date component
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the BSA Finder dashboard.
- Custom Criteria is enabled.
- Raw data is visible.

# Test Steps

1. Open the BSA Finder dashboard.
2. Add the required Custom Criteria.
3. Enter valid filter values derived from existing data.
4. Apply the filters.

# Criteria

- TX Power
- Network Band
- Contains Repeater
- PRS Bandwidth
- Antenna Latitude Min / Max
- Antenna Longitude Min / Max
- Antenna Range Min / Max

# Expected Results

- Matching BSA cell records are displayed.
- Locations of the result records are displayed on the map.

# Acceptance Criteria

- [ ] Matching BSA cell records are displayed after applying the filters.
- [ ] Result locations are displayed on the map.

# Known Ambiguities

- The title mentions Reference Date, but the supplied steps do not contain a date value or date assertion.

# Notes

- Do not use random filter values.
```

### Frontmatter fields

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Unique test case ID. Used (normalized) for every generated file name. |
| `title` | yes | Human-readable title, exactly as in the test management tool. |
| `application` | yes | Short slug identifying which app this targets — lets `pages/` group page objects per application. |
| `base_url_env` | yes | Name of the env var holding the app's base URL. Never the URL's literal value if it's sensitive — but for most internal apps the URL itself is fine to write directly here since it is not a secret. |
| `username_env` | yes if `login_required` | Name of the env var holding the login username. |
| `password_env` | yes if `login_required` | Name of the env var holding the login password. |
| `priority` | no | `low` / `medium` / `high`, informational only. |
| `execution_type` | no | `automated` / `manual-only`, informational only. |

### Section rules

- **Preconditions**: state the app/page/state the test starts from.
- **Test Steps**: the literal manual steps, in order. `discover-agent`
  uses these to know what to explore; `test-writer-agent` uses them to
  know what to automate — don't add implementation detail here (no
  selectors, no exact values).
- **Criteria**: the list of fields/controls this test case interacts with.
  Use the tester-facing names even if the real UI label differs slightly —
  discovery reconciles that and records the real label in its output.
- **Expected Results**: the observable, testable outcomes. Every bullet
  here should become at least one assertion in the generated test.
- **Acceptance Criteria**: the same outcomes restated as a sign-off
  checklist (`- [ ]` items), one per Expected Result at minimum. This is
  the human-facing "is this test case done" list; `test-writer-agent`
  still derives assertions from Expected Results, not from the checkbox
  wording, so keep the two in sync rather than introducing new criteria
  here that aren't backed by an Expected Result above.
- **Known Ambiguities**: anything you already know is unclear or
  self-contradictory in this test case. `discover-agent` will also surface
  ambiguities it finds on its own — both end up cross-referenced in the
  final report. Never leave this implicit; if you suspect a gap, write it
  down here.
- **Notes**: anything else useful (e.g. "don't use random filter values",
  known flaky areas, related test cases).
