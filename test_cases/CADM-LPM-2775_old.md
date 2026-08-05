---
id: CADM-LPM-2775_OLD
title: CDR Dashboard - Time - Download - Selectable View
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the CDR Dashboard.
- The CDR Raw Table is displayed by default.
- The Selectable View, Download button, and time filter are available.

# Test Steps

1. Open the CDR Dashboard.
2. Verify that the CDR Raw Table is displayed.
3. Open the Selectable View control.
4. Select the main columns view.
5. Verify the displayed table columns.
6. Select a subset of columns.
7. Verify the displayed table columns.
8. Select one row from the table.
9. Verify that the Download button is enabled and clickable.
10. Click the Download button.
11. Verify that a data file is downloaded.
12. Open the time filter.
13. Select a valid time range containing available CDR data.
14. Apply the time range.
15. Verify the dashboard data.

# Criteria

- Main columns
- Subset of columns
- Single-row selection
- Download action
- Time range filter

# Expected Results

- The CDR Raw Table is displayed by default.
- Selecting the main columns view updates the visible columns accordingly.
- Selecting a subset of columns updates the visible columns accordingly.
- Selecting a row makes the Download button clickable.
- Clicking Download downloads data corresponding to the selected table data.
- The time range can be changed.
- Dashboard data reflects the selected time range.

# Known Ambiguities

- The source test case says "selects all rows or any row," but does not define whether both cases must be tested.
- The expected download file format and filename are not specified.
- It is unclear whether the download must contain only selected rows or all currently filtered table data.
- Exact main-column and subset-column definitions are not provided.

# Notes

- Use a time range that contains existing CDR records.
- Validate the downloaded file is created and is not empty.
- Prefer testing both a single-row selection and select-all behavior when the interface supports both.
