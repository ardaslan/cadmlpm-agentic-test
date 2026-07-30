# CADM-LPM-2825 — BSA Finder Custom Criteria UI Automation

Python + Playwright + pytest automation for manual test case **CADM-LPM-2825**
("User can filter date with 'Reference Date' component [Version: 1]") against
the BSA Finder dashboard.

## Stack

- Python 3.11+
- Playwright for Python
- pytest / pytest-playwright

## Setup

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env   # then fill in OPENSEARCH_USERNAME / OPENSEARCH_PASSWORD
```

Required environment variables (see `.env.example`):

```
OPENSEARCH_BASE_URL=https://devops-orionlpm-x-yz-t-000-dashboard.apps.lab.ocp.lan/
OPENSEARCH_USERNAME=
OPENSEARCH_PASSWORD=
```

No credentials are hardcoded anywhere in the repo. The app uses an internal
CA certificate, so the browser context is created with
`ignore_https_errors=True` (see `conftest.py`).

## Run

```bash
# 1. Re-run discovery against the live app (writes artifacts/CADM-LPM-2825-discovery.json
#    and artifacts/opensearch_response_sample.json)
python scripts/discover_cadm_lpm_2825.py

# 2. Run the test suite
python -m pytest tests/test_cadm_lpm_2825.py -v
```

## Project layout

```
requirements.txt                        # Python deps
pytest.ini                               # pytest config
conftest.py                              # env loading, browser context, login fixture
pages/login_page.py                      # login page object
pages/bsa_finder_page.py                 # BSA Finder dashboard page object
scripts/discover_cadm_lpm_2825.py        # exploratory discovery script (not part of CI)
tests/test_cadm_lpm_2825.py              # the actual test case automation
test_data/CADM-LPM-2825.criteria.json    # wide_range / narrow_range datasets
artifacts/CADM-LPM-2825-discovery.json   # discovery findings (structure, locators, notes)
artifacts/opensearch_response_sample.json# sample raw backend response used to derive test data
.env.example / .gitignore / README.md
```

## What discovery found (see `artifacts/CADM-LPM-2825-discovery.json` for full detail)

- **Login**: OpenSearch Dashboards Security login form. Two elements share
  `data-test-subj="submit"` (basic-auth button + SSO link) — automation
  scopes to `get_by_role("button", name="basicauth_login_button")`.
- **Navigation to BSA Finder**: Home → dismiss the "new look & feel" modal →
  open the global nav → **Dashboards** → click the **BSA Finder** dashboard
  tile. It is a saved dashboard, not a top-level nav item.
- **Custom Criteria panel** (`BSA Finder Custom Criteria`): EUI dual-range
  controls (two `<input type=number name="...-minValue"/"...-maxValue">`
  per field, no stable id/test-subj) for **Antenna Latitude**, **Antenna
  Longitude**, **Antenna Range**, and **TxPower**; and `<select>` controls
  for **Network Band**, **Contains Repeaters** (values `"0"`/`"1"`, not a
  checkbox), and **PRS Bandwidth**. Real labels differ slightly from the
  test case prose ("TX Power" → `TxPower`, "Contains Repeater" →
  `Contains Repeaters`).
- **Results**: an `EuiDataGrid` panel titled **BSA Finder Results**
  (`data-test-subj="dataGridWrapper"`), virtualized (ARIA rows only exist
  for currently-rendered rows) with an "`<N> items`" counter and pagination.
- **Map**: Mapbox GL (WebGL canvas), no DOM marker elements — filtered
  record locations cannot be asserted via the DOM.
- **Ground truth network call**: `POST /internal/search/opensearch` is the
  backend query that populates both the grid and the map. Its response body
  (`rawResponse.hits`) is the strongest available signal to validate that
  filtered results match the applied criteria, and that each result's
  coordinates (`AntPoint`, `AntLat`, `AntLong`) are the same data the map
  layer consumes. The test suite waits on this response deterministically
  (`page.expect_response`, no `sleep`/`wait_for_timeout`) after every filter
  change, since the dashboard auto-applies filters on change (debounced) —
  there is no explicit "Apply" button.
- **`Reference Date` component**: exists as its own dashboard panel
  (a single date-picker input, default `09/09/2025`), separate from "BSA
  Finder Custom Criteria" and not one of the 8 fields the test case's steps
  list. See **Test case ambiguity** below.

## Test case ambiguity: Reference Date

The test case's **title** references filtering by "Reference Date", but its
**preconditions/steps** never mention a date criterion, and the Custom
Criteria field list we were given doesn't include one either.

Discovery confirms a Reference Date component genuinely exists on the
dashboard. `tests/test_cadm_lpm_2825.py::test_reference_date_component_discovery_only`
documents its presence and default value without asserting any invented
date-filtering behavior — we do not fabricate an expected date value or
outcome for it. The main Custom Criteria filtering test
(`test_custom_criteria_filters_bsa_cells`) does not depend on Reference Date
and is not blocked by this gap; it leaves the field at its default. If a
specific date-filtering behavior is intended, the test case needs to be
updated with concrete steps/expected values before it can be automated.

## Test data

`test_data/CADM-LPM-2825.criteria.json` has two datasets, both derived from
live discovery data (never randomly generated):

- **`wide_range`**: numeric bounds close to the real aggregated min/max from
  `GET /api/cadm-lpm/bsa-custom-criteria-filter-options`, combined with
  select values taken from a real matching record.
- **`narrow_range`**: tight bounds built around one specific real hit's
  `_source` (captured in `artifacts/opensearch_response_sample.json`),
  guaranteeing at least that record matches.

Note: the Custom Criteria dual-range inputs only fire a new (debounced)
search when the filled value differs meaningfully from the field's current
value — setting a value equal/near-equal to the current default is a silent
no-op. `wide_range` bounds are therefore kept with a small margin inside the
true min/max rather than exactly at them.
