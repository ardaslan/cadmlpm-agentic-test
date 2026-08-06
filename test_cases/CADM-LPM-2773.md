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

# CADM-LPM-2773: BSA Finder:: Time - Search Criteria-Audit report generation

## Summary
This test verifies that the Technology and Area Criteria filters, the reset filters function, the Reference Date selector, and the Generate Report action on the BSA Finder dashboard all correctly filter and produce the Audit Report.

## Preconditions
- The user is on the BSA Finder dashboard.

## Steps
1. Select any option from the Technology field.
   Expected: The result table and the map reflect the selected filter.
2. Select any of the following options from the Area Criteria field: FCC Compliance Area, Network Area, Decoded Market, BSA Region, KPI Region.
   Expected: The result table and map reflect the selected filter(s).
3. Click the "reset filters" button.
   Expected: The applied filters are cleared.
4. Select an available date from "Reference Date".
   Expected: The result table and map reflect the selected date.
5. Select any option from the Technology field and click the Generate Report button.
   Expected: The Audit Report is generated with the previously filtered values.

## Acceptance Criteria
- [ ] The result table and map reflect the selected Technology filter.
- [ ] The result table and map reflect the selected Area Criteria filter(s).
- [ ] Clicking "reset filters" clears all applied filters.
- [ ] The result table and map reflect the selected Reference Date.
- [ ] The generated Audit Report reflects the previously applied filters.

## Dependencies
- None
