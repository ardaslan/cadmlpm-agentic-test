---
id: CADM-LPM-2772
title: "Adhoc AA:: Result table options - Time"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2772: Adhoc AA:: Result table options - Time

## Summary
This test verifies the Ad hoc Accuracy Analysis Results table's navigation buttons (Add Test Location, Detailed Map, Position Finder, Change Location Information, Export) and the Time filter's effect on displayed data.

## Preconditions
- The user is on the Adhoc Accuracy Analysis dashboard.

## Steps
1. Click the "Add Test Location" button.
   Expected: The system navigates the user to the Settings page and the user is able to add a new location.
2. Select a State and County from the Ad hoc Accuracy Analysis Results table.
   Expected: The Detailed Map button is enabled.
3. Click the Detailed Map button.
   Expected: The system navigates the user to the Detailed Map page and the data reflects the selected state and county info.
4. Click the Position Finder button.
   Expected: The system navigates the user to the Position Finder page and the data matches the results table.
5. Click on Change Location Information and select an option.
   Expected: The table and graphs reflect the selected option's statistics.
6. Click the Export button.
   Expected: The system downloads the result table data to an Excel sheet.
7. Select time ranges from the Time filter.
   Expected: The data displayed on the dashboard belongs to the selected time range.

## Acceptance Criteria
- [ ] "Add Test Location" navigates to Settings and allows adding a new location.
- [ ] Selecting a State and County enables the Detailed Map button, which navigates to the Detailed Map page with matching data.
- [ ] The Position Finder button navigates to Position Finder with data matching the results table.
- [ ] Change Location Information updates the table and graphs to reflect the selected option.
- [ ] Export downloads the result table data to an Excel sheet.
- [ ] Selecting a time range filters the dashboard data to that range.

## Dependencies
- None
