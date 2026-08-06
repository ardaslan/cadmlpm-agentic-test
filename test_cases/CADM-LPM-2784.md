---
id: CADM-LPM-2784
title: "KPI Drilldown LBS: Verify filters and basic functions"
application: opensearch-dashboard
base_url_env: OPENSEARCH_BASE_URL
username_env: OPENSEARCH_USERNAME
password_env: OPENSEARCH_PASSWORD
priority: medium
execution_type: automated
---

# Preconditions

- User is on the KPI Drilldown - LBS dashboard.

# Test Steps

1. Open the KPI Drilldown - LBS dashboard.
2. Click the "View in Position Finder" button.
3. Verify the user navigates to the Position Finder LBS dashboard.
4. Return to the KPI Drilldown - LBS dashboard and click the Export button.
5. Verify the results can be exported to an Excel file.
6. Select the Network option from the drill-down results.
7. Verify the level order is MCC > MNC > MarketID > TAC > CellID.
8. Select the BSA Region option.
9. Verify all filters clicked on the KPI Drilldown Results work correctly.
10. Select the KPI Region option.
11. Verify all filters clicked on the KPI Drilldown Results work correctly.
12. Select an Area Criteria option under Search Criteria (see Criteria for nested field list).
13. Verify the data displayed on the dashboard reflects the selected option.
14. Click the "reset filters" button.
15. Verify the applied filters are cleared.
16. Apply the location criteria fields (User Identity, Location Information, Network Information, Error types).
17. Verify the data is filtered correctly with these fields.
18. Click the "reset filters" button.
19. Verify the applied filters are cleared.

# Criteria

- View in Position Finder button
- Export button
- Network drill-down (MCC > MNC > MarketID > TAC > CellID)
- BSA Region
- KPI Region
- Area Criteria
  - FCC Compliance Area (State and county)
  - Network Area (MCC, MNC, TAC, Cell id, Hex Cell Id)
  - Decoded Market (Market id, Cell id, Sector Id)
  - KPI Region
  - BSA Region
- reset filters
- User Identity
  - MSISDN
  - IMSI
  - IMEI
- Location Information
  - LSLat
  - LSLon
  - LSAlt
  - PtUncertainty
  - Server CNF Identifier
  - Altitude Uncertainty
  - Cell Type
  - Fix Type
  - Location Duration
- Network Information
  - MLPPosMethod
  - LSPosMethod
  - NetworkBand
- Error types
  - MLPError
  - Fix Plane

# Expected Results

- Clicking "View in Position Finder" navigates to the Position Finder LBS dashboard.
- Clicking Export exports the results to an Excel file.
- Selecting the Network option drills down in the order MCC > MNC > MarketID > TAC > CellID.
- Selecting BSA Region or KPI Region applies correctly and all clicked filters work correctly.
- Selecting an Area Criteria option updates the dashboard data accordingly.
- Clicking "reset filters" clears the applied filters.
- Applying User Identity/Location Information/Network Information/Error types criteria filters the data correctly.

# Acceptance Criteria

- [ ] Clicking "View in Position Finder" navigates to the Position Finder LBS dashboard.
- [ ] Clicking Export exports the results to an Excel file.
- [ ] Selecting the Network option drills down in the order MCC > MNC > MarketID > TAC > CellID.
- [ ] Selecting BSA Region or KPI Region applies correctly and all clicked filters work correctly.
- [ ] Selecting an Area Criteria option updates the dashboard data accordingly.
- [ ] Clicking "reset filters" clears the applied filters.
- [ ] Applying User Identity/Location Information/Network Information/Error types criteria filters the data correctly.

# Known Ambiguities

- "Verify that all of the filters that clicked on the KPI Drilldown Results work correctly" does not define an observable pass/fail condition (same gap noted in CADM-LPM-2781); discovery must record concrete, checkable behavior.

# Notes

- Do not use random filter values. Derive Network/BSA Region/KPI Region and location field values from real dashboard data.
- If the export is downloaded, verify the file exists and is not empty.
