---
id: CADM-LPM-2796
title: "Position Finder:: Verify table functions"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2796: Position Finder:: Verify table functions

## Summary
This test verifies the Position Finder Results table's filter-driven updates, selectable view, Export, Change Status, Translogs download, and Detailed Map navigation.

## Preconditions
- The user is on the Position Finder dashboard.

## Steps
1. Apply any filter.
   Expected: The following tables are updated: Position Finder Results, HorzError Percentiles, VertError Percentiles; columns of the tables are sorted correctly.
2. Click the selectable view dropdown of the result table.
   Expected: The following options are selectable: Main Columns, 911 Transaction Columns, Drive Test Columns, Ad hoc Test Columns; the result table columns are displayed based on the selected view.
3. Click the "Export" button.
   Expected: The system downloads the results of the filtered data, and the data matches between the file and the result table.
4. Click the "Change Status" button and select a record which has the test call field set to "true".
   Expected: The user is able to update 'ActivationStatus' to "Active/Inactive" for different combinations of the data.
5. Click the "Translogs" button at the top of the result table, then apply a county filter from the result table or map.
   Expected: The system downloads the transaction details (for which DNCStatus is not Unmatched), the downloaded data is in a separate file placed in a zip file, and the Detailed Map button is enabled.
6. Click the Detailed Map button.
   Expected: The user navigates to the Detailed map view dashboard, and the detailed map page displays the information representing the selected data points on the PF dashboard.

## Acceptance Criteria
- [ ] Applying a filter updates Position Finder Results, HorzError Percentiles, and VertError Percentiles with correctly sorted columns.
- [ ] The selectable view options (Main, 911 Transaction, Drive Test, Ad hoc Test Columns) change the displayed columns.
- [ ] Export downloads filtered data matching the result table.
- [ ] Change Status allows updating ActivationStatus to Active/Inactive for records with test call = true.
- [ ] Translogs downloads a zipped file of transaction details excluding Unmatched DNCStatus, and enables the Detailed Map button when a county filter is applied.
- [ ] The Detailed Map button navigates to the Detailed map view showing the selected PF data points.

## Dependencies
- None
