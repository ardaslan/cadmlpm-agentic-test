---
id: CADM-LPM-2778
title: "KPI Distribution: Verify Charts and details"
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
2. Check the listed charts, graphs, and tables (see Criteria).
3. Verify all charts show correct data and are consistent in title, colors, and percentages.
4. Apply a time filter or a search criteria filter.
5. Verify all charts, graphs, and tables update based on the applied filter.

# Criteria

- Solution Source Results
- ULPError Pie Chart
- MLPError Pie Chart
- SLGError Pie Chart
- SLsError Pie Chart
- TimeToFix for FINAL - Count
- TimeToFix for FINAL - Percentage
- TimeToFixEarly for INTERMEDIATE - Count
- TimeToFixEarly for INTERMEDIATE - Percentage
- Location Duration for FINAL - Count
- Location Duration for FINAL - Percentage
- Location Duration for INTERMEDIATE - Count
- Location Duration for INTERMEDIATE - Percentage
- Call Duration Range Count
- Call Duration Range - Percentage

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
