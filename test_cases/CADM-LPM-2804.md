---
id: CADM-LPM-2804
title: "Reporting Dashboard:: Verify Exclusion filter"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2804: Reporting Dashboard:: Verify Exclusion filter

## Summary
This test verifies the report Exclusion filters (922 compliance test calls, Non 911 dialled digits, IMSI, WiFi, OTT, Roaming calls, Calls duration less than 30 seconds, Handset/Network, MLPRadius), the Exclusion Overview tab of the generated Excel file, and the "Add Detailed Tabs" toggle's effect on the exclusion tab.

## Preconditions
- The user is on the Reporting Dashboard.

## Steps
1. Apply the following exclusion filters: 922 compliance test calls, Non 911 dialled digits, IMSI, WiFi, OTT (Over The Top), Roaming calls, Calls duration less than 30 seconds, Handset/Network, MLPRadius; then generate a report.
   Expected: The report excludes the specified data based on the selected option(s).
2. Click the Exclusion Overview tab of the Excel file.
   Expected: The user can verify the number of calls for each exclusion category and verify whether the exclusion category was omitted from the report.
3. Uncheck the "Add Detailed Tabs" box and generate reports.
   Expected: The exclusion tab of the Excel file is not displayed.

## Acceptance Criteria
- [ ] Applying any of the listed exclusion filters causes the generated report to exclude the corresponding data.
- [ ] The Exclusion Overview tab shows the number of calls excluded per category and whether the category was omitted.
- [ ] Unchecking "Add Detailed Tabs" removes the exclusion tab from the generated Excel file.

## Dependencies
- None
