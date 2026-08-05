---
id: CADM-LPM-2782
title: "KPI Drilldown:: Verify that Time Filter and Search Criteria in KPI Drilldown"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2782: KPI Drilldown:: Verify that Time Filter and Search Criteria in KPI Drilldown

## Summary
This test verifies the Time filter (date and time zone), and the Technology, Scope, and Area Criteria search filters on the KPI Drilldown Dashboard, plus the reset filters function.

## Preconditions
- The user is on the KPI Drilldown Dashboard.

## Steps
1. Select a specific date (Today, last 24 hours, etc.) from the time filter.
   Expected: The graphs and tables correspond to the selected date period.
2. Select the following time zones from the drop-down menu: TZ:Default, TZ:Universal Coordinated Time (UTC), TZ:Pacific, TZ:Mountain, TZ:Central, TZ:Eastern.
   Expected: The results correspond to the selected time zone.
3. Check the Technology filter under Search Criteria and select any of: LTE, 5G, CDMA.
   Expected: The data displayed on the dashboard reflects the selected option.
4. Check the Scope filter under Search Criteria and select any of: E911Verizon, E911 LRA, Specific LRA.
   Expected: The data displayed on the dashboard reflects the selected option.
5. Check the Area Criteria filter under Search Criteria and select any of: FCC Compliance Area (State and county, Top Cellular Market Area, Monitoring Region), Network Area (MCC, MNC, TAC, Cell id, Hex Cell Id), Decoded Market – Filter on (Market id, Cell id, Sector Id), KPI Region, BSA Region.
   Expected: The data displayed on the dashboard reflects the selected option.
6. Click the "reset filters" button.
   Expected: The applied filters are cleared.

## Acceptance Criteria
- [ ] Selecting a date period filters the graphs and tables to that period.
- [ ] Selecting a time zone updates the results to correspond to that zone.
- [ ] The Technology, Scope, and Area Criteria filters each update the dashboard data to reflect the selected option.
- [ ] Clicking "reset filters" clears all applied filters.

## Dependencies
- None
