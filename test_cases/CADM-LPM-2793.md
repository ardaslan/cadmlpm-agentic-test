---
id: CADM-LPM-2793
title: "Phase2 County Dashboard: Verify search criteria filters and basic functions"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Phase2 County Dashboard.

# Test Steps

1. Open the Phase2 County Dashboard.
2. Select options from the Search Criteria: State, County, Scope.
3. Verify the Phase2 County Results table updates with the filtered value(s).
4. Verify the columns of the table are sorted correctly.
5. Click the selectable view dropdown of the result table.
6. Verify "Main Columns" and "Subset of Columns" are selectable options.
7. Select a view option.
8. Verify the result table columns update based on the selected view.
9. Select a specific county.
10. Click the "Phase 2 Status" button to change the status.
11. Verify the status of the county is updated.
12. Click the "Export" button.
13. Verify the list of Phase 2 counties is downloaded.
14. Click the "Import excel" button and import the updated file.
15. Verify the updates are reflected on the dashboard.
16. Verify the county status matches the status in the imported file.

# Criteria

- State
- County
- Scope
- Selectable view (Main Columns, Subset of Columns)
- Phase 2 Status button
- Export button
- Import excel button

# Expected Results

- Selecting State/County/Scope filters updates the Phase2 County Results table with the filtered value(s).
- Table columns are sorted correctly.
- The selectable view dropdown offers "Main Columns" and "Subset of Columns"; selecting one updates the displayed columns.
- Clicking "Phase 2 Status" updates the county's status.
- Clicking "Export" downloads the list of Phase 2 counties.
- Importing an updated Excel file reflects the updates on the dashboard, and the county status matches the imported file.

# Acceptance Criteria

- [ ] Selecting State/County/Scope filters updates the Phase2 County Results table with the filtered value(s).
- [ ] Table columns are sorted correctly.
- [ ] The selectable view dropdown offers "Main Columns" and "Subset of Columns"; selecting one updates the displayed columns.
- [ ] Clicking "Phase 2 Status" updates the county's status.
- [ ] Clicking "Export" downloads the list of Phase 2 counties.
- [ ] Importing an updated Excel file reflects the updates on the dashboard, and the county status matches the imported file.

# Known Ambiguities

- None beyond standard "any option" wording for State/County/Scope.

# Notes

- Do not use random filter values. Derive State/County/Scope values from real dashboard data.
- If the export is downloaded, verify the file exists and is not empty.
- The import-excel step modifies dashboard state (county Phase 2 status) — discovery must record a safe way to reset this after the test, or note it as a known side effect.
