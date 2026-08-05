---
id: CADM-LPM-2775
title: "CDR Dashboard:: Time - Download - Selectable view"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2775: CDR Dashboard:: Time - Download - Selectable view

## Summary
This test verifies the selectable column views (Main columns, Subset of columns), the Download function, and the Time filter on the CDR Dashboard's raw table.

## Preconditions
- The user is on the CDR Dashboard.
- The CDR Raw Table exists as the default view.

## Steps
1. Select the following options from the selectable view: Main columns, Subset of columns.
   Expected: The raw table's displayed columns are updated.
2. Select all rows or any row from the table.
   Expected: The Download button is clickable.
3. Click the Download button.
   Expected: The system downloads the data on the table.
4. Click the time filter and change the time ranges.
   Expected: The data on the dashboard reflects the selected time ranges.

## Acceptance Criteria
- [ ] Selecting Main columns or Subset of columns updates the raw table's displayed columns.
- [ ] Selecting rows enables the Download button, which downloads the table data.
- [ ] Changing the time filter updates the dashboard data to the selected time range.

## Dependencies
- None
