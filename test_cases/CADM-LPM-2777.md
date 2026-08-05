---
id: CADM-LPM-2777
title: "Detailed Map:: Verify that Time Filter and Call Filter in Detailed Map View"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2777: Detailed Map:: Verify that Time Filter and Call Filter in Detailed Map View

## Summary
This test verifies the call filter checkboxes (HorzError > 50m, Cell Points, Horizontal Error Distances) and the Reference Date calendar on the Detailed Map View Dashboard, including that only dates with BSA data are selectable.

## Preconditions
- The user is on the Detailed Map View Dashboard, having been directed there from another dashboard.

## Steps
1. Check the call filters and select/unselect any of the following options: HorzError > 50m, Cell Points, Horizontal Error Distances.
   Expected: The user is able to select/unselect any of the options, and the data displayed on the map reflects the selected option(s).
2. Click on the Reference Date.
   Expected: A calendar opens, and on the calendar, only dates which have BSA data are selectable.

## Acceptance Criteria
- [ ] The HorzError > 50m, Cell Points, and Horizontal Error Distances filters can be selected/unselected and the map reflects the selection.
- [ ] Clicking Reference Date opens a calendar.
- [ ] Only calendar dates with BSA data are selectable.

## Dependencies
- None
