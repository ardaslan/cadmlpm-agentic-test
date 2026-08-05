---
id: CADM-LPM-2781
title: "KPI Drilldown:: Verify buttons and Filters in KPI Drilldown Results"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2781: KPI Drilldown:: Verify buttons and Filters in KPI Drilldown Results

## Summary
This test verifies the "View in Position Finder", "View in BSA Finder", and Export buttons, the Network drill-down level order, and the BSA/KPI Region filters on the KPI Drilldown Dashboard.

## Preconditions
- The user is on the KPI Drilldown Dashboard.

## Steps
1. Click the "View in Position Finder" button.
   Expected: The user navigates to the Position Finder dashboard.
2. Click the "View in BSA Finder" button.
   Expected: The user navigates to the BSA Finder dashboard.
3. Click the Export button.
   Expected: The user is able to export the results to an Excel file.
4. Select the Network option from the drill-down results.
   Expected: The level order is the following: MCC > MNC > MarketID > TAC > CellID.
5. Select BSA Region.
   Expected: All filters clicked on the KPI Drilldown Results work correctly.
6. Select KPI Region.
   Expected: All filters clicked on the KPI Drilldown Results work correctly.

## Acceptance Criteria
- [ ] "View in Position Finder" navigates to the Position Finder dashboard.
- [ ] "View in BSA Finder" navigates to the BSA Finder dashboard.
- [ ] Export produces an Excel file of the results.
- [ ] The Network drill-down follows the order MCC > MNC > MarketID > TAC > CellID.
- [ ] BSA Region and KPI Region filters work correctly on the KPI Drilldown Results.

## Dependencies
- None
