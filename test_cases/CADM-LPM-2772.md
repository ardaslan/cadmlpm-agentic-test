---
id: CADM-LPM-2772
title: "Adhoc AA:: Result table options - Time"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Adhoc Accuracy Analysis dashboard.

# Test Steps

1. Open the Adhoc Accuracy Analysis dashboard.
2. Click the "Add Test Location" button.
3. Verify the system navigates to the Settings page.
4. Verify the user is able to add a new location.
5. Select a State and County from the Ad hoc Accuracy Analysis Results table.
6. Verify the Detailed Map button becomes enabled.
7. Click the Detailed Map button.
8. Verify the system navigates to the Detailed Map page and the data reflects the selected state/county.
9. Click the Position Finder button.
10. Verify the system navigates to the Position Finder page and the data matches the results table.
11. Click "Change Location Information" and select an option.
12. Verify the table and graphs reflect the selected option's statistics.
13. Click the Export button.
14. Verify the result table data downloads to an Excel sheet.
15. Select a time range from the Time filter.
16. Verify the data displayed on the dashboard belongs to the selected time range.

# Criteria

- Add Test Location button
- State / County selection (Results table)
- Detailed Map button
- Position Finder button
- Change Location Information
- Export button
- Time filter

# Expected Results

- Clicking "Add Test Location" navigates to the Settings page and allows adding a new location.
- Selecting a State/County from the Results table enables the Detailed Map button.
- Clicking Detailed Map navigates to the Detailed Map page with data reflecting the selected state/county.
- Clicking Position Finder navigates to the Position Finder page with data matching the results table.
- Selecting an option via "Change Location Information" updates the table and graphs to reflect that option's statistics.
- Clicking Export downloads the result table data to an Excel sheet.
- Selecting a time range filters the dashboard data to that range.

# Acceptance Criteria

- [ ] Clicking "Add Test Location" navigates to the Settings page and allows adding a new location.
- [ ] Selecting a State/County from the Results table enables the Detailed Map button.
- [ ] Clicking Detailed Map navigates to the Detailed Map page with data reflecting the selected state/county.
- [ ] Clicking Position Finder navigates to the Position Finder page with data matching the results table.
- [ ] Selecting an option via "Change Location Information" updates the table and graphs to reflect that option's statistics.
- [ ] Clicking Export downloads the result table data to an Excel sheet.
- [ ] Selecting a time range filters the dashboard data to that range.

# Known Ambiguities

- The title ("Result table options - Time") is narrower than the body, which also covers navigation to Settings, Detailed Map, and Position Finder — carried over as-is from the source.

# Notes

- Do not use random filter values. Derive state/county and location values from real dashboard data.
- If the report/export is downloaded, verify the file exists and is not empty.
