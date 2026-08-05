---
id: CADM-LPM-2774
title: "BSA Finder:: Filtering by Map - Custom Criteria"
version: "1.0"
status: "Draft"
priority: "Medium"
blocked_by: []
created_at: "2026-08-04"
---

# CADM-LPM-2774: BSA Finder:: Filtering by Map - Custom Criteria

## Summary
This test verifies the BSA Finder Custom Criteria filters (Antenna Latitude, Longitude, Range, TX Power, Network Band, Contains Repeater, PRS Bandwidth), the map-based state/county filtering, and the reset filters function.

## Preconditions
- The user is on the BSA Finder dashboard.

## Steps
1. Check the BSA Finder Custom Criteria filters area and select any of the following options: Antenna Latitude, Antenna Longitude, Antenna Range, TX Power, Network Band, Contains Repeater, PRS Bandwidth.
   Expected: The result table and map reflect the selected filter(s).
2. Select a specific state/county on the map.
   Expected: The data on the result table matches the filtered state/county from the map.
3. Click the "reset filters" button.
   Expected: The applied filters are cleared.

## Acceptance Criteria
- [ ] The result table and map reflect the selected Custom Criteria filter(s).
- [ ] Selecting a state/county on the map filters the result table to match.
- [ ] Clicking "reset filters" clears all applied filters.

## Dependencies
- None
