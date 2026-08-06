---
id: CADM-LPM-2785
title: "KPI Trending: Verify Charts and Details in KPI Trending"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the KPI Trending dashboard.

# Test Steps

1. Open the KPI Trending dashboard.
2. Check the listed charts, graphs, and tables (see Criteria).
3. Verify all charts show correct data and are consistent in title, colors, and percentages.
4. Apply a time filter or a search criteria filter.
5. Verify all charts, graphs, and tables update based on the applied filter.

# Criteria

- ULPError Count Graph
- MLPError Count Graph
- Solution Source Percentage
- PlaneType Count Graph
- DL-Percentage
- MLPRadius Average per MLPPosMethod
- ELS and NextNAV Graph
- ELS and NextNAV Percentage

# Expected Results

- All listed charts show correct data and are consistent in title, colors, and percentages.
- Applying a time filter or search criteria filter updates all charts, graphs, and tables accordingly.

# Acceptance Criteria

- [ ] All listed charts show correct data and are consistent in title, colors, and percentages.
- [ ] Applying a time filter or search criteria filter updates all charts, graphs, and tables accordingly.

# Known Ambiguities

- "Correct data" and "consistent" are not defined with concrete values; discovery must record actual observed values to make this assertable.

# Notes

- Do not use random filter values. Derive filter values from real dashboard data.
