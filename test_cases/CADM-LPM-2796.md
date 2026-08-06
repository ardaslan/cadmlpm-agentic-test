---
id: CADM-LPM-2796
title: "Position Finder: Verify table functions"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Position Finder dashboard.

# Test Steps

1. Open the Position Finder dashboard.
2. Apply any filter.
3. Verify the Position Finder Results, HorzError Percentiles, and VertError Percentiles tables update.
4. Verify the columns of the tables are sorted correctly.
5. Click the selectable view dropdown of the result table.
6. Verify "Main Columns", "911 Transaction Columns", "Drive Test Columns", and "Ad hoc Test Columns" are selectable options.
7. Select a view option.
8. Verify the result table columns update based on the selected view.
9. Click the "Export" button.
10. Verify the results of the filtered data are downloaded and match the result table.
11. Select a record with the "test call" field set to "true".
12. Click the "Change Status" button.
13. Verify the ActivationStatus can be updated to "Active"/"Inactive" for different data combinations.
14. Apply a county filter from the result table or map.
15. Verify the "Detailed Map" button becomes enabled.
16. Click the "Translogs" button at the top of the result table.
17. Verify the system downloads the transaction details (excluding records where DNCStatus is "Unmatched") as a separate file inside a zip file.
18. Click the "Detailed Map" button.
19. Verify the user navigates to the Detailed Map view dashboard.
20. Verify the Detailed Map page displays the information representing the selected data points from the Position Finder dashboard.

# Criteria

- Position Finder Results table
- HorzError Percentiles table
- VertError Percentiles table
- Selectable view (Main Columns, 911 Transaction Columns, Drive Test Columns, Ad hoc Test Columns)
- Export button
- Change Status button
- county filter
- Translogs button
- Detailed Map button

# Expected Results

- Applying any filter updates the Position Finder Results, HorzError Percentiles, and VertError Percentiles tables, with columns sorted correctly.
- The selectable view dropdown offers the listed view options; selecting one updates the displayed columns.
- Clicking Export downloads the filtered data, matching the result table.
- Selecting a record with "test call" = true and clicking "Change Status" allows updating ActivationStatus to Active/Inactive.
- Applying a county filter enables the Detailed Map button.
- Clicking Translogs downloads transaction details (excluding Unmatched DNCStatus records) as a separate file inside a zip file.
- Clicking Detailed Map navigates to the Detailed Map view dashboard, displaying the selected data points.

# Acceptance Criteria

- [ ] Applying any filter updates the Position Finder Results, HorzError Percentiles, and VertError Percentiles tables, with columns sorted correctly.
- [ ] The selectable view dropdown offers the listed view options; selecting one updates the displayed columns.
- [ ] Clicking Export downloads the filtered data, matching the result table.
- [ ] Selecting a record with "test call" = true and clicking "Change Status" allows updating ActivationStatus to Active/Inactive.
- [ ] Applying a county filter enables the Detailed Map button.
- [ ] Clicking Translogs downloads transaction details (excluding Unmatched DNCStatus records) as a separate file inside a zip file.
- [ ] Clicking Detailed Map navigates to the Detailed Map view dashboard, displaying the selected data points.

# Known Ambiguities

- None beyond standard "any filter"/"different combinations of the data" wording; discovery must pick concrete, real records.

# Notes

- Do not use random filter values or fabricate a "test call" record — use a real one observed on the dashboard.
- If Export/Translogs downloads a file, verify the file(s) exist and are not empty.
- Changing ActivationStatus mutates application data — discovery must record a safe way to revert this after the test, or note it as a known side effect.
