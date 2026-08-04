---
id: CADM-LPM-2778
title: "KPI Distribution:: Verify Charts and details"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2778: KPI Distribution:: Verify Charts and details

## Summary
This test verifies that all charts, graphs, and tables on the KPI Distribution Dashboard show correct, consistent data (title, colors, percentages) and that they update correctly when time or search criteria filters are applied.

## Preconditions
- The user is on the KPI Distribution Dashboard.

## Steps
1. Check the following charts, graphs, and tables: Solution Source Results, ULPError Pie Chart, MLPError Pie Chart, SLGError Pie Chart, SLsError Pie Chart, TimeToFix for FINAL - Count, TimeToFix for FINAL - Percentage, TimeToFixEarly for INTERMEDIATE - Count, TimeToFixEarly for INTERMEDIATE - Percentage, Location Duration for FINAL - Count, Location Duration for FINAL - Percentage, Location Duration for INTERMEDIATE - Count, Location Duration for INTERMEDIATE - Percentage, Call Duration Range Count, Call Duration Range - Percentage.
   Expected: All charts show correct data and are consistent in title, colors, and percentages.
2. Apply any time filter or search criteria filters.
   Expected: All charts, graphs, and tables are updated based on the selection.

## Acceptance Criteria
- [ ] Each listed chart/graph/table shows correct, consistent data (title, colors, percentages).
- [ ] Applying a time filter or search criteria filter updates all charts, graphs, and tables accordingly.

## Dependencies
- None
