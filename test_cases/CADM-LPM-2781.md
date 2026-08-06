---
id: CADM-LPM-2781
title: "KPI Drilldown: Verify buttons and Filters in KPI Drilldown Results"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the KPI Drilldown dashboard.

# Test Steps

1. Open the KPI Drilldown dashboard.
2. Click the "View in Position Finder" button.
3. Verify the user navigates to the Position Finder dashboard.
4. Return to the KPI Drilldown dashboard and click the "View in BSA Finder" button.
5. Verify the user navigates to the BSA Finder dashboard.
6. Return to the KPI Drilldown dashboard and click the Export button.
7. Verify the results can be exported to an Excel file.
8. Select the Network option from the drill-down results.
9. Verify the level order is MCC > MNC > MarketID > TAC > CellID.
10. Select the BSA Region option.
11. Verify all filters clicked on the KPI Drilldown Results work correctly.
12. Select the KPI Region option.
13. Verify all filters clicked on the KPI Drilldown Results work correctly.

# Criteria

- View in Position Finder button
- View in BSA Finder button
- Export button
- Network drill-down (MCC > MNC > MarketID > TAC > CellID)
- BSA Region
- KPI Region

# Expected Results

- Clicking "View in Position Finder" navigates to the Position Finder dashboard.
- Clicking "View in BSA Finder" navigates to the BSA Finder dashboard.
- Clicking Export exports the results to an Excel file.
- Selecting the Network option drills down in the order MCC > MNC > MarketID > TAC > CellID.
- Selecting BSA Region applies correctly and all clicked filters work correctly.
- Selecting KPI Region applies correctly and all clicked filters work correctly.

# Acceptance Criteria

- [ ] Clicking "View in Position Finder" navigates to the Position Finder dashboard.
- [ ] Clicking "View in BSA Finder" navigates to the BSA Finder dashboard.
- [ ] Clicking Export exports the results to an Excel file.
- [ ] Selecting the Network option drills down in the order MCC > MNC > MarketID > TAC > CellID.
- [ ] Selecting BSA Region applies correctly and all clicked filters work correctly.
- [ ] Selecting KPI Region applies correctly and all clicked filters work correctly.

# Known Ambiguities

- "Verify that all of the filters that clicked on the KPI Drilldown Results work correctly" does not define an observable pass/fail condition beyond "correctly" (consistent with the same gap already flagged for CADM-LPM-2777's call filters); discovery must record concrete, checkable behavior.

# Notes

- Do not use random filter values. Derive Network/BSA Region/KPI Region values from real dashboard data.
- If the export is downloaded, verify the file exists and is not empty.
