---
id: CADM-LPM-2792
title: "Performance Monitoring LBS: Verify Tables, Charts and Graphs"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the Performance Monitoring - LBS dashboard.

# Test Steps

1. Open the Performance Monitoring - LBS dashboard.
2. Apply any filter.
3. Verify the listed tables, charts, and graphs update (see Criteria).
4. Verify the columns of the tables are sorted correctly.
5. Verify the title, colors, and rates of the tables/charts/graphs are correct.
6. Change the LSRadiusCL68 Percentile value in the "LSRadius and LSAltUnc Percentile" table.
7. Change the LSRadiusCL90 Percentile value.
8. Change the LSRadiusCL95 Percentile value.
9. Change the LSAltUnc Percentile value.
10. Click the "update" button.
11. Verify the related counts are updated.
12. Refresh the page.
13. Verify the "LSRadius and LSAltUnc Percentile" values are reverted to their defaults.

# Criteria

- MLPError Pie Chart
- MLPError Count and Percentage Table
- Failure Tracking - Percentage
- CDF-LSAltUnc Vertical Uncertainty
- CDF-LSRadiusCL68
- LSAltUnc Percentiles
- LSAltUnc Ranges
- LSRadiusCL68 Percentiles
- LSRadius68 Ranges
- LSRadius and LSAltUnc Percentile
  - LSRadiusCL68 Percentile
  - LSRadiusCL90 Percentile
  - LSRadiusCL95 Percentile
  - LSAltUnc Percentile

# Expected Results

- Applying any filter updates the listed tables, charts, and graphs.
- Columns of tables are sorted correctly.
- Titles, colors, and rates of tables/charts/graphs are correct.
- Changing the LSRadius/LSAltUnc percentile values and clicking "update" updates the related counts.
- Values under "LSRadius and LSAltUnc Percentile" are not preserved and are reverted to defaults upon page refresh.

# Acceptance Criteria

- [ ] Applying any filter updates the listed tables, charts, and graphs.
- [ ] Columns of tables are sorted correctly.
- [ ] Titles, colors, and rates of tables/charts/graphs are correct.
- [ ] Changing the LSRadius/LSAltUnc percentile values and clicking "update" updates the related counts.
- [ ] Values under "LSRadius and LSAltUnc Percentile" are reverted to defaults upon page refresh (explicit business rule from the source, not a general assumption).

# Known Ambiguities

- "Correct" for titles/colors/rates is not defined with concrete values; discovery must record actual observed values to make this assertable.

# Notes

- Do not use random filter values. Derive filter and percentile values from real dashboard data.
- The "revert to defaults on refresh" behavior is an explicitly stated business rule from the source test case — do not treat it as a bug during automation; assert it as expected behavior.
