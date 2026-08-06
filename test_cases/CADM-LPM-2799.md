---
id: CADM-LPM-2799
title: "Position Finder LBS: Verify result table functions"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Position Finder - LBS dashboard.

# Test Steps

1. Open the Position Finder - LBS dashboard.
2. Apply any filter.
3. Verify the Position Finder-LBS Result table updates and its columns are sorted correctly.
4. Click the selectable view dropdown of the result table.
5. Verify "All Columns" and "Subset of Columns" are selectable options.
6. Select a view option.
7. Verify the result table columns update based on the selected view.
8. Click the "Export" button.
9. Verify the results of the filtered data are downloaded and match the result table.
10. Click the "Translogs" button at the top of the result table.
11. Verify the system downloads the transaction details (excluding records where DNCStatus is "Unmatched") as a separate file inside a zip file.
12. Apply a county filter from the result table or map.
13. Verify the "Detailed Map" button becomes enabled.
14. Click the "Detailed Map" button.
15. Verify the user navigates to the Detailed Map view dashboard.
16. Verify the Detailed Map page displays the information representing the selected data points from the Position Finder-LBS dashboard.

# Criteria

- Position Finder-LBS Result table
- Selectable view (All Columns, Subset of Columns)
- Export button
- Translogs button
- county filter
- Detailed Map button

# Expected Results

- Applying any filter updates the Position Finder-LBS Result table, with columns sorted correctly.
- The selectable view dropdown offers "All Columns" and "Subset of Columns"; selecting one updates the displayed columns.
- Clicking Export downloads the filtered data, matching the result table.
- Clicking Translogs downloads transaction details (excluding Unmatched DNCStatus records) as a separate file inside a zip file.
- Applying a county filter enables the Detailed Map button.
- Clicking Detailed Map navigates to the Detailed Map view dashboard, displaying the selected data points.

# Acceptance Criteria

- [ ] Applying any filter updates the Position Finder-LBS Result table, with columns sorted correctly.
- [ ] The selectable view dropdown offers "All Columns" and "Subset of Columns"; selecting one updates the displayed columns.
- [ ] Clicking Export downloads the filtered data, matching the result table.
- [ ] Clicking Translogs downloads transaction details (excluding Unmatched DNCStatus records) as a separate file inside a zip file.
- [ ] Applying a county filter enables the Detailed Map button.
- [ ] Clicking Detailed Map navigates to the Detailed Map view dashboard, displaying the selected data points.

# Known Ambiguities

- None beyond standard "any filter" wording; discovery must pick concrete, real filter values.

# Notes

- Do not use random filter values. Derive filter values from real dashboard data.
- If Export/Translogs downloads a file, verify the file(s) exist and are not empty.
