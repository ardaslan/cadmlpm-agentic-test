---
id: CADM-LPM-2787
title: "KPI Trending LBS: Verify charts, graphs, tables and filters"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the KPI Trending - LBS dashboard.

# Test Steps

1. Open the KPI Trending - LBS dashboard.
2. Select a specific date range (e.g. Today, Last 24 hours) from the time filter.
3. Verify the graphs and tables correspond to the selected date period.
4. Select a Technology option under Search Criteria (LTE/5G/CDMA).
5. Verify the data displayed on the dashboard reflects the selected Technology option.
6. Select an Area Criteria option under Search Criteria (see Criteria for nested field list).
7. Verify the data displayed on the dashboard reflects the selected Area Criteria option.
8. Click the "reset filters" button.
9. Verify the applied filters are cleared.
10. Check the listed charts, graphs, and tables (see Criteria).
11. Verify all charts show correct data and are consistent in title, colors, and percentages.

# Criteria

- Time filter (Today, Last 24 hours, etc.)
- Technology (LTE, 5G, CDMA)
- Area Criteria
  - FCC Compliance Area (State, County)
  - Network Area (MCC, MNC, TAC, Cell id, Hex Cell Id)
  - Decoded Market (Market id, Cell id, Sector Id)
  - KPI Region
  - BSA Region
- reset filters
- ULPError Count Graph
- MLPError Count Graph
- PlaneType Count Graph

# Expected Results

- The graphs and tables correspond to the selected date period.
- The dashboard data reflects the selected Technology option.
- The dashboard data reflects the selected Area Criteria option.
- Clicking "reset filters" clears the applied filters.
- All listed charts show correct data and are consistent in title, colors, and percentages.

# Acceptance Criteria

- [ ] The graphs and tables correspond to the selected date period.
- [ ] The dashboard data reflects the selected Technology option.
- [ ] The dashboard data reflects the selected Area Criteria option.
- [ ] Clicking "reset filters" clears the applied filters.
- [ ] All listed charts show correct data and are consistent in title, colors, and percentages.

# Known Ambiguities

- The precondition in the source is written as "GIVEN a new dashboard is created for KPI Trending-LBS" instead of "the user is on the dashboard" as in all sibling test cases. It is unclear whether creating a new dashboard is itself part of this test's precondition or a copy-paste artifact from a different test case. Transcribed as "User is on the KPI Trending - LBS dashboard" for consistency with sibling test cases, but this should be confirmed during discovery.

# Notes

- Do not use random filter values. Derive Technology and Area Criteria values from real dashboard data.
