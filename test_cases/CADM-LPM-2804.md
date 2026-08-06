---
id: CADM-LPM-2804
title: "Reporting Dashboard: Verify Exclusion filter"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Reporting Dashboard.

# Test Steps

1. Open the Reporting Dashboard.
2. Apply the exclusion filters: 922 compliance test calls, Non 911 dialled digits, IMSI, WiFi, OTT (Over The Top), Roaming calls, Calls duration less than 30 seconds, Handset/Network, MLPRadius.
3. Generate a report.
4. Verify the report excludes the data matching the selected exclusion option(s).
5. Open the "Exclusion Overview" tab of the generated Excel file.
6. Verify the number of calls is shown for each exclusion category.
7. Verify the exclusion category was actually omitted from the report.
8. Uncheck the "Add Detailed Tabs" box.
9. Generate a report.
10. Verify the Exclusion tab is not displayed in the generated Excel file.

# Criteria

- 922 compliance test calls
- Non 911 dialled digits
- IMSI
- WiFi
- OTT (Over The Top)
- Roaming calls
- Calls duration less than 30 seconds
- Handset/Network
- MLPRadius
- Add Detailed Tabs

# Expected Results

- Generating a report with exclusion filters applied excludes the specified data.
- The "Exclusion Overview" tab shows the number of calls per exclusion category, and confirms the category was omitted.
- Unchecking "Add Detailed Tabs" and generating a report omits the Exclusion tab from the Excel file.

# Acceptance Criteria

- [ ] Generating a report with exclusion filters applied excludes the specified data.
- [ ] The "Exclusion Overview" tab shows the number of calls per exclusion category, and confirms the category was omitted.
- [ ] Unchecking "Add Detailed Tabs" and generating a report omits the Exclusion tab from the Excel file.

# Known Ambiguities

- None beyond needing real call data to verify each exclusion category produces a non-trivial (non-zero, where applicable) count.

# Notes

- Do not use random exclusion filter values. Derive test data from real dashboard data.
- Verify the generated report file exists and is not empty.
