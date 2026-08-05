---
id: CADM-LPM-2784
title: "KPI Drilldown LBS:: Verify filters and basic functions"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2784: KPI Drilldown LBS:: Verify filters and basic functions

## Summary
This test verifies the "View in Position Finder", Export, Network drill-down order, BSA/KPI Region, Area Criteria, and Location Criteria filters, plus the reset filters function, on the KPI Drilldown - LBS dashboard.

## Preconditions
- The user is on the KPI Drilldown - LBS dashboard.

## Steps
1. Click the "View in Position Finder" button.
   Expected: The user navigates to the Position Finder LBS dashboard.
2. Click the Export button.
   Expected: The user is able to export the results to an Excel file.
3. Select the Network option from the drill-down results.
   Expected: The level order is the following: MCC > MNC > MarketID > TAC > CellID.
4. Select BSA Region.
   Expected: All filters clicked on the KPI Drilldown Results work correctly.
5. Select KPI Region.
   Expected: All filters clicked on the KPI Drilldown Results work correctly.
6. Check the Area Criteria filter under Search Criteria and select any of: FCC Compliance Area (State and county), Network Area (MCC, MNC, TAC, Cell id, Hex Cell Id), Decoded Market (Market id, Cell id, Sector Id), KPI Region, BSA Region.
   Expected: The data displayed on the dashboard reflects the selected option.
7. Click the "reset filters" button.
   Expected: The applied filters are cleared.
8. Apply the following location criteria: User Identity (MSISDN, IMSI, IMEI); Location Information (LSLat, LSLon, LSAlt, PtUncertainty, Server CNF Identifier, Altitude Uncertainty, Cell Type, Fix Type, Location Duration); Network Information (MLPPosMethod, LSPosMethod, NetworkBand); Error types (MLPError, Fix Plane).
   Expected: The user sees the data filtered correctly with these fields.
9. Click the "reset filters" button.
   Expected: The applied filters are cleared.

## Acceptance Criteria
- [ ] "View in Position Finder" navigates to the Position Finder LBS dashboard.
- [ ] Export produces an Excel file of the results.
- [ ] The Network drill-down follows the order MCC > MNC > MarketID > TAC > CellID.
- [ ] BSA Region, KPI Region, and Area Criteria filters work correctly.
- [ ] Location Criteria fields correctly filter the data.
- [ ] Clicking "reset filters" clears all applied filters (verified after both the Area Criteria and Location Criteria filter steps).

## Dependencies
- None
