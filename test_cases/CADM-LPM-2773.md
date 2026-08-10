---
id: CADM-LPM-2773
title: "BSA Finder:: Time - Search Criteria-Audit report generation"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# Preconditions

- User is on the BSA Finder dashboard.
- Technology, Area Criteria, Reference Date, Reset Filters, and Generate Report controls are available.
- Result table and map are visible.

# Test Steps

1. Open the BSA Finder dashboard.
2. Select a valid option from the Technology field.
3. Apply the Technology filter.
4. Verify the result table and map.
5. Select one or more valid options from the Area Criteria field.
6. Apply the Area Criteria filters.
7. Verify the result table and map.
8. Click the **Reset Filters** button.
9. Verify that all applied filters are cleared.
10. Select an available date from **Reference Date**.
11. Verify the result table and map.
12. Select a valid Technology option.
13. Click the **Generate Report** button.
14. Verify that an Audit Report is generated.
15. Verify that the Audit Report contains the previously selected filter values.

# Criteria

## Technology

- Any available Technology option

## Area Criteria

- FCC Compliance Area
- Network Area
- Decoded Market
- BSA Region
- KPI Region

## Other Controls

- Reference Date
- Reset Filters
- Generate Report

# Expected Results

- The result table reflects the selected Technology filter.
- The map reflects the selected Technology filter.
- The result table reflects the selected Area Criteria filters.
- The map reflects the selected Area Criteria filters.
- Clicking **Reset Filters** clears all applied filters.
- The result table reflects the selected Reference Date.
- The map reflects the selected Reference Date.
- An Audit Report is generated after clicking **Generate Report**.
- The generated Audit Report contains the previously selected filter values.

# Known Ambiguities

- Exact Technology and Area Criteria values are not specified.
- The source test case does not define whether Area Criteria options must be tested independently or in combination.
- The report format, filename, download behavior, and required report fields are not specified.
- The wording "previously filtered values" is unclear because the earlier reset action clears filters before the later Technology selection.

# Notes

- Do not use random filter values.
- Derive Technology, Area Criteria, and Reference Date values from existing dashboard data.
- During report validation, verify at minimum that the selected Technology value is present.
- If the report is downloaded, verify that the file exists and is not empty.
