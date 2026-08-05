---
id: CADM-LPM-2793
title: "Phase2 County Dashboard:: Verify search criteria filters and basic functions"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2793: Phase2 County Dashboard:: Verify search criteria filters and basic functions

## Summary
This test verifies the Search Criteria filters (State, County, Scope), the selectable column view, the Phase 2 Status update, and the Export/Import Excel round-trip on the Phase2 County Dashboard.

## Preconditions
- The user is on the Phase2 County Dashboard.

## Steps
1. Select the following options from Search Criteria: State, County, Scope.
   Expected: The Phase2 County Results table is updated with the filtered value(s), and the columns of the table are sorted correctly.
2. Click the selectable view dropdown of the result table.
   Expected: The following options are selectable: Main Columns, Subset of Columns; the result table columns are displayed based on the selected view.
3. Select a specific county and change the status by clicking the "Phase 2 Status" button.
   Expected: The status of the county is updated.
4. Click the "Export" button.
   Expected: The list of Phase 2 counties is downloaded.
5. Click the "Import excel" button to import the updated file.
   Expected: The updates are reflected on the dashboard, and the county status matches the status in the imported file.

## Acceptance Criteria
- [ ] The State, County, and Scope filters correctly filter and sort the Phase2 County Results table.
- [ ] The selectable view (Main Columns, Subset of Columns) changes the displayed columns.
- [ ] The "Phase 2 Status" button updates the status of the selected county.
- [ ] Export downloads the list of Phase 2 counties.
- [ ] Importing an updated Excel file reflects the imported county statuses on the dashboard.

## Dependencies
- None
