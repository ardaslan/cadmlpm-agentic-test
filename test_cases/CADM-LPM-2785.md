---
id: CADM-LPM-2785
title: "KPI Trending:: Verify Charts and Details in KPI Trending"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2785: KPI Trending:: Verify Charts and Details in KPI Trending

## Summary
This test verifies that all charts, graphs, and tables on the KPI Trending Dashboard show correct, consistent data and that they update when time or search criteria filters are applied. Note: the source test case's second THEN clause is truncated ("...all charts, graphs, and tables should be updated based on"), not stating what the update should be based on; transcribed as written without inventing the missing text.

## Preconditions
- The user is on the KPI Trending Dashboard.

## Steps
1. Check the following charts, graphs, and tables: ULPError Count Graph, MLPError Count Graph, Solution Source Percentage, PlaneType Count Graph, DL-Percentage, MLPRadius Average per MLPPosMethod, ELS and NextNAV Graph, ELS and NextNAV Percentage.
   Expected: All charts show correct data and are consistent in title, colors, and percentages.
2. Apply any time filter or search criteria filters.
   Expected: All charts, graphs, and tables should be updated based on the selection. Note: the source text for this expected result is truncated ("...should be updated based on"); transcribed as printed.

## Acceptance Criteria
- [ ] Each listed chart/graph/table shows correct, consistent data (title, colors, percentages).
- [ ] Applying a time filter or search criteria filter updates all charts, graphs, and tables (exact criterion for "based on what" is unspecified in the source and should be clarified with the test author).

## Dependencies
- None
