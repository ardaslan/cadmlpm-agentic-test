---
id: CADM-LPM-2779
title: "KPI Distribution: Verify that Time Filter and Search Criteria in KPI Distribution"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the KPI Distribution dashboard.

# Test Steps

1. Open the KPI Distribution dashboard.
2. Select a specific date range (e.g. Today, Last 24 hours) from the time filter.
3. Verify the graphs and tables correspond to the selected date period.
4. Select a time zone from the drop-down menu (see Criteria).
5. Verify the results correspond to the selected time zone.
6. Select a Technology option under Search Criteria.
7. Verify the data displayed on the dashboard reflects the selected Technology option.
8. Select a Scope option under Search Criteria.
9. Verify the data displayed on the dashboard reflects the selected Scope option.
10. Select an Area Criteria option under Search Criteria (see Criteria for nested field list).
11. Verify the data displayed on the dashboard reflects the selected Area Criteria option.
12. Click the "reset filters" button.
13. Verify the applied filters are cleared.

# Criteria

- Time filter (Today, Last 24 hours, etc.)
- Time zone
  - Default
  - Universal Coordinated Time (UTC)
  - Pacific
  - Mountain
  - Central
  - Eastern
- Technology
  - LTE
  - 5G
- Scope
  - E911Verizon
  - E911 LRA
  - Specific LRA
- Area Criteria
  - FCC Compliance Area
    - State and county
    - Top Cellular Market Area
    - Monitoring Region
  - Network Area
    - MCC
    - MNC
    - TAC
    - Cell id
    - Hex Cell Id
  - Decoded Market
    - Market id
    - Cell id
    - Sector Id
  - KPI Region
  - BSA Region
- reset filters

# Expected Results

- The graphs and tables correspond to the selected date period.
- The results correspond to the selected time zone.
- The dashboard data reflects the selected Technology option.
- The dashboard data reflects the selected Scope option.
- The dashboard data reflects the selected Area Criteria option.
- Clicking "reset filters" clears the applied filters.

# Acceptance Criteria

- [ ] The graphs and tables correspond to the selected date period.
- [ ] The results correspond to the selected time zone.
- [ ] The dashboard data reflects the selected Technology option.
- [ ] The dashboard data reflects the selected Scope option.
- [ ] The dashboard data reflects the selected Area Criteria option.
- [ ] Clicking "reset filters" clears the applied filters.

# Known Ambiguities

- The source does not specify whether each Area Criteria sub-field (State/county, Top Cellular Market Area, Monitoring Region, etc.) needs to be tested independently or if testing one representative option per top-level group is sufficient.

# Notes

- Do not use random filter values. Derive Technology, Scope, and Area Criteria values from real dashboard data.
