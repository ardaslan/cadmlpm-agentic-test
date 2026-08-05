---
id: CADM-LPM-2787
title: "KPI Trending LBS:: Verify charts, graphs, tables and filters"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2787: KPI Trending LBS:: Verify charts, graphs, tables and filters

## Summary
This test verifies the Time, Technology, and Area Criteria filters, the reset filters function, and the correctness/consistency of charts, graphs, and tables on the KPI Trending-LBS dashboard. Note: the source precondition reads "a new dashboard is created for KPI Trending-LBS," unlike other test cases in this suite which state "the user is on the [dashboard]"; transcribed as written.

## Preconditions
- A new dashboard is created for KPI Trending-LBS (as stated in the source test case).

## Steps
1. Select a specific date (Today, last 24 hours, etc.) from the time filter.
   Expected: The graphs and tables correspond to the selected date period.
2. Check the Technology filter under Search Criteria.
   Expected: The user is able to select any of the LTE/5G/CDMA options, and the data displayed on the dashboard reflects the selected option.
3. Check the Area Criteria filter under Search Criteria and select any of: FCC Compliance Area (State, County), Network Area (MCC, MNC, TAC, Cell id, Hex Cell Id), Decoded Market (Market id, Cell id, Sector Id), KPI Region, BSA Region.
   Expected: The data displayed on the dashboard reflects the selected option.
4. Click the "reset filters" button.
   Expected: The applied filters are cleared.
5. Check the following charts, graphs and tables: ULPError Count Graph, MLPError Count Graph, PlaneType Count Graph.
   Expected: All charts show correct data and are consistent in title, colors, and percentages.

## Acceptance Criteria
- [ ] Selecting a date period filters the graphs and tables to that period.
- [ ] The Technology and Area Criteria filters each update the dashboard data to reflect the selected option.
- [ ] Clicking "reset filters" clears all applied filters.
- [ ] Each listed chart/graph/table shows correct, consistent data (title, colors, percentages).

## Dependencies
- None
