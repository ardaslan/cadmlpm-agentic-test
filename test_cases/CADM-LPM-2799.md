---
id: CADM-LPM-2799
title: "Position Finder LBS:: Verify result table functions"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2799: Position Finder LBS:: Verify result table functions

## Summary
This test verifies the Position Finder-LBS Result table's filter-driven updates, selectable view, Export, Translogs download, and Detailed Map navigation.

## Preconditions
- The user is on the Position Finder-LBS dashboard.

## Steps
1. Apply any filter.
   Expected: The Position Finder-LBS Result table is updated and the columns of the table are sorted correctly.
2. Click the selectable view dropdown of the result table.
   Expected: The following options are selectable: All Columns, Subset of Columns; the result table columns are displayed based on the selected view.
3. Click the "Export" button.
   Expected: The system downloads the results of the filtered data, and the user verifies the data matches between the file and the result table.
4. Click the "Translogs" button at the top of the result table, then apply a county filter from the result table or map.
   Expected: The system downloads the transaction details (for which DNCStatus is not Unmatched), the downloaded data is in a separate file placed in a zip file, and the Detailed Map button is enabled.
5. Click the Detailed Map button.
   Expected: The user navigates to the Detailed map view dashboard, and the detailed map page displays the information representing the selected data points on the PF dashboard.

## Acceptance Criteria
- [ ] Applying a filter updates the Position Finder-LBS Result table with correctly sorted columns.
- [ ] The selectable view options (All Columns, Subset of Columns) change the displayed columns.
- [ ] Export downloads filtered data matching the result table.
- [ ] Translogs downloads a zipped file of transaction details excluding Unmatched DNCStatus, and enables the Detailed Map button when a county filter is applied.
- [ ] The Detailed Map button navigates to the Detailed map view showing the selected PF-LBS data points.

## Dependencies
- None
