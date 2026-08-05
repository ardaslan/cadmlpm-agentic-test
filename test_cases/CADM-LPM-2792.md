---
id: CADM-LPM-2792
title: "Performance Monitoring LBS:: Verify Tables, Charts and Graphs"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2792: Performance Monitoring LBS:: Verify Tables, Charts and Graphs

## Summary
This test verifies that the tables, charts, and graphs on the Performance Monitoring-LBS dashboard update correctly with filters and that the percentile fields in the "LSRadius and LSAltUnc Percentile" table can be edited and updated. The source test case states an explicit business rule/known behavior: percentile values entered in that table are not preserved and revert to defaults upon page refresh.

## Preconditions
- The user is on the Performance Monitoring-LBS dashboard.

## Steps
1. Apply any filter.
   Expected: The following tables, charts, and graphs are updated: MLPError Pie Chart, MLPError Count and Percentage Table, Failure Tracking - Percentage, CDF-LSAltUnc Vertical Uncertainty, CDF-LSRadiusCL68, LSAltUnc Percentiles, LSAltUnc Ranges, LSRadiusCL68 Percentiles, LSRadius68 Ranges, LSRadius and LSAltUnc Percentile. Columns of the tables are sorted correctly, and title, colors, and rates are correct.
2. Change the following values of the "LSRadius and LSAltUnc Percentile" table: LSRadiusCL68 Percentile, LSRadiusCL90 Percentile, LSRadiusCL95 Percentile, LSAltUnc Percentile, then click the "update" button.
   Expected: The related counts are updated. Business rule: values under "LSRadius and LSAltUnc Percentile" are not preserved and are reverted to defaults upon page refresh.

## Acceptance Criteria
- [ ] Applying any filter updates all listed tables, charts, and graphs with correctly sorted columns and correct title/colors/rates.
- [ ] Changing percentile values in the "LSRadius and LSAltUnc Percentile" table and clicking "update" updates the related counts.
- [ ] After a page refresh, the "LSRadius and LSAltUnc Percentile" values revert to their defaults (per the stated business rule, not preserved).

## Dependencies
- None
